"""LinkedIn Integration Discovery explainer film (wk4). Illustrated, 1080x1920, drawn at 2x and downsampled."""
import sys, json, math, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/social-media-posts/wk2/source')
import lib
lib.BRAND = '/tmp/claude-0/-home-claude-social-media-posts/988d2154-4ea4-5f85-b628-2be9f0c01349/scratchpad/brand'
from lib import font, logo, wrap, ease_out, ease_in_out, prog, clamp, mix, lerp

W, H, FPS, S = 1080, 1920, 30, 2
TL = json.load(open('timeline.json')); C = TL['caps']; TOTAL = TL['total']
BG = (250, 246, 240); INK = (22, 21, 20); MUTE = (118, 111, 103); LINE = (226, 220, 211)
AMB = (255, 192, 0); RED = (240, 55, 6); REDT = (196, 45, 4); WHITE = (255, 255, 255); GREEN = (40, 150, 84)
NODE = (255, 255, 255); GREY = (214, 208, 199)
SKIN = (222, 172, 132); SHIRT = (52, 92, 140)
def cs(i): return C[i]['start']
def ce(i): return C[i]['end']

class Pen:
    def __init__(self):
        self.im = Image.new('RGB', (W * S, H * S), BG); self.d = ImageDraw.Draw(self.im)
    def rect(self, x0, y0, x1, y1, fill, r=0, outline=None, width=0):
        b = [x0 * S, y0 * S, x1 * S, y1 * S]
        if r: self.d.rounded_rectangle(b, r * S, fill=fill, outline=outline, width=width * S)
        else: self.d.rectangle(b, fill=fill, outline=outline, width=width * S)
    def ell(self, cx, cy, rx, ry, fill, outline=None, width=0):
        self.d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=fill, outline=outline, width=width * S)
    def line(self, pts, fill, width):
        self.d.line([(x * S, y * S) for x, y in pts], fill=fill, width=int(width * S), joint='curve')
    def poly(self, pts, fill): self.d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
    def text(self, x, y, s, size, weight=700, fill=INK, anchor='ls'):
        self.d.text((x * S, y * S), s, font=font(size * S, weight), fill=fill, anchor=anchor)
    def tw(self, s, size, weight=700): return font(size * S, weight).getlength(s) / S
    def paste(self, im, x, y):
        im2 = im.resize((im.width * S, im.height * S), Image.LANCZOS)
        self.im.paste(im2, (int(x * S), int(y * S)), im2 if im2.mode == 'RGBA' else None)
    def out(self): return self.im.resize((W, H), Image.LANCZOS)

def chip(p):
    txt = 'FOR OPERATIONS LEADERS'; w = p.tw(txt, 26, 800)
    p.rect(90, 92, 90 + w + 48, 148, INK, r=28); p.text(114, 130, txt, 26, 800, WHITE)

def illustrative(p):
    p.text(W - 90, 130, 'Illustrative', 24, 600, MUTE, anchor='rs')

def marker_line(p, x, y, s, size, hl=True):
    w = p.tw(s, size, 800)
    if hl: p.rect(x - 14, y - size * 0.84, x + w + 14, y + size * 0.2, AMB)
    p.text(x, y, s, size, 800, INK)

# ---- systems and nodes
NODES = {'ERP': (250, 760), 'Warehouse': (830, 700), 'EDI feed': (220, 1100), 'Portal': (850, 1090), 'Spreadsheet': (540, 920)}
EDGES = [('ERP', 'Spreadsheet'), ('Spreadsheet', 'Warehouse'), ('EDI feed', 'ERP'), ('Warehouse', 'Portal'), ('EDI feed', 'Spreadsheet'), ('Spreadsheet', 'Portal')]
COSTLY = ('ERP', 'Spreadsheet')

def node(p, name, a=1.0, hot=False):
    x, y = NODES[name]; w = max(p.tw(name, 36, 800) + 60, 180)
    p.rect(x - w / 2 + 4, y - 44 + 8, x + w / 2 + 4, y + 44 + 8, (232, 226, 217), r=26)
    p.rect(x - w / 2, y - 44, x + w / 2, y + 44, NODE, r=26, outline=(RED if hot else INK), width=(7 if hot else 4))
    p.text(x, y + 13, name, 36, 800, INK, anchor='ms')

def edge(p, e, a=1.0, state='plain', t=0.0):
    (x0, y0), (x1, y1) = NODES[e[0]], NODES[e[1]]
    col = {'plain': (150, 142, 132), 'fade': (226, 220, 211), 'hot': RED, 'bridge': GREEN}[state]
    wd = {'plain': 7, 'fade': 5, 'hot': 14, 'bridge': 16}[state]
    q = 1.0
    xe, ye = lerp(x0, x1, a), lerp(y0, y1, a)
    p.line([(x0, y0), (xe, ye)], col, wd)
    if state in ('plain', 'hot') and a >= 1:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        p.ell(mx, my, 20, 20, AMB if state == 'plain' else RED, outline=INK, width=4)   # the handoff dot

def desk(p, t):
    # a person between two screens, retyping
    p.rect(0, 1380, W, 1600, (226, 212, 192)); p.rect(60, 1370, W - 60, 1410, (150, 90, 50), r=14)
    for x0, lab in ((60, 'Orders'), (640, 'Shipping')):
        p.rect(x0, 900, x0 + 380, 1210, INK, r=22); p.rect(x0 + 14, 914, x0 + 366, 1196, (236, 244, 252), r=12)
        p.text(x0 + 190, 980, lab, 40, 800, INK, anchor='ms')
        for k in range(4): p.rect(x0 + 40, 1020 + k * 40, x0 + 340 - (k % 2) * 80, 1040 + k * 40, (150, 164, 182), r=6)
        p.rect(x0 + 170, 1210, x0 + 210, 1290, (90, 90, 96)); p.rect(x0 + 120, 1290, x0 + 260, 1310, (90, 90, 96), r=8)
    # person
    cx = 540; p.rect(cx - 70, 1100, cx + 70, 1380, SHIRT, r=60); p.ell(cx, 1030, 56, 60, SKIN)
    p.line([(cx - 60, 1200), (cx - 150, 1290)], SHIRT, 34); p.line([(cx + 60, 1200), (cx + 150, 1290)], SHIRT, 34)
    # data hopping between screens (typing by hand)
    for k in range(3):
        ph = (t * 0.9 + k / 3) % 1.0
        x = lerp(400, 680, ph); y = 1140 - 80 * math.sin(math.pi * ph)
        p.rect(x - 22, y - 14, x + 22, y + 14, AMB, r=7)

def calendar(p, t, fill):
    p.text(W / 2, 520, 'Discovery', 70, 800, INK, anchor='ms')
    x0, y0 = 150, 640; cw, ch = 156, 130
    for wk in range(2):
        for d in range(5):
            idx = wk * 5 + d
            on = idx < fill
            p.rect(x0 + d * (cw + 10), y0 + wk * (ch + 30), x0 + d * (cw + 10) + cw, y0 + wk * (ch + 30) + ch, AMB if on else WHITE, r=18, outline=INK, width=4)
            p.text(x0 + d * (cw + 10) + cw / 2, y0 + wk * (ch + 30) + 82, str(idx + 1), 48, 800, INK, anchor='ms')
    p.text(W / 2, 1060, 'One to two weeks', 56, 700, INK, anchor='ms')

def mapscene(p, t, ph, phase):
    # phase: 'map' nodes+edges appear, 'hot' costliest highlighted, 'quote', 'bridge'
    names = list(NODES)
    for i, n in enumerate(names):
        if ph > i / len(names) * 0.7: pass
    for e in EDGES:
        st = 'plain'
        if phase in ('hot', 'quote', 'bridge'):
            st = 'hot' if (e == COSTLY and phase == 'hot') else ('bridge' if (e == COSTLY and phase == 'bridge') else ('plain' if e == COSTLY else 'fade'))
        i = EDGES.index(e); a = clamp((ph - 0.12 * i) / 0.25, 0, 1) if phase == 'map' else 1
        if a > 0: edge(p, e, a, st)
    for i, n in enumerate(names):
        a = 1 if phase != 'map' else clamp((ph - 0.08 * i) / 0.2, 0, 1)
        if a > 0.01:
            node(p, n, hot=(phase == 'hot' and n in COSTLY))

def quote_doc(p, y):
    p.rect(230, y, 850, y + 440, WHITE, r=30, outline=INK, width=6)
    p.text(540, y + 90, 'Fixed quote', 60, 800, INK, anchor='ms')
    p.text(540, y + 140, 'First build', 38, 600, MUTE, anchor='ms')
    for k in range(3): p.rect(290, y + 185 + k * 50, 790 - (k % 2) * 140, y + 207 + k * 50, GREY, r=8)
    p.rect(290, y + 350, 560, y + 392, AMB, r=21)

def endcard(p, t):
    lg = logo(420, 'light'); p.paste(lg, (W - 420) / 2, 470)
    p.text(W / 2, 800, 'Want to see where your', 62, 800, INK, anchor='ms')
    p.text(W / 2, 880, 'handoffs break?', 62, 800, INK, anchor='ms')
    b = ease_out(prog(t, cs(6) + 1.75, 0.4))
    txt = 'Book a free technology review'; tw = p.tw(txt, 50, 800); bw, bh = tw + 110, 128; x0 = (W - bw) / 2; y0 = 970
    p.rect(x0, y0, x0 + bw, y0 + bh, mix(BG, AMB, b), r=64)
    p.text(W / 2, y0 + 82, txt, 50, 800, mix(BG, INK, b), anchor='ms')
    p.text(W / 2, y0 + bh + 100, 'platsera.com', 46, 700, mix(BG, INK, b), anchor='ms')

def captions(p, t):
    for c in C:
        if c['start'] - 0.06 <= t <= c['end'] + 0.12:
            f = font(40 * S, 600); lines = wrap(c['text'], f, (W - 220) * S)
            hh = 54 * len(lines) + 34; y0 = 1716 - hh / 2
            p.rect(90, y0, W - 90, y0 + hh, WHITE, r=24)
            for i, ln in enumerate(lines): p.text(W / 2, y0 + 58 + i * 54, ln, 40, 600, INK, anchor='ms')

def frame(t):
    p = Pen()
    if t < cs(1) - 0.05:                      # hook + desk
        marker_line(p, 90, 330, 'What happens', 96, hl=False)
        marker_line(p, 90, 442, 'after the', 96, hl=False)
        marker_line(p, 90, 554, 'technology', 96)
        marker_line(p, 90, 666, 'review?', 96)
        p.rect(0, 700, W, 1620, (243, 236, 226)); desk(p, t)
        chip(p)
    elif t < cs(2) - 0.05:                    # calendar
        fill = int(clamp(prog(t, cs(1) + 0.2, 1.9), 0, 1) * 10 + 0.001)
        calendar(p, t, fill); chip(p); illustrative(p)
    elif t < cs(5) - 0.05:                    # map, costliest, quote
        if t < cs(3) - 0.05:
            p.text(W / 2, 540, 'Your systems', 70, 800, INK, anchor='ms')
            mapscene(p, t, prog(t, cs(2) + 0.1, 2.3), 'map')
        elif t < cs(4) - 0.05:
            p.text(W / 2, 540, 'The costliest handoff', 64, 800, INK, anchor='ms')
            mapscene(p, t, 1, 'hot')
        else:
            q = ease_out(prog(t, cs(4), 0.5))
            p.text(W / 2, 540, 'First build', 70, 800, INK, anchor='ms')
            mapscene(p, t, 1, 'quote')
            quote_doc(p, 1190 + (1 - q) * 700)
        chip(p); illustrative(p)
    elif t < cs(6) - 0.05:                    # one defined build
        p.text(W / 2, 540, 'One defined build', 70, 800, INK, anchor='ms')
        g = ease_out(prog(t, cs(5) + 0.1, 0.9))
        mapscene(p, t, 1, 'bridge')
        chip(p); illustrative(p)
    else:
        q = ease_out(prog(t, cs(6) - 0.05, 0.25)); ep = Pen(); endcard(ep, t); p.im = ep.im
    captions(p, t)
    if t < cs(6) - 0.05:
        lg = logo(190, 'light'); p.paste(lg, 90, 1840 - lg.height)
    return p.out()

if __name__ == '__main__' and sys.argv[1] == 'stills':
    for tt in sys.argv[2:]: frame(float(tt)).save(f'stills_{tt}.png')
if __name__ == '__main__' and sys.argv[1] == 'render':
    out = sys.argv[2]; n = int(round(TOTAL * FPS))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709',
                           '-color_trc', 'bt709', '-colorspace', 'bt709', out], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('done', out)
