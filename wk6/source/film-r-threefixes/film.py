"""wk6 restaurant story film: three fixes for a made-up cafe page (P7). Illustrated, 1080x1920."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from filmlib import *

C, TOTAL = load_timeline('timeline.json')
def cs(i): return C[i]['start']

BRICK = (196, 120, 90); WOOD = (150, 98, 62); WOOD_D = (120, 76, 46); DARKC = (74, 58, 52)
PX0, PY0, PX1, PY1 = 210, 400, 870, 1250


def cup(p, cx, cy, sc, bright, t=0.0, steam=True):
    body = (250, 250, 246) if bright else (120, 108, 100)
    p.poly([(cx - 70 * sc, cy - 40 * sc), (cx + 70 * sc, cy - 40 * sc), (cx + 48 * sc, cy + 50 * sc), (cx - 48 * sc, cy + 50 * sc)], body)
    p.rect(cx + 60 * sc, cy - 20 * sc, cx + 100 * sc, cy + 14 * sc, body, r=int(14 * sc))
    p.ell(cx, cy - 40 * sc, 70 * sc, 14 * sc, (196, 140, 96) if bright else (90, 76, 68))
    if bright:
        heart(p, cx, cy - 42 * sc, 12 * sc, (250, 236, 214))
        if steam:
            for k, dx in enumerate((-24, 14)):
                ph = t * 2.2 + k * 1.4
                p.line([(cx + dx * sc + math.sin(ph + j * 0.9) * 7, cy - 70 * sc - j * 20 * sc) for j in range(4)], (240, 230, 214), 6)


def page(p, t, hours=False, photo=False, special=False, hl=None, ph=0.0):
    """The made-up cafe page. hours/photo/special switch each fix on. Returns row y positions."""
    phone(p, PX0, PY0, PX1, PY1)
    sx0, sx1 = PX0 + 24, PX1 - 24
    # cover
    cov = mix(DARKC, (255, 226, 170), 1.0 if photo else 0.0)
    p.rect(sx0 + 4, PY0 + 40, sx1 - 4, PY0 + 330, cov, r=18)
    cup(p, (sx0 + sx1) / 2, PY0 + 210, 1.5, photo, t)
    # name
    p.text(sx0 + 24, PY0 + 400, 'Sample Cafe', 46, 800, INK)
    p.text(sx0 + 24, PY0 + 440, 'Logan Square (illustrative)', 26, 600, MUTE)
    # hours row
    hy = PY0 + 480
    p.rect(sx0 + 14, hy, sx1 - 14, hy + 76, (238, 242, 236) if hours else (248, 236, 232), r=14)
    p.ell(sx0 + 56, hy + 38, 16, 16, GREEN if hours else RED)
    p.text(sx0 + 88, hy + 49, 'Open today 8 AM to 3 PM' if hours else 'Hours: out of date', 30, 700, INK)
    # latest post row
    py = PY0 + 580
    p.rect(sx0 + 14, py, sx1 - 14, py + 100, (255, 244, 214) if special else (240, 238, 234), r=14)
    p.ell(sx0 + 56, py + 50, 18, 18, AMB if special else (190, 186, 180))
    p.text(sx0 + 88, py + 44, "Today's special: cinnamon latte" if special else 'Latest post: October', 28, 700, INK if special else MUTE)
    p.text(sx0 + 88, py + 80, 'Posted this morning' if special else 'No new posts', 22, 600, GREEN if special else MUTE)
    return hy, py


def tag(p, x, y, txt, a=1.0, fill=RED):
    if a <= 0: return
    w = p.tw(txt, 34, 800) + 56
    p.rect(x, y - 30 * a, x + w, y + 42 * a, mix(BG, fill, a), r=36)
    p.text(x + 28, y + 24, txt, 34, 800, mix(BG, WHITE, a))


def s0(p, t):
    marker_line(p, 90, 330, 'What would we fix', 88, hl=False)
    marker_line(p, 90, 440, 'on your page?', 88)
    p.rect(0, 540, W, 1620, BG)
    global PY0, PY1
    o = (PX0, PY0, PX1, PY1)
    # smaller cover shot of the page below the headline
    import builtins
    sh = 220
    PY0_, PY1_ = 560, 1410
    globals()['PY0'], globals()['PY1'] = PY0_, PY1_
    page(p, t)
    globals()['PY0'], globals()['PY1'] = o[1], o[3]


def s1(p, t):
    p.text(W / 2, 290, 'A made-up cafe', 84, 800, INK, anchor='ms'); p.text(W / 2, 348, 'Logan Square (illustrative)', 34, 700, MUTE, anchor='ms')
    page(p, t)
    a1 = ease_out(prog(t, cs(1) + 2.3, 0.3)); a2 = ease_out(prog(t, cs(1) + 3.45, 0.3))
    tag(p, 700, PY0 + 515, 'Old hours', a1)
    tag(p, 680, PY0 + 180, 'Dark photo', a2)


def s2(p, t):
    p.text(W / 2, 290, 'Three fixes', 84, 800, INK, anchor='ms')
    f1, f2, f3 = cs(2) + 1.15, cs(2) + 2.2, cs(2) + 3.2
    page(p, t, hours=t >= f1, photo=t >= f2, special=t >= f3)
    for k, (tt, txt) in enumerate(((f1, '1  Right hours'), (f2, '2  A bright photo'), (f3, "3  Today's special"))):
        a = ease_out(prog(t, tt, 0.35)); y = 1300 + k * 100
        if a > 0:
            p.rect(210, y, 870, y + 80, mix(BG, (255, 244, 214), a), r=40)
            p.ell(256, y + 40, 20, 20, mix(BG, GREEN, a)); p.text(250, y + 52, '✓', 30, 800, mix(BG, WHITE, a), anchor='ms') if False else None
            p.text(300, y + 54, txt, 36, 800, mix(BG, INK, a))


def s3(p, t):
    p.text(W / 2, 300, 'Saturday morning', 84, 800, INK, anchor='ms')
    p.rect(0, 420, W, 1000, (190, 214, 238))
    p.rect(0, 1000, W, 1560, (150, 150, 152)); p.rect(0, 1380, W, 1420, (240, 240, 236))
    p.rect(300, 520, 1020, 1380, BRICK); p.rect(300, 520, 1020, 600, (92, 70, 66))
    p.rect(420, 620, 900, 700, WHITE, r=14); p.text(660, 680, 'CAFE', 54, 800, INK, anchor='ms')
    p.poly([(300, 760), (1020, 760), (990, 840), (330, 840)], (60, 120, 100))
    for k in range(7): p.rect(300 + k * 103, 760, 300 + k * 103 + 51, 840, (250, 246, 240))
    p.rect(700, 860, 920, 1380, (236, 244, 252), r=8); p.rect(712, 872, 908, 1368, (200, 220, 240), r=6)
    p.rect(760, 1000, 840, 1040, (40, 170, 90), r=10); p.text(800, 1030, 'OPEN', 28, 800, WHITE, anchor='ms')
    p.rect(340, 880, 640, 1180, (236, 244, 252), r=8); p.rect(340, 1020, 640, 1030, (150, 164, 182))
    q = ease_in_out(prog(t, cs(3) + 0.9, 1.3)); x = lerp(-60, 690, q)
    figure(p, x, 1500, 1.15, SKIN[1], (236, 160, 60), (40, 30, 28), (70, 74, 92), walk=math.sin(t * 7) if q < 1 else 0, hair_style='long')
    # tiny phone in her hand shown early
    if q < 0.95:
        phone(p, x + 52, 1190, x + 112, 1280)


def end(p, t):
    endcard(p, t, cs(4), 'Want more customers', 'finding you?', 'Book your 30 minute review', 'platsera.com/growth')


frame = make_frame(C, [s0, s1, s2, s3], 'FOR RESTAURANT OWNERS', end)
if __name__ == '__main__':
    cli(frame, TOTAL)
