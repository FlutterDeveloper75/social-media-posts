"""wk5 restaurant story film: post the special before lunch (P1). Illustrated, 1080x1920."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from filmlib import *

C, TOTAL = load_timeline('timeline.json')
def cs(i): return C[i]['start']

BRICK = (196, 120, 90); WOOD = (150, 98, 62); WOOD_D = (120, 76, 46)


def time_label(p, s, sub=None):
    p.text(W / 2, 300, s, 92, 800, INK, anchor='ms')
    if sub: p.text(W / 2, 360, sub, 34, 700, MUTE, anchor='ms')


def deli_interior(p, t, hh=10, mm=30, with_cook=True, bowl_out=0.0, top=760):
    p.rect(0, top, W, 1560, WALL)
    p.rect(0, 1490, W, 1560, FLOOR)
    # menu board
    p.rect(110, 790, 520, 970, (44, 48, 52), r=14)
    p.text(315, 860, "TODAY'S SOUP", 38, 800, (245, 243, 240), anchor='ms')
    p.line([(160, 885), (470, 885)], (200, 198, 194), 4)
    p.text(315, 938, 'Tomato basil', 40, 700, AMB, anchor='ms')
    clock(p, 600, 900, 72, hh, mm)
    if with_cook:
        figure(p, 400, 1470, 0.8, SKIN[1], (240, 240, 236), (50, 40, 36), (210, 190, 120), hair_style='cap')
    # counter
    p.rect(60, 1250, W - 60, 1500, WOOD, r=20)
    p.rect(60, 1250, W - 60, 1290, WOOD_D, r=20)
    # pot
    p.rect(640, 1130, 900, 1252, (170, 174, 182), r=24); p.rect(626, 1120, 914, 1146, (140, 144, 152), r=12)
    p.rect(680, 1170, 860, 1190, (140, 144, 152), r=8)
    for k, dx in enumerate((700, 770, 840)):
        ph = t * 2.2 + k * 1.4
        p.line([(dx + math.sin(ph + j * 0.9) * 9, 1100 - j * 24) for j in range(5)], (222, 218, 212), 8)
    if bowl_out > 0:
        bx = lerp(520, 470, ease_out(bowl_out)); bowl(p, bx, 1215, 0.8, t, steam=True)


def s0(p, t):
    marker_line(p, 90, 330, 'Post the special', 92, hl=False)
    marker_line(p, 90, 440, 'before lunch.', 92)
    marker_line(p, 90, 550, 'Not after.', 92, hl=False)
    deli_interior(p, t, 10, 30)


def s1(p, t):
    time_label(p, '10:30 AM', 'A deli in Evanston (illustrative)')
    x0, y0, x1, y1 = 250, 430, 830, 1500
    phone(p, x0, y0, x1, y1)
    sx0, sy0, sx1, sy1 = x0 + 22, y0 + 28, x1 - 22, y1 - 28
    p.rect(sx0, sy0, sx1, sy0 + 90, WHITE)
    p.ell(sx0 + 52, sy0 + 46, 26, 26, AMB); p.text(sx0 + 96, sy0 + 58, 'The Deli', 34, 800, INK)
    posted = ease_out(prog(t, cs(1) + 0.9, 0.35))
    p.rect(sx0 + 14, sy0 + 100, sx1 - 14, sy0 + 640, (255, 232, 196), r=22)
    bowl(p, (sx0 + sx1) / 2, sy0 + 340, 1.7, t)
    p.text(sx0 + 22, sy0 + 700, "Today's soup: tomato basil", 34, 800, INK)
    p.text(sx0 + 22, sy0 + 748, 'Ready now. Come on in.', 30, 600, MUTE)
    # post button turns into posted badge
    bw = 220; bx0 = (sx0 + sx1) / 2 - bw / 2; by0 = sy0 + 820
    col = mix(AMB, GREEN, posted)
    p.rect(bx0, by0, bx0 + bw, by0 + 82, col, r=41)
    p.text((sx0 + sx1) / 2, by0 + 54, 'Post' if posted < 0.5 else 'Posted', 36, 800, INK if posted < 0.5 else WHITE, anchor='ms')
    if posted > 0.5:
        p.text((sx0 + sx1) / 2, by0 + 140, 'Just now', 30, 700, GREEN, anchor='ms')
    # tap ring
    tap = cs(1) + 0.75
    if tap <= t < tap + 0.5:
        q = prog(t, tap, 0.5); r = 30 + 90 * q
        p.d.ellipse([((sx0 + sx1) / 2 - r) * S, (by0 + 41 - r) * S, ((sx0 + sx1) / 2 + r) * S, (by0 + 41 + r) * S], outline=INK, width=int((8 * (1 - q) + 1) * S))


def office(p, t, phone_card=True):
    p.rect(0, 700, W, 1600, (226, 232, 238))
    p.rect(0, 1500, W, 1600, (200, 196, 190))
    # window
    p.rect(680, 780, 1000, 1100, (190, 214, 238), r=12); p.rect(680, 935, 1000, 945, (226, 232, 238)); p.rect(835, 780, 845, 1100, (226, 232, 238))
    clock(p, 230, 900, 70, 11, 45)
    # desk
    p.rect(60, 1330, W - 60, 1372, (150, 98, 62), r=10)
    p.rect(120, 1372, 200, 1560, (120, 76, 46)); p.rect(W - 200, 1372, W - 120, 1560, (120, 76, 46))
    # laptop (closed edge, back facing us)
    p.rect(680, 1240, 960, 1330, (60, 64, 72), r=10); p.rect(780, 1262, 860, 1304, (220, 224, 230), r=6)
    seated(p, 430, 1330, 1.15, SKIN[2], (110, 160, 120), hair_style='long', arm=(640, 1050))
    # phone in raised hand, screen toward viewer
    px0, py0 = 600, 880
    phone(p, px0, py0, px0 + 170, py0 + 290)
    p.rect(px0 + 14, py0 + 30, px0 + 156, py0 + 120, (255, 232, 196), r=8)
    bowl(p, px0 + 85, py0 + 85, 0.4, t, steam=False)
    p.text(px0 + 20, py0 + 150, 'The Deli', 18, 800, INK)
    p.text(px0 + 20, py0 + 182, "Today's soup", 16, 700, MUTE)
    heart(p, px0 + 130, py0 + 250, 10, RED)
    # thought bubble
    a = ease_out(prog(t, cs(2) + 0.2, 0.4))
    if a > 0:
        p.ell(330, 750, 20 * a, 14 * a, WHITE); p.ell(300, 700, 30 * a, 22 * a, WHITE)
        p.rect(130, 480 + (1 - a) * 40, 520, 640 + (1 - a) * 40, mix(BG, WHITE, a), r=60)
        p.text(325, 585 + (1 - a) * 40, 'Lunch?', 74, 800, mix(BG, INK, a), anchor='ms')


def s2(p, t):
    p.rect(0, 0, W, H, BG)
    time_label(p, '11:45 AM')
    office(p, t)


def s3(p, t):
    time_label(p, '11:55 AM')
    p.rect(0, 420, W, 1000, (190, 214, 238))
    p.rect(0, 1000, W, 1560, (150, 150, 152))                       # street
    p.rect(0, 1380, W, 1420, (240, 240, 236))                      # sidewalk line
    p.rect(300, 520, 1020, 1380, BRICK)                             # deli building
    p.rect(300, 520, 1020, 600, (92, 70, 66))
    p.rect(420, 620, 900, 700, WHITE, r=14); p.text(660, 680, 'DELI', 54, 800, INK, anchor='ms')
    p.poly([(300, 760), (1020, 760), (990, 840), (330, 840)], (222, 70, 56))   # awning
    for k in range(7): p.rect(300 + k * 103, 760, 300 + k * 103 + 51, 840, (250, 246, 240))
    p.rect(700, 860, 920, 1380, (236, 244, 252), r=8); p.rect(712, 872, 908, 1368, (200, 220, 240), r=6)    # door glass
    p.rect(760, 1000, 840, 1040, (40, 170, 90), r=10); p.text(800, 1030, 'OPEN', 28, 800, WHITE, anchor='ms')
    p.rect(340, 880, 640, 1180, (236, 244, 252), r=8); p.rect(340, 1020, 640, 1030, (150, 164, 182))
    q = ease_in_out(prog(t, cs(3) + 0.35, 1.7))
    x = lerp(-60, 640, q)
    figure(p, x, 1500, 1.15, SKIN[2], (200, 60, 70), (60, 44, 36), (70, 74, 92), walk=math.sin(t * 7), hair_style='long')


def s4(p, t):
    time_label(p, '12:00 PM')
    deli_interior(p, t, 12, 0, with_cook=True, bowl_out=prog(t, cs(4) + 0.3, 0.6), top=440)
    q = ease_out(prog(t, cs(4) + 0.1, 0.5))
    figure(p, lerp(1200, 780, q), 1500, 1.1, SKIN[2], (200, 60, 70), (60, 44, 36), (70, 74, 92), hair_style='long')


def end(p, t):
    endcard(p, t, cs(5), 'Want more customers', 'finding you?', 'Book your 30 minute review', 'platsera.com/growth')


frame = make_frame(C, [s0, s1, s2, s3, s4], 'FOR RESTAURANT OWNERS', end)
if __name__ == '__main__':
    cli(frame, TOTAL)
