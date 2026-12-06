"""Word of mouth HVAC story film (wk4). Illustrated, 1080x1920, drawn at 2x and downsampled. Adapted from film-dec8."""
import sys, json, math, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/social-media-posts/wk2/source')
import lib
lib.BRAND = '/tmp/claude-0/-home-claude-social-media-posts/988d2154-4ea4-5f85-b628-2be9f0c01349/scratchpad/brand'
from lib import font, logo, wrap, ease_out, ease_in_out, prog, clamp, mix, lerp

W, H, FPS, S = 1080, 1920, 30, 2
TL = json.load(open('timeline.json'))
C = TL['caps']; TOTAL = TL['total']
BG = (250, 246, 240); INK = (22, 21, 20); MUTE = (118, 111, 103); LINE = (226, 220, 211)
AMB = (255, 192, 0); RED = (240, 55, 6); REDT = (196, 45, 4); WHITE = (255, 255, 255)
SOFA = (196, 104, 74); SOFA_D = (164, 82, 56); WALL = (243, 236, 226); FLOOR = (226, 212, 192)
SKIN = [(222, 172, 132), (171, 117, 84), (240, 200, 165)]
SHIRT = [(52, 92, 140), (233, 140, 60), (110, 160, 120)]

def cs(i):
    return C[i]['start']


class Pen:
    """Draw in 1080x1920 units on a 2x canvas."""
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
    def poly(self, pts, fill):
        self.d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
    def text(self, x, y, s, size, weight=700, fill=INK, anchor='ls'):
        self.d.text((x * S, y * S), s, font=font(size * S, weight), fill=fill, anchor=anchor)
    def tw(self, s, size, weight=700):
        return font(size * S, weight).getlength(s) / S
    def paste(self, im, x, y):
        im2 = im.resize((im.width * S, im.height * S), Image.LANCZOS)
        self.im.paste(im2, (int(x * S), int(y * S)), im2 if im2.mode == 'RGBA' else None)
    def out(self):
        return self.im.resize((W, H), Image.LANCZOS)


def chip(p, a=1.0):
    txt = 'FOR HVAC OWNERS'; w = p.tw(txt, 26, 800)
    p.rect(90, 92, 90 + w + 48, 148, mix(BG, INK, a), r=28)
    p.text(114, 130, txt, 26, 800, mix(BG, WHITE, a))


def illustrative(p, a=1.0):
    if a > 0.01: p.text(W - 90, 130, 'Illustrative story', 24, 600, mix(BG, MUTE, a), anchor='rs')


def marker_line(p, x, y, s, size, a=1.0, hl=True):
    w = p.tw(s, size, 800)
    if hl: p.rect(x - 14, y - size * 0.84, x + w + 14, y + size * 0.2, mix(BG, AMB, a))
    p.text(x, y, s, size, 800, mix(BG, INK, a))


def person(p, cx, base, scale=1.0, skin=SKIN[0], shirt=SHIRT[0], arm_up=0.0, sit=True):
    """Simple flat figure. base = seat line y."""
    h = 230 * scale; hw = 62 * scale
    p.rect(cx - hw, base - h, cx + hw, base, shirt, r=int(54 * scale))          # torso
    p.ell(cx, base - h - 58 * scale, 52 * scale, 56 * scale, skin)               # head
    if sit:
        p.rect(cx - hw + 4, base - 30 * scale, cx + hw + 70 * scale, base + 26 * scale, mix(shirt, INK, .35), r=int(26 * scale))  # lap
        p.rect(cx + hw + 40 * scale, base, cx + hw + 76 * scale, base + 120 * scale, mix(shirt, INK, .35), r=int(16 * scale))     # shins
    if arm_up > 0:
        ax, ay = cx + hw * 0.6, base - h * 0.55
        hx, hy = cx + hw + 40 * scale, base - h * (0.55 + 0.25 * arm_up)
        p.line([(ax, ay), (hx, hy)], shirt, 34 * scale); p.ell(hx, hy, 18 * scale, 18 * scale, skin)
        return hx, hy
    return None


def living_room(p, a=1.0):
    p.rect(0, 760, W, 1560, WALL)
    p.rect(0, 1440, W, 1560, FLOOR)
    # window at dusk
    p.rect(130, 840, 400, 1080, (52, 62, 96), r=10); p.rect(130, 955, 400, 965, WALL); p.rect(260, 840, 270, 1080, WALL)
    p.ell(330, 890, 22, 22, (255, 214, 140))
    # clock at 6:00
    cx, cy = 820, 900
    p.ell(cx, cy, 70, 70, WHITE, outline=INK, width=6)
    p.line([(cx, cy), (cx, cy - 50)], INK, 7); p.line([(cx, cy), (cx, cy + 36)], INK, 9)
    p.ell(cx, cy, 8, 8, INK)
    # sofa
    p.rect(110, 1150, 970, 1380, SOFA, r=60)
    p.rect(150, 1250, 930, 1420, SOFA_D, r=40)
    # family
    hand = person(p, 520, 1290, 1.0, SKIN[0], SHIRT[0], arm_up=1.0)
    return hand


PH_X0, PH_Y0, PH_X1, PH_Y1 = 160, 300, 920, 1600   # phone at full size


def phone_rect(z, hand):
    hx, hy = hand
    small = (hx - 26, hy - 92, hx + 26, hy + 8)
    return tuple(lerp(s, b, z) for s, b in zip(small, (PH_X0, PH_Y0, PH_X1, PH_Y1)))


def s1(p, t):
    chip(p)
    marker_line(p, 90, 330, 'A neighbor', 96, hl=False)
    marker_line(p, 90, 442, 'recommends you.', 96, hl=False)
    marker_line(p, 90, 554, 'Then your', 96, hl=False)
    marker_line(p, 90, 666, 'page decides.', 96)
    hand = living_room(p)
    # phone glow in hand
    x0, y0, x1, y1 = phone_rect(0, hand)
    p.rect(x0, y0, x1, y1, INK, r=10); p.rect(x0 + 5, y0 + 8, x1 - 5, y1 - 8, (255, 236, 190), r=6)




def unit(p, cx, cy, sc=1.0, t=0.0, steam=True):
    """A finished furnace install on a wall, with a green check badge."""
    p.rect(cx - 170 * sc, cy - 150 * sc, cx + 170 * sc, cy + 130 * sc, (236, 240, 244), r=int(18 * sc))
    p.rect(cx - 140 * sc, cy - 120 * sc, cx + 140 * sc, cy + 40 * sc, (205, 214, 224), r=int(10 * sc))
    for k in range(6):
        yy = cy - 100 * sc + k * 22 * sc
        p.rect(cx - 120 * sc, yy, cx + 120 * sc, yy + 8 * sc, (150, 164, 182), r=3)
    p.rect(cx - 140 * sc, cy + 60 * sc, cx + 140 * sc, cy + 110 * sc, (214, 220, 228), r=int(8 * sc))
    p.ell(cx + 105 * sc, cy + 85 * sc, 12 * sc, 12 * sc, (40, 170, 90))
    p.ell(cx + 150 * sc, cy - 130 * sc, 40 * sc, 40 * sc, (40, 170, 90))
    p.line([(cx + 134 * sc, cy - 130 * sc), (cx + 146 * sc, cy - 116 * sc), (cx + 168 * sc, cy - 146 * sc)], WHITE, 9 * sc)


def card(p, x0, y0, w, kind, t=0.0, likes=None, a=1.0):
    """kind 'old' or 'new'. Height 760."""
    h = 760
    p.rect(x0, y0, x0 + w, y0 + h, WHITE, r=28)
    if kind == 'old':
        p.ell(x0 + 64, y0 + 68, 34, 34, (200, 196, 190))
        p.text(x0 + 116, y0 + 62, 'Your shop', 36, 800, (110, 106, 100))
        p.text(x0 + 116, y0 + 104, 'Last post: last February', 32, 700, REDT)
        p.rect(x0 + 24, y0 + 140, x0 + w - 24, y0 + 600, (222, 219, 214), r=18)
        cx, cy = x0 + w / 2, y0 + 370
        p.rect(cx - 150, cy - 120, cx + 150, cy + 100, (236, 234, 230), r=16)
        for k in range(5): p.rect(cx - 110, cy - 90 + k * 24, cx + 110, cy - 82 + k * 24, (214, 210, 204), r=3)
        p.rect(cx - 120, cy + 50, cx + 120, cy + 84, (226, 222, 216), r=8)
        p.text(x0 + 30, y0 + 668, 'Spring tune-ups are open!', 30, 600, (140, 136, 130))
        p.text(x0 + 30, y0 + 724, '2 likes', 28, 600, (160, 156, 150))
    else:
        p.ell(x0 + 64, y0 + 68, 34, 34, AMB)
        p.text(x0 + 116, y0 + 62, 'The other shop', 36, 800, INK)
        p.ell(x0 + 128, y0 + 94, 9, 9, (40, 170, 90))
        p.text(x0 + 146, y0 + 104, '1 hour ago', 32, 700, (30, 140, 70))
        p.rect(x0 + 24, y0 + 140, x0 + w - 24, y0 + 600, (190, 214, 238), r=18)
        unit(p, x0 + w / 2, y0 + 370, 1.0, t)
        p.text(x0 + 30, y0 + 668, 'Finished install today', 30, 700, INK)
        n = likes if likes is not None else 46
        heart(p, x0 + 46, y0 + 714, 15, RED)
        p.text(x0 + 74, y0 + 724, f'{n} likes', 28, 700, RED)


def heart(p, cx, cy, r, col):
    p.ell(cx - r * .5, cy - r * .3, r * .55, r * .55, col); p.ell(cx + r * .5, cy - r * .3, r * .55, r * .55, col)
    p.poly([(cx - r * 1.02, cy - r * .12), (cx + r * 1.02, cy - r * .12), (cx, cy + r * 1.0)], col)


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'cards':
    p = Pen()
    card(p, 40, 400, 480, 'old'); card(p, 560, 400, 480, 'new', t=0.3)
    p.out().resize((360, 640)).save('/tmp/f8_cards_small.png'); p.out().crop((0, 380, 1080, 1180)).save('/tmp/f8_cards_full.png')


# ---------------- phone feed ----------------
SW, SH = 716, 1256            # screen size inside the bezel (full-size phone)
CW, CH, GAP, TOP = 668, 760, 30, 96
OLD_I, NEW_I = 3, 4

def card_top(i): return TOP + i * (CH + GAP)
SC_OLD = card_top(OLD_I) - (SH - CH) / 2 + 30
SC_NEW = card_top(NEW_I) - (SH - CH) / 2 + 30

def scroll(t):
    a = cs(1) + 0.85; b = cs(2) - 0.05
    if t < a: return 0.0
    if t < b: return SC_OLD * ease_out(prog(t, a, b - a))
    c = cs(3) + 0.05
    if t < c: return SC_OLD
    return lerp(SC_OLD, SC_NEW, ease_in_out(prog(t, c, 0.7)))


class SubPen(Pen):
    def __init__(self, w, h, bg):
        self.im = Image.new('RGB', (w * S, h * S), bg); self.d = ImageDraw.Draw(self.im); self.w, self.h = w, h


def generic_card(p, x0, y0, k):
    tones = [(214, 228, 240), (236, 222, 240), (222, 238, 224)]
    p.rect(x0, y0, x0 + CW, y0 + CH, WHITE, r=28)
    p.ell(x0 + 64, y0 + 68, 34, 34, (210, 206, 200))
    p.rect(x0 + 116, y0 + 44, x0 + 380, y0 + 70, (226, 222, 216), r=12)
    p.rect(x0 + 116, y0 + 86, x0 + 280, y0 + 106, (236, 232, 226), r=10)
    p.rect(x0 + 24, y0 + 140, x0 + CW - 24, y0 + 600, tones[k % 3], r=18)
    p.rect(x0 + 30, y0 + 646, x0 + 520, y0 + 674, (232, 228, 222), r=12)
    p.rect(x0 + 30, y0 + 704, x0 + 220, y0 + 728, (238, 234, 228), r=12)


def screen(t):
    sp = SubPen(SW, SH, (236, 232, 226)); off = scroll(t)
    for i in range(5):
        y = card_top(i) - off
        if y > SH or y + CH < 0: continue
        if i < OLD_I: generic_card(sp, 24, y, i)
        elif i == OLD_I: card(sp, 24, y, CW, 'old')
        else:
            lk = int(round(lerp(12, 46, ease_out(prog(t, cs(3) + 0.8, 1.6)))))
            card(sp, 24, y, CW, 'new', t=t, likes=lk)
            tap = cs(3) + 1.5
            if tap <= t < tap + 0.6:
                q = prog(t, tap, 0.6); r = 40 + 140 * q
                cx, cy = 24 + CW / 2, y + 370
                sp.d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], outline=(255, 255, 255), width=int((10 * (1 - q) + 1) * S))
                sp.ell(cx, cy, 34 * (1 - q * 0.4), 34 * (1 - q * 0.4), (255, 255, 255, 120))
    # header bar
    sp.rect(0, 0, SW, 76, WHITE); sp.text(SW / 2, 52, 'Feed', 32, 800, INK, anchor='ms')
    return sp.im


def draw_phone(p, rect, t):
    x0, y0, x1, y1 = rect; w = x1 - x0
    bez = max(5, 22 * w / (PH_X1 - PH_X0)); r = max(10, 70 * w / (PH_X1 - PH_X0))
    p.rect(x0, y0, x1, y1, INK, r=r)
    sx0, sy0, sx1, sy1 = x0 + bez, y0 + bez, x1 - bez, y1 - bez
    scr = screen(t).resize((max(2, int((sx1 - sx0) * S)), max(2, int((sy1 - sy0) * S))), Image.LANCZOS)
    mask = Image.new('L', scr.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, scr.size[0] - 1, scr.size[1] - 1], int(max(4, (r - bez)) * S), fill=255)
    p.im.paste(scr, (int(sx0 * S), int(sy0 * S)), mask)


# ---------------- house and van ----------------
def restaurant(p, t, a=1.0):
    p.rect(0, 160, W, 1000, (190, 214, 238))                       # sky
    p.rect(0, 1000, W, 1600, (126, 170, 104))                      # lawn
    p.rect(0, 1330, W, 1600, (150, 150, 152))                      # driveway
    p.rect(180, 640, 900, 1130, (196, 120, 90))                    # house
    p.poly([(140, 650), (540, 380), (940, 650)], (92, 70, 66))     # roof
    p.rect(250, 780, 420, 960, (236, 244, 252), r=8); p.rect(250, 862, 420, 870, (150, 164, 182))
    p.rect(660, 780, 830, 960, (236, 244, 252), r=8); p.rect(660, 862, 830, 870, (150, 164, 182))
    p.rect(470, 880, 610, 1130, (120, 70, 40), r=10); p.ell(590, 1010, 9, 9, AMB)
    q = ease_out(prog(t, cs(4) + 0.1, 1.1))
    vx = lerp(-520, 180, q)
    p.rect(vx, 1190, vx + 400, 1380, AMB, r=34)                     # van body
    p.rect(vx + 240, 1140, vx + 400, 1260, AMB, r=26); p.rect(vx + 266, 1160, vx + 380, 1236, (210, 232, 250), r=12)
    p.rect(vx + 30, 1160, vx + 200, 1190, (90, 90, 96), r=8)         # roof rack
    p.ell(vx + 90, 1384, 42, 42, INK); p.ell(vx + 320, 1384, 42, 42, INK)
    p.ell(vx + 90, 1384, 18, 18, (170, 170, 176)); p.ell(vx + 320, 1384, 18, 18, (170, 170, 176))
    person(p, 720, 1130, 0.8, SKIN[0], SHIRT[0], sit=False)
    p.rect(660, 1130, 780, 1200, mix(SHIRT[0], INK, .35), r=16)


# ---------------- end card ----------------
def endcard(p, t):
    lg = logo(420, 'light'); p.paste(lg, (W - 420) / 2, 470)
    p.text(W / 2, 800, 'Want more customers', 68, 800, INK, anchor='ms')
    p.text(W / 2, 884, 'finding you?', 68, 800, INK, anchor='ms')
    b = ease_out(prog(t, cs(5) + 1.55, 0.4))
    txt = 'Book your 30 minute review'; tw = p.tw(txt, 54, 800); bw, bh = tw + 110, 128; x0 = (W - bw) / 2; y0 = 970
    p.rect(x0, y0, x0 + bw, y0 + bh, mix(BG, AMB, b), r=64)
    p.text(W / 2, y0 + 84, txt, 54, 800, mix(BG, INK, b), anchor='ms')
    p.text(W / 2, y0 + bh + 100, 'platsera.com/growth', 46, 700, mix(BG, INK, b), anchor='ms')


def captions(p, t):
    for c in C:
        if c['start'] - 0.06 <= t <= c['end'] + 0.12:
            f = font(40 * S, 600); lines = wrap(c['text'], f, (W - 220) * S)
            hh = 54 * len(lines) + 34; y0 = 1716 - hh / 2
            p.rect(90, y0, W - 90, y0 + hh, WHITE, r=24)
            for i, ln in enumerate(lines):
                p.text(W / 2, y0 + 58 + i * 54, ln, 40, 600, INK, anchor='ms')


def frame(t):
    p = Pen()
    z = ease_in_out(prog(t, cs(1) + 0.05, 0.75))
    if t < cs(4):
        fade = 1 - z
        if fade > 0.01:
            if fade < 1:
                q = Pen(); s1(q, t); base = q.im
                p.im.paste(base); p.im = Image.blend(Image.new('RGB', p.im.size, BG), p.im, fade); p.d = ImageDraw.Draw(p.im)
            else:
                s1(p, t)
        hand = (520 + 102, 1290 - 230 * 0.8)
        draw_phone(p, phone_rect(z, hand), t)
        chip(p); illustrative(p, z)
    rs = cs(4)
    if t >= rs - 0.25 and t < cs(5) + 0.3:
        q = ease_in_out(prog(t, rs - 0.25, 0.45))
        rp = Pen(); restaurant(rp, t)
        if t < rs + 0.2:
            off = int((1 - q) * H * S)
            p.im.paste(rp.im.crop((0, 0, W * S, H * S - off)), (0, off))
        else:
            p.im = rp.im; p.d = ImageDraw.Draw(p.im)
        p.rect(0, 0, W, 170, BG); chip(p); illustrative(p)
    if t >= cs(5) - 0.05:
        q = ease_out(prog(t, cs(5) - 0.05, 0.25))
        ep = Pen(); endcard(ep, t)
        p.im = Image.blend(p.im, ep.im, q) if q < 1 else ep.im; p.d = ImageDraw.Draw(p.im)
    captions(p, t)
    if t < cs(5) - 0.05:
        lg = logo(190, 'light'); p.paste(lg, 90, 1840 - lg.height)
    return p.out()


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'stills':
    for tt in sys.argv[2:]:
        frame(float(tt)).save(f'/tmp/f8_{tt}.png')

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'render':
    out = sys.argv[2]; n = int(round(TOTAL * FPS))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709',
                           '-color_trc', 'bt709', '-colorspace', 'bt709', out], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(frame(i / FPS).tobytes())
        if i % 60 == 0: print(i, n, flush=True)
    ff.stdin.close(); ff.wait(); print('done', out)
