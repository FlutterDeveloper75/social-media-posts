"""wk7 HVAC story film: who posts when your nephew is back at school (P5). Illustrated, 1080x1920. Made-up shop."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from filmlib import *

C, TOTAL = load_timeline(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'timeline.json'))
def cs(i): return C[i]['start']
WOOD = (150, 98, 62); WOOD_D = (120, 76, 46); STEEL = (196, 202, 210); STEEL_D = (150, 158, 170); NEPH = (108, 76, 150); PACK = (226, 120, 44)


def big(p, lines, y=330, size=84, step=100):
    for i, (s, hl) in enumerate(lines):
        marker_line(p, (W - p.tw(s, size, 800)) / 2, y + i * step, s, size, hl=hl)


def room(p, sky=(190, 214, 238), snow=None):
    p.rect(0, 620, W, 1600, (240, 233, 222)); p.rect(0, 1500, W, 1600, FLOOR)
    p.rect(90, 700, 420, 1010, sky, r=14, outline=WHITE, width=16); p.line([(255, 700), (255, 1010)], WHITE, 10)
    if snow is not None:
        for k in range(26):
            x = 100 + (k * 97) % 310; y = 715 + ((k * 61) + snow * 70) % 280
            p.ell(x, y, 6, 6, WHITE)


def post(p, x0, y0, x1, title_, sub, art, a=1.0, age=None, heart_n=True):
    p.rect(x0, y0, x1, y0 + 390, WHITE, r=22, outline=LINE, width=4)
    p.ell(x0 + 52, y0 + 52, 28, 28, AMB)
    p.text(x0 + 96, y0 + 48, 'Sample Heating', 30, 800, INK)
    p.text(x0 + 96, y0 + 82, age or 'Illustrative', 22, 600, MUTE)
    ix0, iy0, ix1, iy1 = x0 + 24, y0 + 106, x1 - 24, y0 + 300
    cx, cy = (ix0 + ix1) / 2, (iy0 + iy1) / 2
    if art == 'thanks':
        p.rect(ix0, iy0, ix1, iy1, (250, 226, 196), r=16)
        for k, c in enumerate([(176, 78, 40), (214, 120, 44), (236, 172, 56), (214, 120, 44), (176, 78, 40)]):
            a_ = math.radians(-64 + k * 32)
            p.line([(cx, cy + 40), (cx + math.sin(a_) * 82, cy + 40 - math.cos(a_) * 82)], c, 34)
        p.ell(cx, cy + 44, 48, 42, (140, 86, 52)); p.ell(cx, cy - 2, 26, 26, (140, 86, 52))
        p.ell(cx - 9, cy - 8, 4, 4, INK); p.ell(cx + 9, cy - 8, 4, 4, INK); p.poly([(cx - 8, cy + 4), (cx + 8, cy + 4), (cx, cy + 18)], AMB)
    else:
        p.rect(ix0, iy0, ix1, iy1, (222, 232, 240), r=16)
        p.rect(cx - 80, iy0 + 18, cx + 80, iy1, STEEL, r=12); p.rect(cx - 80, iy0 + 18, cx + 80, iy0 + 50, STEEL_D, r=12)
        p.rect(cx - 56, iy0 + 70, cx + 56, iy0 + 112, (176, 184, 196), r=8); p.ell(cx - 30, iy0 + 91, 9, 9, GREEN)
        p.ell(cx + 160, cy, 40, 40, GREEN); p.line([(cx + 140, cy), (cx + 155, cy + 16), (cx + 182, cy - 16)], WHITE, 10)
    p.text(x0 + 24, y0 + 346, title_, 31, 800, INK)
    p.text(x0 + 28, y0 + 376, sub, 24, 600, MUTE)


def page(p, x0, y0, x1, y1):
    phone(p, x0, y0, x1, y1)
    return x0 + 34, y0 + 60, x1 - 34, y1 - 40


def nephew(p, x, base, sc=1.0, walk=0.0, pack=False, arm=None):
    if pack: p.rect(x - 100 * sc, base - 420 * sc, x - 30 * sc, base - 250 * sc, PACK, r=int(30 * sc))
    figure(p, x, base, sc, SKIN[0], NEPH, (40, 30, 26), (70, 74, 92), walk=walk, arm=arm)


def calendar(p, x, y, month, a=1.0):
    p.rect(x, y, x + 190, y + 220, WHITE, r=18, outline=(200, 196, 190), width=6)
    p.rect(x, y, x + 190, y + 62, (210, 70, 56), r=18)
    p.text(x + 95, y + 160, month, 62, 800, INK, anchor='ms')


def s0(p, t):
    big(p, [('Who posts when', False), ("your nephew's", False), ('back at school?', True)], y=300, size=88, step=108)
    p.rect(0, 1500, W, 1600, FLOOR)
    nephew(p, 300, 1500, 1.35, pack=True, arm=(470, 1100))
    phone(p, 430, 900, 640, 1270)
    p.rect(452, 970, 618, 1080, (250, 226, 196), r=10); p.rect(452, 1100, 590, 1122, LINE, r=8); p.rect(452, 1138, 560, 1160, LINE, r=8)
    p.rect(820, 820, 1010, 1500, (110, 80, 60), r=10); p.ell(845, 1180, 12, 12, AMB)


def s1(p, t):
    big(p, [('He left after', False), ('Thanksgiving.', True)], y=340)
    room(p)
    calendar(p, 500, 650, 'Nov')
    p.rect(800, 760, 1010, 1500, (255, 236, 190), r=10); p.rect(980, 760, 1040, 1500, (110, 80, 60), r=8)
    w = ease_in_out(prog(t, cs(1) - 0.02, 1.6))
    x = lerp(280, 900, w); step = math.sin(t * 9) * 0.5 if 0 < w < 1 else 0
    nephew(p, x, 1500, 1.25, walk=step, pack=True, arm=(x + 110, 1020 + math.sin(t * 8) * 26))


def s2(p, t):
    big(p, [('So did the page.', True)], y=340, size=92)
    x0, y0, x1, y1 = page(p, 250, 460, 830, 1560)
    post(p, x0, y0 + 20, x1, 'Happy Thanksgiving!', 'from all of us', 'thanks')
    for k in range(2):
        yy = y0 + 440 + k * 190
        p.rect(x0, yy, x1, yy + 160, (244, 242, 238), r=22)
        p.text((x0 + x1) / 2, yy + 92, 'nothing new' if k == 0 else '', 30, 700, (170, 164, 155), anchor='ms')


def s3(p, t):
    big(p, [("It's January.", False), ('Still says', False), ('Thanksgiving.', True)], y=270, size=80, step=96)
    room(p, (168, 190, 214), snow=t)
    calendar(p, 100, 1070, 'Jan')
    # owner looking at the page on the phone
    px0, py0 = 640, 660
    figure(p, 470, 1500, 1.3, SKIN[3], (60, 90, 120), (52, 36, 30), (70, 74, 92), arm=(640, 1110), hair_style='cap')
    x0, y0, x1, y1 = page(p, 590, 760, 1040, 1440)
    post(p, x0, y0 + 10, x1, 'Happy Thanksgiving!', 'from all of us', 'thanks', age='6 weeks ago')
    a = back_out(prog(t, cs(3) + 1.0, 0.45))
    if a > 0: p.text(520, 745, '?!', 100 * min(1.1, a), 800, RED, anchor='ms')


def s4(p, t):
    big(p, [('Give it an owner.', False), ('One job photo a week.', True)], y=320, size=66, step=88)
    x0, y0, x1, y1 = page(p, 470, 520, 1040, 1560)
    d = ease_in_out(prog(t, cs(4) + 1.75, 0.6))
    post(p, x0, y0 + 20 + 410 * d, x1, 'Happy Thanksgiving!', 'from all of us', 'thanks', age='6 weeks ago')
    if d > 0:
        post(p, x0, y0 + 20 - (1 - d) * 60, x1, 'Furnace swap, done.', 'Tidy and running.', 'job', age='Just now')
        p.rect(x0 - 6, y0 + 14 - (1 - d) * 60, x1 + 6, y0 + 416 - (1 - d) * 60, None, r=26, outline=AMB, width=10)
    p.rect(0, 1500, 470, 1600, FLOOR)
    figure(p, 210, 1500, 1.2, SKIN[1], (60, 120, 100), (40, 30, 26), (70, 74, 92), arm=(360, 1010), hair_style='long')
    phone(p, 318, 900, 428, 1090)
    snapa = t - (cs(4) + 1.45)
    if 0 <= snapa < 0.3: p.ell(373, 990, 90 * (1 - snapa), 90 * (1 - snapa), (255, 244, 200))
    tag = 'Page owner'
    a = ease_out(prog(t, cs(4) + 0.4, 0.35))
    if a > 0:
        w = p.tw(tag, 34, 800) + 44
        p.rect(210 - w / 2, 640 + (1 - a) * 30, 210 + w / 2, 700 + (1 - a) * 30, INK, r=30)
        p.text(210, 682 + (1 - a) * 30, tag, 34, 800, AMB, anchor='ms')
    b = ease_out(prog(t, cs(4) + 2.5, 0.4))
    if b > 0:
        p.rect(60, 500, 420, 590, mix(BG, AMB, b), r=26)
        p.text(240, 558, 'Every Tuesday', 36, 800, mix(BG, INK, b), anchor='ms')


def end(p, t):
    endcard(p, t, cs(5), 'Want more customers', 'finding you?', 'Book your 30 minute review', 'platsera.com/growth')


frame = make_frame(C, [s0, s1, s2, s3, s4], 'FOR HVAC OWNERS', end, xfade=0.18)
if __name__ == '__main__':
    cli(frame, TOTAL)
