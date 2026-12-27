import json, sys, os, numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'wk2', 'source'))
from audio import bed
TL = json.load(open('timeline.json')); SR = 44100; N = int(TL['total'] * SR) + SR // 10
voice = np.zeros(N)
for c in TL['caps']:
    s, sr = sf.read(c['file']); assert sr == SR; i = int(round(c['start'] * SR)); voice[i:i + len(s)] += s[:max(0, min(len(s), N - i))]
sp = voice[np.abs(voice) > 0.02]; voice *= 0.12 / (np.sqrt(np.mean(sp ** 2)) + 1e-9)
music = np.resize(bed(TL['total'] + 0.2, bpm=96, hats=False).astype(float) / 32767, N)
act = np.convolve((np.abs(voice) > 0.01).astype(float), np.ones(int(0.3 * SR)) / int(0.3 * SR), 'same')
music *= 0.55 * (1 - 0.65 * np.clip(act * 3, 0, 1)); t = np.arange(N) / SR
music *= np.minimum(1, t / 0.6) * np.clip((TL['total'] - t) / 1.2, 0, 1)
mix = voice + music; mix /= max(1.0, np.max(np.abs(mix)) / 0.89)
sf.write('mix.wav', mix.astype(np.float32), SR, subtype='PCM_24')
def db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
m = act > 0.5
print('voice dB', round(db(voice[m]), 1), 'music under voice dB', round(db(music[m]), 1), 'diff', round(db(voice[m]) - db(music[m]), 1))
