"""Voice-first narration for ElevenLabs takes.

Splits one continuous take into the video's cue segments, re-times the video to the voice
with a piecewise-linear time map (warp), and mixes voice, light SFX and a quiet music bed.

Usage: python3 narrate_el.py cues.json take.mp3 out_audio.wav out_warp.json [pad_s] [hold_s]
cues.json: {"dur": D, "cues": [[start, end, text], ...], "sfx": [[t, kind], ...]}  (original video times)
The warp file lists [new_time, original_time] knots; render each output frame at original_time.
"""
import json, sys, os, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'wk2', 'source'))
from audio import bed

SR = 44100


TEMPO = float(os.environ.get('TEMPO', '1.0'))   # pitch-preserving speed-up, e.g. 1.06


def load(p):
    af = ['-af', f'atempo={TEMPO}'] if TEMPO != 1.0 else []
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p] + af + ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def envelope(s):
    k = SR // 100
    return np.convolve(np.abs(s), np.ones(k) / k, 'same')


def split(take, texts):
    env = envelope(take)
    idx = np.where(env > 0.004)[0]
    take = take[max(0, idx[0] - int(.02 * SR)): idx[-1] + int(.25 * SR)]
    env = envelope(take); n = len(take)
    quiet = env < 0.006
    runs, i = [], 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]: j += 1
            if j - i >= int(.12 * SR): runs.append(((i + j) // 2, j - i))
            i = j
        else:
            i += 1
    lens = np.array([len(t) for t in texts], float); cum = np.cumsum(lens)[:-1] / lens.sum()
    cuts, last = [], 0
    for f in cum:
        cand = [r for r in runs if r[0] > last + int(.4 * SR)]
        best = min(cand, key=lambda r: abs(r[0] / n - f) - 0.02 * (r[1] / SR))
        cuts.append(best[0]); last = best[0]
    edges = [0] + cuts + [n]
    return [take[edges[k]:edges[k + 1]] for k in range(len(texts))]


def whoosh(d=0.4):
    n = int(d * SR); t = np.arange(n) / SR; nz = np.random.default_rng(3).standard_normal(n)
    y = np.zeros(n); acc = 0.0; cut = 0.02 + 0.08 * (t / d)
    for i in range(n): acc += cut[i] * (nz[i] - acc); y[i] = acc
    return y * np.sin(np.pi * t / d) ** 2 * 0.5


def pop(f=700, d=0.08):
    t = np.arange(int(d * SR)) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 45) * 0.35


def click(d=0.03):
    t = np.arange(int(d * SR)) / SR
    return np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 160) * 0.25


def chime():
    t = np.arange(int(1.6 * SR)) / SR
    return (np.sin(2 * np.pi * 880 * t) + .5 * np.sin(2 * np.pi * 1320 * t)) * np.exp(-t * 3) * 0.12


SFX = {'whoosh': whoosh, 'pop': pop, 'click': click, 'chime': chime, 'tick': lambda: pop(1200, 0.04)}


def split_aligned(take, align_path):
    """Cut exactly between lines using ElevenLabs character timings (with-timestamps endpoint)."""
    j = json.load(open(align_path)); al = j['alignment']; lines = j['lines']
    st = [x / TEMPO for x in al['character_start_times_seconds']]
    en = [x / TEMPO for x in al['character_end_times_seconds']]
    pos, bounds = 0, []
    for ln in lines:
        a = pos; b = pos + len(ln) - 1
        bounds.append((st[a], en[b])); pos = b + 2          # lines are joined with one space
    # The character timings can lag the audio by a few hundred ms, so never cut on them directly:
    # snap each boundary to the middle of the nearest real pause (quiet run of 80 ms or more).
    env = envelope(take); quiet = env < 0.006; n = len(take); runs, i = [], 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]: j += 1
            if j - i >= int(.08 * SR): runs.append((i, j))
            i = j
        else:
            i += 1
    cuts = []
    for k in range(len(lines) - 1):
        b = (bounds[k][1] + bounds[k + 1][0]) / 2 * SR
        near = [r for r in runs if abs((r[0] + r[1]) / 2 - b) < 0.8 * SR and (not cuts or r[0] > cuts[-1])]
        r = min(near, key=lambda r: min(abs(r[0] - b), abs(r[1] - b)) - 0.5 * (r[1] - r[0])) if near else None
        cuts.append((r[0] + r[1]) // 2 if r else int(b))
        if not r: print('WARNING: no pause found near boundary', k, 'cut at timing marker')
    idx = np.where(env > 0.004)[0]
    start = max(0, idx[0] - int(.02 * SR)); end = min(n, idx[-1] + int(.25 * SR))
    edges = [start] + cuts + [end]
    segs = [take[edges[k]:edges[k + 1]].copy() for k in range(len(lines))]
    f = int(0.012 * SR)
    for s in segs:
        s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    return segs


def build(cfg, take_path, out_wav, out_warp, pad=0.25, hold=1.6):
    D = cfg['dur']; cues = cfg['cues']; texts = [c[2] for c in cues]
    align = os.path.splitext(take_path)[0] + '.json'
    segs = split_aligned(load(take_path), align) if os.path.exists(align) else split(load(take_path), texts)
    a = [c[0] for c in cues] + [D]                  # original boundaries
    A = [cues[0][0]]                                 # new boundaries
    for k, s in enumerate(segs):
        A.append(A[-1] + len(s) / SR + (pad if k < len(segs) - 1 else hold))
    total = A[-1]
    knots = [[0.0, 0.0]] + [[round(x, 4), round(y, 4)] for x, y in zip(A, a)]
    n = int(total * SR) + SR // 10
    voice = np.zeros(n)
    for k, s in enumerate(segs):
        i = int(A[k] * SR); voice[i:i + len(s)] += s[: max(0, min(len(s), n - i))]
    sp = voice[np.abs(voice) > 0.02]
    voice *= 0.12 / (np.sqrt(np.mean(sp ** 2)) + 1e-9)
    inv = lambda t_orig: float(np.interp(t_orig, [k[1] for k in knots], [k[0] for k in knots]))
    fx = np.zeros(n)
    for at, kind in ([] if os.environ.get('NO_SFX') else cfg.get('sfx', [])):
        s = SFX[kind](); i = int(inv(at) * SR); j = min(n, i + len(s)); fx[i:j] += s[: j - i]
    music = bed(total + 0.2, bpm=90, hats=False).astype(float) / 32767
    music = np.resize(music, n)
    act = np.convolve((np.abs(voice) > 0.01).astype(float), np.ones(int(0.3 * SR)) / int(0.3 * SR), 'same')
    music *= 0.07 * (1 - 0.65 * np.clip(act * 3, 0, 1))
    t = np.arange(n) / SR
    music *= np.minimum(1, t / 1.0) * np.clip((total - t) / 1.5, 0, 1)
    mix = voice + fx * 0.5 + music
    mix /= max(1.0, np.max(np.abs(mix)) / 0.9)
    sf.write(out_wav, mix.astype(np.float32), SR, subtype='PCM_24')
    json.dump({'total': round(total, 4), 'knots': knots}, open(out_warp, 'w'))
    for k, s in enumerate(segs):
        print(round(A[k], 2), round(len(s) / SR, 2), texts[k])
    print('total', round(total, 2), 'orig', D)


if __name__ == '__main__':
    c = json.load(open(sys.argv[1]))
    pad = float(sys.argv[5]) if len(sys.argv) > 5 else 0.25
    hold = float(sys.argv[6]) if len(sys.argv) > 6 else 1.6
    build(c, sys.argv[2], sys.argv[3], sys.argv[4], pad, hold)
