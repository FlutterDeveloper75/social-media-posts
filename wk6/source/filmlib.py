"""Shared drawing and render helpers for the wk5 story films (illustrated, 1080x1920, drawn at 2x and downsampled).
Adapted from wk4 film-hvac-word-of-mouth. Brand logos come from the Platsera Design System artifact."""
import sys, json, math, os, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'wk2', 'source'))
import lib
lib.BRAND = os.environ.get('BRAND_DIR', '/tmp/claude-0/-home-claude-social-media-posts/1768cef0-2c41-5113-9b81-7c57c550c2b5/scratchpad/brand')
from lib import font, logo, wrap, ease_out, ease_in_out, prog, clamp, mix, lerp, back_out

W, H, FPS, S = 1080, 1920, 30, 2
BG = (250, 246, 240); INK = (22, 21, 20); MUTE = (118, 111, 103); LINE = (226, 220, 211)
AMB = (255, 192, 0); RED = (240, 55, 6); REDT = (196, 45, 4); WHITE = (255, 255, 255); GREEN = (40, 170, 90)
SKIN = [(222, 172, 132), (171, 117, 84), (240, 200, 165), (196, 146, 110)]
WALL = (243, 236, 226); FLOOR = (226, 212, 192)


class Pen:
    """Draw in 1080x1920 units on a 2x canvas."""
    def __init__(self, w=W, h=H, bg=BG):
        self.w, self.h = w, h
        self.im = Image.new('RGB', (w * S, h * S), bg); self.d = ImageDraw.Draw(self.im)
    def rect(self, x0, y0, x1, y1, fill, r=0, outline=None, width=0):
        b = [x0 * S, y0 * S, x1 * S, y1 * S]
        if r: self.d.rounded_rectangle(b, r * S, fill=fill, outline=outline, width=int(round(width * S)))
        else: self.d.rectangle(b, fill=fill, outline=outline, width=int(round(width * S)))
    def ell(self, cx, cy, rx, ry, fill, outline=None, width=0):
        self.d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=fill, outline=outline, width=int(round(width * S)))
    def line(self, pts, fill, width):
        self.d.line([(x * S, y * S) for x, y in pts], fill=fill, width=int(width * S), joint='curve')
    def poly(self, pts, fill):
        self.d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
    def arc(self, cx, cy, r, a0, a1, fill, width):
        self.d.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], a0, a1, fill=fill, width=int(width * S))
    def text(self, x, y, s, size, weight=700, fill=INK, anchor='ls'):
        self.d.text((x * S, y * S), s, font=font(size * S, weight), fill=fill, anchor=anchor)
    def tw(self, s, size, weight=700):
        return font(size * S, weight).getlength(s) / S
    def paste(self, im, x, y):
        im2 = im.resize((im.width * S, im.height * S), Image.LANCZOS)
        self.im.paste(im2, (int(x * S), int(y * S)), im2 if im2.mode == 'RGBA' else None)
    def out(self):
        return self.im.resize((self.w, self.h), Image.LANCZOS)


# ---------- timeline ----------
def load_timeline(path='timeline.json', captions=None):
    TL = json.load(open(path)); C = TL['caps']
    if captions:
        for c, t in zip(C, captions): c['cap'] = t
    for c in C: c.setdefault('cap', c['text'])
    return C, TL['total']


# ---------- furniture ----------
def chip(p, txt, a=1.0):
    w = p.tw(txt, 26, 800)
    p.rect(90, 92, 90 + w + 48, 148, mix(BG, INK, a), r=28)
    p.text(114, 130, txt, 26, 800, mix(BG, WHITE, a))


def illustrative(p, txt='Illustrative story'):
    p.text(W - 90, 130, txt, 24, 600, MUTE, anchor='rs')


def marker_line(p, x, y, s, size, hl=True, a=1.0):
    w = p.tw(s, size, 800)
    if hl: p.rect(x - 14, y - size * 0.84, x + w + 14, y + size * 0.2, mix(BG, AMB, a))
    p.text(x, y, s, size, 800, mix(BG, INK, a))


def heart(p, cx, cy, r, col):
    p.ell(cx - r * .5, cy - r * .3, r * .55, r * .55, col); p.ell(cx + r * .5, cy - r * .3, r * .55, r * .55, col)
    p.poly([(cx - r * 1.02, cy - r * .12), (cx + r * 1.02, cy - r * .12), (cx, cy + r * 1.0)], col)


def clock(p, cx, cy, r, hh, mm, face=WHITE):
    p.ell(cx, cy, r, r, face, outline=INK, width=max(4, r * 0.08))
    for k in range(12):
        a = math.radians(k * 30)
        p.line([(cx + math.sin(a) * r * 0.82, cy - math.cos(a) * r * 0.82), (cx + math.sin(a) * r * 0.92, cy - math.cos(a) * r * 0.92)], INK, max(3, r * 0.05))
    ah = math.radians((hh % 12 + mm / 60) * 30); am = math.radians(mm * 6)
    p.line([(cx, cy), (cx + math.sin(ah) * r * 0.5, cy - math.cos(ah) * r * 0.5)], INK, max(5, r * 0.1))
    p.line([(cx, cy), (cx + math.sin(am) * r * 0.75, cy - math.cos(am) * r * 0.75)], INK, max(4, r * 0.07))
    p.ell(cx, cy, r * 0.08, r * 0.08, INK)


def phone(p, x0, y0, x1, y1, screen=(255, 255, 255)):
    w = x1 - x0
    p.rect(x0, y0, x1, y1, INK, r=int(w * 0.09))
    b = max(6, w * 0.035)
    p.rect(x0 + b, y0 + b * 1.4, x1 - b, y1 - b * 1.4, screen, r=int(w * 0.065))
    return (x0 + b, y0 + b * 1.4, x1 - b, y1 - b * 1.4)


def figure(p, cx, base, sc=1.0, skin=SKIN[0], shirt=(52, 92, 140), hair=(60, 44, 36), pants=(70, 74, 92), walk=0.0, arm=None, hair_style='short'):
    """Standing figure, feet at y=base. walk in -1..1 swings legs. arm = (hand_x, hand_y) draws a raised arm."""
    s = sc
    lh = 210 * s
    sw = math.sin(walk * math.pi) * 22 * s
    p.rect(cx - 36 * s + sw, base - lh, cx - 6 * s + sw, base, pants, r=int(12 * s))
    p.rect(cx + 6 * s - sw, base - lh, cx + 36 * s - sw, base, pants, r=int(12 * s))
    p.rect(cx - 44 * s + sw, base - 14 * s, cx - 2 * s + sw, base + 4 * s, (40, 38, 40), r=int(8 * s))
    p.rect(cx + 2 * s - sw, base - 14 * s, cx + 44 * s - sw, base + 4 * s, (40, 38, 40), r=int(8 * s))
    ty = base - lh - 230 * s
    p.rect(cx - 58 * s, ty, cx + 58 * s, base - lh + 20 * s, shirt, r=int(40 * s))
    p.rect(cx - 13 * s, ty - 18 * s, cx + 13 * s, ty + 12 * s, skin)
    hy = ty - 62 * s
    p.ell(cx, hy, 50 * s, 54 * s, skin)
    if hair_style == 'short':
        p.ell(cx, hy - 20 * s, 52 * s, 38 * s, hair)
    elif hair_style == 'long':
        p.rect(cx - 56 * s, hy - 40 * s, cx + 56 * s, hy + 54 * s, hair, r=int(30 * s)); p.ell(cx, hy + 6 * s, 44 * s, 48 * s, skin)
        p.ell(cx, hy - 22 * s, 52 * s, 34 * s, hair)
    elif hair_style == 'gray':
        p.ell(cx, hy - 18 * s, 54 * s, 40 * s, (200, 198, 196)); p.ell(cx - 38 * s, hy + 4 * s, 18 * s, 30 * s, (200, 198, 196))
    elif hair_style == 'cap':
        p.ell(cx, hy - 22 * s, 54 * s, 34 * s, (240, 240, 236)); p.rect(cx - 56 * s, hy - 30 * s, cx + 56 * s, hy - 14 * s, (240, 240, 236), r=int(8 * s))
    if arm is None:
        p.rect(cx - 82 * s, ty + 18 * s, cx - 52 * s, ty + 190 * s, shirt, r=int(15 * s))
        p.rect(cx + 52 * s, ty + 18 * s, cx + 82 * s, ty + 190 * s, shirt, r=int(15 * s))
        p.ell(cx - 67 * s, ty + 200 * s, 15 * s, 15 * s, skin); p.ell(cx + 67 * s, ty + 200 * s, 15 * s, 15 * s, skin)
    else:
        p.rect(cx - 82 * s, ty + 18 * s, cx - 52 * s, ty + 190 * s, shirt, r=int(15 * s)); p.ell(cx - 67 * s, ty + 200 * s, 15 * s, 15 * s, skin)
        ax, ay = cx + 50 * s, ty + 50 * s
        p.line([(ax, ay), arm], shirt, 30 * s); p.ell(arm[0], arm[1], 16 * s, 16 * s, skin)


def seated(p, cx, base, sc=1.0, skin=SKIN[0], shirt=(52, 92, 140), hair=(60, 44, 36), hair_style='long', arm=None):
    """Seated figure (upper body above a desk/table). base = seat line y."""
    s = sc
    ty = base - 260 * s
    p.rect(cx - 62 * s, ty, cx + 62 * s, base, shirt, r=int(44 * s))
    p.rect(cx - 13 * s, ty - 18 * s, cx + 13 * s, ty + 12 * s, skin)
    hy = ty - 62 * s
    p.ell(cx, hy, 50 * s, 54 * s, skin)
    if hair_style == 'long':
        p.rect(cx - 56 * s, hy - 40 * s, cx + 56 * s, hy + 60 * s, hair, r=int(30 * s)); p.ell(cx, hy + 6 * s, 44 * s, 48 * s, skin); p.ell(cx, hy - 22 * s, 52 * s, 34 * s, hair)
    elif hair_style == 'gray':
        p.ell(cx, hy - 18 * s, 54 * s, 40 * s, (200, 198, 196)); p.ell(cx - 38 * s, hy + 4 * s, 18 * s, 30 * s, (200, 198, 196)); p.ell(cx + 38 * s, hy + 4 * s, 18 * s, 30 * s, (200, 198, 196))
    else:
        p.ell(cx, hy - 20 * s, 52 * s, 38 * s, hair)
    if arm is not None:
        ax, ay = cx + 52 * s, ty + 70 * s
        p.line([(ax, ay), arm], shirt, 30 * s); p.ell(arm[0], arm[1], 16 * s, 16 * s, skin)


def bowl(p, cx, cy, sc=1.0, t=0.0, steam=True, fill=(214, 84, 52)):
    p.poly([(cx - 90 * sc, cy), (cx + 90 * sc, cy), (cx + 62 * sc, cy + 70 * sc), (cx - 62 * sc, cy + 70 * sc)], (240, 240, 236))
    p.ell(cx, cy, 90 * sc, 20 * sc, (250, 250, 247)); p.ell(cx, cy + 2 * sc, 78 * sc, 14 * sc, fill)
    p.rect(cx - 70 * sc, cy + 70 * sc, cx + 70 * sc, cy + 82 * sc, (214, 210, 204), r=int(6 * sc))
    if steam:
        for k, dx in enumerate((-36, 0, 36)):
            ph = t * 2.2 + k * 1.3
            pts = [(cx + dx * sc + math.sin(ph + j * 0.9) * 8 * sc, cy - 20 * sc - j * 22 * sc) for j in range(5)]
            p.line(pts, (225, 222, 216), 7 * sc)


def endcard(p, t, t0, q1, q2, button, url, logo_kind='light'):
    lg = logo(420, logo_kind); p.paste(lg, (W - 420) / 2, 470)
    p.text(W / 2, 800, q1, 68, 800, INK, anchor='ms')
    p.text(W / 2, 884, q2, 68, 800, INK, anchor='ms')
    b = ease_out(prog(t, t0 + 1.55, 0.4))
    fs = 54
    while p.tw(button, fs, 800) + 110 > W - 160: fs -= 2
    tw = p.tw(button, fs, 800); bw, bh = tw + 110, 128; x0 = (W - bw) / 2; y0 = 970
    p.rect(x0, y0, x0 + bw, y0 + bh, mix(BG, AMB, b), r=64)
    p.text(W / 2, y0 + 84, button, fs, 800, mix(BG, INK, b), anchor='ms')
    p.text(W / 2, y0 + bh + 100, url, 46, 700, mix(BG, INK, b), anchor='ms')


def captions(p, C, t):
    for c in C:
        if c['start'] - 0.06 <= t <= c['end'] + 0.12:
            f = font(40 * S, 600); lines = wrap(c['cap'], f, (W - 220) * S)
            hh = 54 * len(lines) + 34; y0 = 1716 - hh / 2
            p.rect(90, y0, W - 90, y0 + hh, WHITE, r=24)
            for i, ln in enumerate(lines):
                p.text(W / 2, y0 + 58 + i * 54, ln, 40, 600, INK, anchor='ms')


def make_frame(C, scenes, chip_txt, end_fn, label='Illustrative story', xfade=0.28):
    """scenes[i](p, t) draws the illustration for caption i (i < len(C)-1). end_fn(p, t) draws the end card (caption last)."""
    last = len(C) - 1
    def frame(t):
        idx = 0
        for i, c in enumerate(C):
            if t >= c['start'] - 0.02: idx = i
        def draw(i, tt):
            q = Pen(); (scenes[i] if i < last else end_fn)(q, tt); return q.im
        im = draw(idx, t)
        if idx > 0:
            a = prog(t, C[idx]['start'] - 0.02, xfade)
            if a < 1:
                prev = draw(idx - 1, t); im = Image.blend(prev, im, ease_in_out(a))
        p = Pen(); p.im = im; p.d = ImageDraw.Draw(im)
        if idx < last or prog(t, C[last]['start'] - 0.02, xfade) < 1:
            p.rect(0, 0, W, 170, BG); chip(p, chip_txt); illustrative(p, label)
            lg = logo(190, 'light'); p.paste(lg, 90, 1840 - lg.height)
        captions(p, C, t)
        return p.out()
    return frame


def render(frame, total, out, fps=FPS):
    n = int(round(total * fps))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709',
                           '-color_trc', 'bt709', '-colorspace', 'bt709', out], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(frame(i / fps).tobytes())
        if i % 60 == 0: print(i, n, flush=True)
    ff.stdin.close(); ff.wait(); print('done', out)


def cli(frame, total):
    if len(sys.argv) > 1 and sys.argv[1] == 'stills':
        for tt in sys.argv[2:]:
            frame(float(tt)).save(f'/tmp/still_{tt}.png')
    if len(sys.argv) > 2 and sys.argv[1] == 'render':
        render(frame, total, sys.argv[2])
