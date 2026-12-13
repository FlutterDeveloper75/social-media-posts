"""wk5 HVAC story film: Think Facebook is just for young people? (P5 myth). Illustrated, 1080x1920."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from filmlib import *

C, TOTAL = load_timeline('timeline.json')
def cs(i): return C[i]['start']

WOOD = (150, 98, 62); WOOD_D = (120, 76, 46)
GRAY_HAIR = 'gray'


def time_label(p, s, sub=None):
    p.text(W / 2, 300, s, 80, 800, INK, anchor='ms')
    if sub: p.text(W / 2, 358, sub, 34, 700, MUTE, anchor='ms')


def kitchen(p, t, morning=True):
    p.rect(0, 640, W, 1600, (244, 236, 224))
    p.rect(0, 1500, W, 1600, FLOOR)
    # window with morning light
    p.rect(640, 640, 980, 1000, (196, 222, 244), r=12); p.rect(640, 815, 980, 825, (244, 236, 224)); p.rect(805, 640, 815, 1000, (244, 236, 224))
    if morning:
        p.ell(900, 700, 46, 46, (255, 226, 140))
    # table
    p.rect(110, 1330, W - 110, 1372, WOOD, r=10)
    p.rect(190, 1372, 250, 1580, WOOD_D); p.rect(W - 250, 1372, W - 190, 1580, WOOD_D)


def mug(p, cx, cy, t, steam=True):
    p.rect(cx - 44, cy - 60, cx + 44, cy + 20, (236, 120, 70), r=12)
    p.rect(cx + 40, cy - 40, cx + 76, cy - 4, (236, 120, 70), r=14); p.rect(cx + 50, cy - 30, cx + 66, cy - 14, (244, 236, 224), r=6)
    if steam:
        for k, dx in enumerate((-18, 14)):
            ph = t * 2.2 + k * 1.4
            p.line([(cx + dx + math.sin(ph + j * 0.9) * 7, cy - 80 - j * 20) for j in range(4)], (214, 208, 200), 6)


def post_card(p, x0, y0, w, shop='Sample Heating and Air', line='Furnace replaced today in Schaumburg', heart_a=0.0, scale=1.0):
    """A generic social post: header, job photo, caption line, heart."""
    s = scale
    h = 560 * s
    p.rect(x0, y0, x0 + w, y0 + h, WHITE, r=int(22 * s))
    p.ell(x0 + 50 * s, y0 + 56 * s, 26 * s, 26 * s, AMB)
    p.text(x0 + 92 * s, y0 + 52 * s, shop, int(26 * s), 800, INK)
    p.text(x0 + 92 * s, y0 + 82 * s, 'Illustrative', int(20 * s), 600, MUTE)
    # job photo: a clean new furnace on a wall
    px0, py0, px1, py1 = x0 + 20 * s, y0 + 108 * s, x0 + w - 20 * s, y0 + 410 * s
    p.rect(px0, py0, px1, py1, (232, 226, 216), r=int(12 * s))
    fx0, fx1 = (px0 + px1) / 2 - 110 * s, (px0 + px1) / 2 + 110 * s
    p.rect(fx0, py0 + 40 * s, fx1, py1 - 22 * s, (214, 218, 224), r=int(10 * s))
    p.rect(fx0 + 20 * s, py0 + 64 * s, fx1 - 20 * s, py0 + 120 * s, (176, 182, 192), r=int(6 * s))
    p.ell(fx1 - 46 * s, py1 - 70 * s, 16 * s, 16 * s, GREEN)
    p.text(x0 + 24 * s, y0 + 456 * s, line, int(25 * s), 700, INK)
    hc = mix((190, 190, 190), RED, heart_a)
    heart(p, x0 + 52 * s, y0 + 504 * s, 16 * s * (1 + 0.35 * math.sin(heart_a * math.pi)), hc)
    return h


def s0(p, t):
    marker_line(p, 90, 330, 'Think Facebook is', 86, hl=False)
    marker_line(p, 90, 440, 'just for young', 86)
    marker_line(p, 90, 550, 'people?', 86)
    kitchen(p, t, True)
    seated(p, 380, 1330, 1.15, SKIN[0], (180, 96, 110), hair_style=GRAY_HAIR, arm=(560, 1180))
    mug(p, 800, 1310, t)
    phone(p, 520, 1120, 640, 1290)


def s1(p, t):
    time_label(p, 'Morning', 'Schaumburg (illustrative)')
    kitchen(p, t, True)
    seated(p, 330, 1330, 1.15, SKIN[0], (180, 96, 110), hair_style=GRAY_HAIR, arm=(520, 1140))
    mug(p, 800, 1310, t)
    # phone in hand, feed scrolling
    sc = (t - cs(1)) * 260
    x0, y0 = 480, 1000
    phone(p, x0, y0, x0 + 200, y0 + 340)
    for k in range(4):
        yy = y0 + 40 + ((k * 90 - sc) % 360) - 20
        if y0 + 30 < yy < y0 + 300:
            p.rect(x0 + 22, yy, x0 + 178, yy + 62, (232, 226, 216), r=8)
            p.ell(x0 + 40, yy + 16, 8, 8, AMB)
    p.rect(180, 1560, W - 180, 1566, LINE)


def s2(p, t):
    time_label(p, 'A local shop', None)
    q = ease_out(prog(t, cs(2) + 0.1, 0.45))
    like = ease_out(prog(t, cs(2) + 1.6, 0.35))
    x0, w = 120, 840
    sc = w / 560.0
    y0 = 440 + (1 - q) * 60
    p.rect(x0 - 40, y0 - 40, x0 + w + 40, y0 + 560 * sc + 40, (236, 230, 220), r=60)
    post_card(p, x0, y0, w, heart_a=like, scale=sc)
    # tap ring on heart
    tap = cs(2) + 1.5
    if tap <= t < tap + 0.45:
        qq = prog(t, tap, 0.45); r = 20 + 60 * qq
        hx, hy = x0 + 52 * sc, y0 + 504 * sc
        p.d.ellipse([(hx - r) * S, (hy - r) * S, (hx + r) * S, (hy + r) * S], outline=INK, width=int((6 * (1 - qq) + 1) * S))
    seated(p, 540, 1700, 0.0001) if False else None


def s3(p, t):
    time_label(p, '3 weeks later', None)
    p.rect(0, 560, W, 1600, (222, 228, 236))
    p.rect(0, 1500, W, 1600, (190, 190, 192))
    # furnace with a dark pilot light, frost
    p.rect(330, 880, 750, 1500, (208, 212, 220), r=18)
    p.rect(370, 930, 710, 1030, (170, 176, 186), r=10)
    p.ell(540, 1220, 36, 36, (90, 90, 96)); p.text(540, 1340, 'OFF', 44, 800, REDT, anchor='ms')
    # cold air marks
    for k in range(6):
        a = (t * 1.2 + k * 0.7) % 3.0
        x = 160 + (k % 3) * 340 + math.sin(a * 2 + k) * 14
        y = 700 + (k // 3) * 250 + a * 14
        p.line([(x - 18, y), (x + 18, y)], (120, 160, 210), 6); p.line([(x, y - 18), (x, y + 18)], (120, 160, 210), 6)
        p.line([(x - 13, y - 13), (x + 13, y + 13)], (120, 160, 210), 5); p.line([(x - 13, y + 13), (x + 13, y - 13)], (120, 160, 210), 5)
    # thermometer
    p.rect(800, 760, 890, 1180, WHITE, r=40, outline=INK, width=6)
    p.ell(845, 1130, 52, 52, (120, 160, 210)); p.rect(830, 880, 860, 1130, (120, 160, 210), r=14)
    p.text(845, 1260, '58', 52, 800, INK, anchor='ms')


def s4(p, t):
    time_label(p, 'She remembers the shop', None) if False else time_label(p, 'She remembers', None)
    p.rect(0, 560, W, 1600, (244, 236, 224))
    p.rect(0, 1500, W, 1600, FLOOR)
    figure(p, 330, 1500, 1.15, SKIN[0], (180, 96, 110), hair_style=GRAY_HAIR, arm=(500, 1080))
    phone(p, 470, 940, 650, 1180)
    # remembered post floats in a thought bubble
    a = ease_out(prog(t, cs(4) + 0.15, 0.45))
    if a > 0:
        p.ell(330, 780, 22 * a, 16 * a, WHITE); p.ell(380, 720, 32 * a, 24 * a, WHITE)
        x0, y0, w = 440, 450 + (1 - a) * 40, 520
        post_card(p, x0, y0, w, line='Furnace replaced today', heart_a=1.0, scale=w / 560.0 * 0.95)


def end(p, t):
    endcard(p, t, cs(5), 'Want more customers', 'finding you?', 'Book your 30 minute review', 'platsera.com/growth')


frame = make_frame(C, [s0, s1, s2, s3, s4], 'FOR HVAC AND TRADES OWNERS', end)
if __name__ == '__main__':
    cli(frame, TOTAL)
