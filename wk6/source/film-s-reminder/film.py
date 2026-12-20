"""wk6 HVAC story film: past customers remember you (P1, seasonal reminder). Illustrated, 1080x1920."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from filmlib import *

C, TOTAL = load_timeline('timeline.json')
def cs(i): return C[i]['start']

WOOD = (150, 98, 62); WOOD_D = (120, 76, 46); CONC = (214, 212, 208); STEEL = (196, 202, 210); STEEL_D = (150, 158, 170)


def time_label(p, s, sub=None):
    p.text(W / 2, 300, s, 84, 800, INK, anchor='ms')
    if sub: p.text(W / 2, 358, sub, 34, 700, MUTE, anchor='ms')


def furnace_room(p, t, filter_state='old', show_door=True):
    p.rect(0, 640, W, 1600, (236, 232, 226))
    p.rect(0, 1500, W, 1600, CONC)
    # furnace cabinet
    p.rect(300, 780, 780, 1500, STEEL, r=18)
    p.rect(300, 780, 780, 830, STEEL_D, r=18)
    p.rect(350, 880, 730, 1000, (176, 184, 196), r=10)           # control panel
    p.ell(400, 940, 14, 14, GREEN); p.ell(445, 940, 14, 14, (220, 220, 220))
    # filter slot with the filter pulled slightly out
    fx = 420 + (60 if filter_state == 'old' else 0)
    p.rect(330, 1180, 750, 1250, (60, 64, 72), r=6)
    col = (176, 170, 160) if filter_state == 'old' else (246, 246, 240)
    p.rect(fx, 1190, fx + 300, 1240, col, r=4)
    for k in range(8): p.line([(fx + 20 + k * 36, 1196), (fx + 20 + k * 36, 1234)], mix(col, (120, 116, 108), 0.5), 3)
    # pipe and vent
    p.rect(470, 700, 520, 780, (170, 174, 182)); p.rect(430, 676, 560, 706, (150, 154, 162), r=6)


def s0(p, t):
    marker_line(p, 90, 330, 'Do your past', 92, hl=False)
    marker_line(p, 90, 440, 'customers', 92)
    marker_line(p, 90, 550, 'remember you?', 92, hl=False)
    furnace_room(p, t, 'old')


def s1(p, t):
    time_label(p, "New Year's week", 'Wheaton (illustrative)')
    x0, y0, x1, y1 = 230, 420, 850, 1520
    phone(p, x0, y0, x1, y1)
    sx0, sy0 = x0 + 22, y0 + 28
    a = ease_out(prog(t, cs(1) + 0.5, 0.5))
    off = (1 - a) * 80
    # post card sliding in
    p.rect(sx0 + 4, sy0 + 20 + off, x1 - 26, sy0 + 100 + off, WHITE)
    p.ell(sx0 + 46, sy0 + 62 + off, 24, 24, AMB)
    p.text(sx0 + 86, sy0 + 58 + off, 'Sample Heating and Air', 28, 800, INK)
    p.text(sx0 + 86, sy0 + 88 + off, 'Illustrative', 20, 600, MUTE)
    ix0, iy0, ix1, iy1 = sx0 + 12, sy0 + 120 + off, x1 - 34, sy0 + 620 + off
    p.rect(ix0, iy0, ix1, iy1, (236, 228, 214), r=18)
    # big filter graphic
    fx, fy = (ix0 + ix1) / 2, (iy0 + iy1) / 2
    p.rect(fx - 190, fy - 120, fx + 190, fy + 120, (250, 250, 246), r=10, outline=(120, 116, 108), width=8)
    for k in range(9): p.line([(fx - 160 + k * 40, fy - 104), (fx - 160 + k * 40, fy + 104)], (176, 184, 196), 6)
    p.text(sx0 + 22, sy0 + 700 + off, 'Filter reminder', 40, 800, INK)
    p.text(sx0 + 22, sy0 + 752 + off, 'Check yours this week.', 32, 600, MUTE)
    heart(p, sx0 + 48, sy0 + 840 + off, 18, mix((190, 190, 190), RED, ease_out(prog(t, cs(1) + 1.9, 0.4))))


def hallway(p, t, bubble=0.0):
    p.rect(0, 640, W, 1600, (244, 238, 228))
    p.rect(0, 1500, W, 1600, FLOOR)
    # open closet door showing furnace
    p.rect(640, 760, 980, 1500, (60, 64, 72), r=10)
    p.rect(668, 800, 952, 1500, STEEL, r=8)
    p.rect(690, 1250, 930, 1290, (60, 64, 72), r=4); p.rect(730, 1256, 930, 1284, (176, 170, 160), r=3)
    p.rect(120, 760, 260, 1000, WHITE, r=14, outline=(200, 196, 190), width=6)  # wall calendar
    p.rect(120, 760, 260, 810, (210, 70, 56), r=14)
    p.text(190, 912, 'Jan', 40, 800, INK, anchor='ms')


def s2(p, t):
    p.rect(0, 0, W, H, BG)
    time_label(p, 'Home, same day')
    hallway(p, t)
    figure(p, 400, 1500, 1.2, SKIN[3], (88, 130, 168), (52, 36, 30), (70, 74, 92), hair_style='long', arm=(520, 1010))
    px0, py0 = 480, 880
    phone(p, px0, py0, px0 + 150, py0 + 250)
    p.rect(px0 + 14, py0 + 30, px0 + 136, py0 + 120, (236, 228, 214), r=8)
    p.rect(px0 + 30, py0 + 52, px0 + 120, py0 + 100, (250, 250, 246), r=4)
    a = ease_out(prog(t, cs(2) + 0.6, 0.4))
    if a > 0:
        p.ell(330, 760, 20 * a, 14 * a, WHITE); p.ell(300, 710, 30 * a, 22 * a, WHITE)
        p.rect(90, 470 + (1 - a) * 40, 520, 650 + (1 - a) * 40, mix(BG, WHITE, a), r=60, outline=mix(BG, LINE, a), width=3)
        p.text(305, 590 + (1 - a) * 40, 'Filter?', 80, 800, mix(BG, INK, a), anchor='ms')


def s3(p, t):
    time_label(p, 'She messages the shop')
    x0, y0, x1, y1 = 230, 420, 850, 1520
    phone(p, x0, y0, x1, y1)
    sx0, sy0 = x0 + 22, y0 + 28
    p.rect(sx0, sy0, x1 - 22, sy0 + 90, WHITE)
    p.ell(sx0 + 46, sy0 + 46, 24, 24, AMB); p.text(sx0 + 86, sy0 + 58, 'Sample Heating and Air', 28, 800, INK)
    m = ease_out(prog(t, cs(3) + 0.35, 0.4))
    bw = 470
    p.rect(x1 - 40 - bw, sy0 + 200 + (1 - m) * 40, x1 - 40, sy0 + 420 + (1 - m) * 40, mix(WHITE, AMB, m), r=36)
    if m > 0.3:
        ln = wrap('Can you do a tune-up this month?', font(34 * S, 700), (bw - 60) * S)
        for i, s_ in enumerate(ln): p.text(x1 - 40 - bw + 30, sy0 + 270 + i * 46, s_, 34, 700, INK)
    d = ease_out(prog(t, cs(3) + 1.3, 0.3))
    if d > 0:
        p.rect(sx0 + 18, sy0 + 520, sx0 + 190, sy0 + 590, (232, 230, 226), r=34)
        for k in range(3):
            bump = 6 * math.sin(t * 7 + k * 1.2)
            p.ell(sx0 + 62 + k * 40, sy0 + 556 - bump, 9, 9, MUTE)


def s4(p, t):
    p.rect(0, 0, W, H, BG)
    marker_line(p, 90, 360, 'Nobody chased her.', 78, hl=False)
    marker_line(p, 90, 470, 'The shop stayed', 78)
    marker_line(p, 90, 580, 'in view.', 78)
    # driveway scene: house and van
    p.rect(0, 760, W, 1500, (214, 232, 244))
    p.rect(0, 1380, W, 1600, (176, 176, 176))
    p.rect(90, 880, 520, 1380, (232, 214, 190)); p.poly([(60, 880), (305, 720), (550, 880)], (150, 78, 70))
    p.rect(250, 1120, 360, 1380, WOOD_D); p.rect(150, 960, 230, 1060, (190, 214, 238)); p.rect(400, 960, 480, 1060, (190, 214, 238))
    vx = lerp(1250, 560, ease_out(prog(t, cs(4) + 0.2, 1.2)))
    p.rect(vx, 1160, vx + 440, 1380, WHITE, r=22, outline=(200, 196, 190), width=4)
    p.rect(vx + 300, 1190, vx + 430, 1290, (190, 214, 238), r=10)
    p.rect(vx, 1160, vx + 290, 1230, AMB, r=18)
    p.text(vx + 145, 1210, 'SAMPLE HEATING', 26, 800, INK, anchor='ms')
    p.ell(vx + 90, 1384, 40, 40, (50, 50, 54)); p.ell(vx + 340, 1384, 40, 40, (50, 50, 54))


def end(p, t):
    endcard(p, t, cs(5), 'Want more customers', 'finding you?', 'Book your 30 minute review', 'platsera.com/growth')


frame = make_frame(C, [s0, s1, s2, s3, s4], 'FOR HVAC AND TRADES OWNERS', end)
if __name__ == '__main__':
    cli(frame, TOTAL)
