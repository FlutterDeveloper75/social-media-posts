"""wk7 restaurant story film: one dish, a week of posts (P1). Illustrated, 1080x1920. Made-up kitchen."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from filmlib import *

C, TOTAL = load_timeline(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'timeline.json'))
def cs(i): return C[i]['start']
MON, TUE, WED, THU, FRI = 3.29, 4.88, 6.35, 7.95, 10.26
WEEK = 11.8
WOOD = (150, 98, 62); WOOD_D = (120, 76, 46); CHILI = (190, 38, 24); BROTH = (196, 70, 38); STEEL = (186, 192, 200); STEEL_D = (128, 136, 148)
DAYS = ['MON', 'TUE', 'WED', 'THU', 'FRI']; FILL_AT = [MON + 0.45, TUE + 0.45, WED + 0.35, THU + 0.7, FRI + 0.55]
SLOT_W, SLOT_GAP, SLOT_Y = 164, 20, 196
def slot_x(i): return (W - (5 * SLOT_W + 4 * SLOT_GAP)) / 2 + i * (SLOT_W + SLOT_GAP)


def icon(p, i, cx, cy, s):
    if i == 0:                                   # chilies
        for dx, a in ((-26, -0.3), (0, 0.1), (26, 0.45)):
            chili(p, cx + dx * s, cy, 0.55 * s, a)
    elif i == 1:                                 # cook
        p.ell(cx, cy + 8 * s, 24 * s, 26 * s, SKIN[1]); p.rect(cx - 30 * s, cy - 36 * s, cx + 30 * s, cy - 10 * s, (245, 245, 240), r=int(10 * s))
        p.rect(cx - 34 * s, cy + 34 * s, cx + 34 * s, cy + 56 * s, (245, 245, 240), r=int(10 * s))
    elif i == 2:                                 # bowl
        bowl(p, cx, cy - 6 * s, 0.55 * s, 0, steam=False, fill=BROTH)
    elif i == 3:                                 # regular
        p.ell(cx, cy - 12 * s, 24 * s, 26 * s, SKIN[0]); p.ell(cx, cy - 28 * s, 26 * s, 16 * s, (200, 198, 196))
        p.rect(cx - 36 * s, cy + 18 * s, cx + 36 * s, cy + 56 * s, (82, 110, 90), r=int(18 * s))
    else:                                        # come tonight
        p.text(cx, cy + 4 * s, 'TONIGHT', 24 * s, 800, INK, anchor='ms')
        bowl(p, cx, cy + 18 * s, 0.34 * s, 0, steam=False, fill=BROTH)


def chili(p, cx, cy, s, a=0.0):
    ca, sa = math.cos(a), math.sin(a)
    def rot(x, y): return (cx + (x * ca - y * sa) * s, cy + (x * sa + y * ca) * s)
    left, right = [], []
    for k in range(13):
        u = k / 12
        y = 90 * (u - 0.5); x = 16 * u * u * 2.0 - 8
        w = 17 * (1 - u ** 1.7) * min(1.0, 0.55 + u * 3) + 1.2
        left.append(rot(x - w, y)); right.append(rot(x + w, y))
    p.poly(left + right[::-1], CHILI)
    p.line([rot(-8, -45), rot(-12, -52), rot(-4, -66)], (70, 120, 60), max(2.0, 8 * s))


def strip(p, t, filled_to=None):
    for i, day in enumerate(DAYS):
        x = slot_x(i)
        p.rect(x, SLOT_Y, x + SLOT_W, SLOT_Y + 190, WHITE, r=20, outline=LINE, width=4)
        p.text(x + SLOT_W / 2, SLOT_Y + 36, day, 24, 800, MUTE, anchor='ms')
        a = prog(t, FILL_AT[i], 0.45)
        if a <= 0:
            p.text(x + SLOT_W / 2, SLOT_Y + 130, '?', 56, 800, (205, 199, 190), anchor='ms')
        else:
            sc = back_out(a); cy = lerp(SLOT_Y + 520, SLOT_Y + 112, ease_out(a)); cx = lerp(W / 2, x + SLOT_W / 2, ease_out(a))
            if a < 1: p.rect(cx - 70, cy - 66, cx + 70, cy + 70, WHITE, r=16, outline=AMB, width=6)
            icon(p, i, cx, cy, max(0.35, min(1.1, sc)))
            if a >= 1: p.rect(x, SLOT_Y + 178, x + SLOT_W, SLOT_Y + 190, AMB, r=6)


def kitchen(p, top=640):
    p.rect(0, top, W, 1600, (243, 234, 222))
    for k in range(9):                                        # wall tiles
        p.line([(0, top + k * 90), (W, top + k * 90)], (233, 222, 208), 3)
        for j in range(9): p.line([(j * 135 + (k % 2) * 67, top + k * 90), (j * 135 + (k % 2) * 67, top + (k + 1) * 90)], (233, 222, 208), 3)
    p.rect(0, 1360, W, 1400, WOOD); p.rect(0, 1400, W, 1600, WOOD_D)


def title(p, a_, b_=None, y=530, size=76):
    p.text(W / 2, y, a_, size, 800, INK, anchor='ms')
    if b_: p.text(W / 2, y + 62, b_, 34, 700, MUTE, anchor='ms')


def snap(p, t, at, x0, y0, x1, y1):
    a = 1 - prog(t, at, 0.28)
    if t >= at and a > 0:
        p.rect(x0, y0, x1, y0 + 14, AMB); p.rect(x0, y0, x0 + 14, y0 + 120, AMB); p.rect(x1 - 14, y0, x1, y0 + 120, AMB); p.rect(x1 - 120, y0, x1, y0 + 14, AMB)
        p.rect(x0, y1 - 14, x0 + 120, y1, AMB); p.rect(x0, y1 - 120, x0 + 14, y1, AMB); p.rect(x1 - 120, y1 - 14, x1, y1, AMB); p.rect(x1 - 14, y1 - 120, x1, y1, AMB)


def s0(p, t):
    strip(p, t)
    s1_, s2_ = 'Nothing to post', 'this week?'
    size = 104
    x1 = (W - p.tw(s1_, size, 800)) / 2; x2 = (W - p.tw(s2_, size, 800)) / 2
    marker_line(p, x1, 560, s1_, size, hl=False); marker_line(p, x2, 680, s2_, size)
    p.rect(0, 1360, W, 1600, (243, 234, 222)); p.rect(0, 1470, W, 1600, WOOD_D); p.rect(0, 1460, W, 1490, WOOD)
    figure(p, 330, 1470, 1.3, SKIN[1], (245, 245, 240), (40, 30, 26), (70, 74, 92), hair_style='cap', arm=(520, 1100))
    phone(p, 480, 880, 780, 1400)
    for k in range(3):
        p.rect(520, 950 + k * 140, 740, 1070 + k * 140, (240, 236, 230), r=14, outline=LINE, width=4)
    p.text(850, 1060, '?', 120, 800, AMB, anchor='ms')


def s1(p, t):
    strip(p, t); title(p, 'One dish.', 'A made-up kitchen in Pilsen')
    kitchen(p, 660)
    g = back_out(prog(t, cs(1) - 0.02, 0.55))
    bowl(p, W / 2, 1150, 2.7 * (0.75 + 0.25 * g), t, fill=BROTH)
    for dx, dy in ((-90, 4), (20, -6), (100, 8), (-20, 10)):
        p.ell(W / 2 + dx, 1150 + dy, 15, 10, (245, 222, 160))
    p.text(W / 2, 1480, 'Pozole', 54, 800, WHITE, anchor='ms')


def s2(p, t):
    strip(p, t)
    if t < TUE - 0.05:
        title(p, 'Monday', 'The chilies')
        kitchen(p, 660)
        p.rect(190, 1080, 890, 1340, (206, 164, 112), r=30)
        for k, (x, y, a) in enumerate(((330, 1200, -0.9), (470, 1180, 0.3), (600, 1220, 1.2), (740, 1190, -0.4), (530, 1270, 1.6))):
            d = ease_out(prog(t, MON - 0.1 + k * 0.08, 0.3))
            chili(p, x, y - (1 - d) * 260, 1.7, a)
        snap(p, t, MON + 0.4, 170, 1000, 910, 1420)
    elif t < WED - 0.05:
        title(p, 'Tuesday', 'The cook')
        kitchen(p, 660)
        stir = math.sin((t - TUE) * 7) * 60
        figure(p, 360, 1470, 1.35, SKIN[1], (245, 245, 240), (40, 30, 26), (70, 74, 92), hair_style='cap', arm=(650 + stir, 1050))
        p.line([(650 + stir, 1050), (690 + stir * 0.6, 1180)], WOOD, 22)
        p.rect(540, 1150, 900, 1360, STEEL, r=28); p.rect(520, 1140, 920, 1180, STEEL_D, r=16)
        for k in range(3):
            ph = t * 2.4 + k * 2
            p.line([(620 + k * 100 + math.sin(ph + j) * 12, 1110 - j * 34) for j in range(5)], (255, 255, 255), 9)
        snap(p, t, TUE + 0.4, 170, 690, 960, 1420)
    else:
        title(p, 'Wednesday', 'The bowl')
        kitchen(p, 660)
        bowl(p, W / 2, 1150, 3.0, t, fill=BROTH)
        for dx, dy in ((-100, 4), (20, -6), (110, 8), (-20, 12)): p.ell(W / 2 + dx, 1150 + dy, 17, 11, (245, 222, 160))
        for dx in (-60, 70): p.ell(W / 2 + dx, 1146, 16, 9, (90, 150, 70))
        snap(p, t, WED + 0.3, 150, 960, 930, 1440)


def s3(p, t):
    strip(p, t); title(p, 'Thursday', 'The regular who orders it')
    p.rect(0, 660, W, 1600, (238, 228, 214))
    p.rect(150, 760, 420, 1000, (190, 214, 238), r=14, outline=WHITE, width=14); p.line([(285, 760), (285, 1000)], WHITE, 10)
    bob = math.sin((t - THU) * 3) * 6
    seated(p, 560, 1340 + bob, 1.5, SKIN[0], (82, 110, 90), (200, 198, 196), hair_style='gray', arm=(690, 1250))
    p.d.arc([(560 - 34) * S, (1340 + bob - 260 * 1.5 - 62 * 1.5) * S, (560 + 34) * S, (1340 + bob - 260 * 1.5 - 62 * 1.5 + 40) * S], 20, 160, fill=INK, width=6 * S)
    for dx in (-18, 18): p.ell(560 + dx, 1340 + bob - 260 * 1.5 - 70 * 1.5, 6, 6, INK)
    p.rect(230, 1330, 950, 1380, WOOD, r=16); p.rect(290, 1380, 320, 1600, WOOD_D); p.rect(860, 1380, 890, 1600, WOOD_D)
    bowl(p, 760, 1240, 1.2, t, fill=BROTH)
    h = ease_out(prog(t, THU + 0.6, 0.4))
    if h > 0: heart(p, 820, 920 - 60 * h, 40 * h, RED)


def s4(p, t):
    strip(p, t)
    if t < WEEK - 0.05:
        title(p, 'Friday', 'The invite')
        p.rect(0, 660, W, 1600, (238, 228, 214))
        x0, y0, x1, y1 = 280, 700, 800, 1540
        phone(p, x0, y0, x1, y1)
        p.ell(x0 + 80, y0 + 100, 28, 28, AMB); p.text(x0 + 124, y0 + 112, 'Sample Kitchen', 32, 800, INK)
        p.rect(x0 + 44, y0 + 160, x1 - 44, y0 + 560, (243, 234, 222), r=20)
        bowl(p, W / 2, y0 + 330, 1.9, t, fill=BROTH)
        p.text(x0 + 52, y0 + 640, 'Pozole today.', 46, 800, INK)
        p.text(x0 + 52, y0 + 700, 'Come by after five.', 34, 700, MUTE)
        a = back_out(prog(t, FRI + 0.8, 0.4))
        if a > 0:
            p.rect(W / 2 - 150 * a, y0 + 772 - 40 * a, W / 2 + 150 * a, y0 + 772 + 40 * a, AMB, r=40)
            if a > 0.8: p.text(W / 2, y0 + 786, 'Posted', 40, 800, INK, anchor='ms')
    else:
        g = ease_out(prog(t, WEEK, 0.4))
        p.rect(slot_x(0) - 18, SLOT_Y - 18, slot_x(4) + SLOT_W + 18, SLOT_Y + 208, None, r=30, outline=mix(BG, AMB, g), width=8)
        x1_ = (W - p.tw('One dish.', 108, 800)) / 2; x2_ = (W - p.tw('A whole week.', 108, 800)) / 2
        marker_line(p, x1_, 580, 'One dish.', 108, hl=False); marker_line(p, x2_, 710, 'A whole week.', 108)
        kitchen(p, 780)
        bob = math.sin((t - WEEK) * 5) * 4
        figure(p, 270, 1500 + bob, 1.3, SKIN[1], (245, 245, 240), (40, 30, 26), (70, 74, 92), hair_style='cap', arm=(440, 1180 + bob))
        sc = back_out(prog(t, WEEK + 0.15, 0.5))
        bowl(p, 700, 1180, 2.2 * (0.7 + 0.3 * sc), t, fill=BROTH)


def end(p, t):
    endcard(p, t, cs(5), 'Want more customers', 'finding you?', 'Book your 30 minute review', 'platsera.com/growth')


frame = make_frame(C, [s0, s1, s2, s3, s4], 'FOR RESTAURANT OWNERS', end, xfade=0.18)
if __name__ == '__main__':
    cli(frame, TOTAL)
