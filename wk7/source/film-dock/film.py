"""wk7 LinkedIn story film: the order changed, the shipping spreadsheet did not (E1). Illustrated, 1080x1920. Made-up distributor."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from filmlib import *

C, TOTAL = load_timeline(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'timeline.json'))
def cs(i): return C[i]['start']
CASE = (204, 156, 96); CASE_D = (164, 118, 68); STEEL = (196, 202, 210); DOCK = (92, 96, 106)


def big(p, lines, y=330, size=80, step=98):
    for i, (s, hl) in enumerate(lines):
        marker_line(p, (W - p.tw(s, size, 800)) / 2, y + i * step, s, size, hl=hl)


def case(p, x, y, w=92, h=70):
    p.rect(x, y, x + w, y + h, CASE, r=8, outline=CASE_D, width=4)
    p.line([(x + w / 2, y + 2), (x + w / 2, y + h - 2)], CASE_D, 6)


def stack(p, n, x0, base, cols=5, ghost=0):
    for i in range(n + ghost):
        x = x0 + (i % cols) * 100; y = base - (i // cols + 1) * 78
        if i < n: case(p, x, y)
        else: p.rect(x, y, x + 92, y + 70, BG, r=8, outline=RED, width=5)


def clock_tag(p, hh, mm, x=150, y=530):
    clock(p, x, y, 62, hh, mm)


def panel(p, x0, y0, x1, y1, title_, qty, col, a=1.0, head=INK):
    p.rect(x0, y0, x1, y1, WHITE, r=26, outline=LINE, width=4)
    p.rect(x0, y0, x1, y0 + 84, head, r=26); p.rect(x0, y0 + 50, x1, y0 + 84, head)
    p.text((x0 + x1) / 2, y0 + 55, title_, 30, 800, WHITE, anchor='ms')
    p.text((x0 + x1) / 2, y0 + 150, 'Order 1042', 30, 700, MUTE, anchor='ms')
    p.text((x0 + x1) / 2, y0 + 300, str(qty), 150, 800, col, anchor='ms')
    p.text((x0 + x1) / 2, y0 + 360, 'cases', 34, 700, MUTE, anchor='ms')


def order_card(p, x, y, qty, col, changed=0.0):
    p.rect(x, y, x + 560, y + 430, WHITE, r=30, outline=LINE, width=4)
    p.text(x + 44, y + 74, 'Order 1042', 40, 800, INK)
    p.text(x + 44, y + 120, 'Made-up distributor', 26, 600, MUTE)
    p.line([(x + 44, y + 150), (x + 516, y + 150)], LINE, 4)
    p.text(x + 44, y + 320, str(qty), 160, 800, col)
    p.text(x + 270, y + 320, 'cases', 44, 700, MUTE)
    if changed > 0:
        w = 250 * min(1.1, changed)
        p.rect(x + 310, y + 24, x + 310 + w * 0.96, y + 90, AMB, r=33)
        if changed > 0.8: p.text(x + 310 + w * 0.48, y + 69, 'CHANGED', 33, 800, INK, anchor='ms')


def s0(p, t):
    big(p, [('Your order changed.', False), ('Did the dock hear?', True)], y=340)
    order_card(p, 260, 640, 60, INK, changed=1.0)
    p.rect(0, 1440, W, 1600, DOCK)
    stack(p, 8, 120, 1440, cols=4)
    p.rect(700, 1140, 960, 1440, (60, 64, 72), r=10); p.rect(716, 1158, 944, 1440, STEEL)
    p.text(830, 1310, '?', 150, 800, INK, anchor='ms')


def s1(p, t):
    big(p, [('2:00 PM', False), ('40 becomes 60.', True)], y=340)
    up = ease_in_out(prog(t, cs(1) + 1.6, 0.8))
    q = int(round(lerp(40, 60, up)))
    order_card(p, 260, 720, q, GREEN if up >= 1 else INK, changed=back_out(prog(t, cs(1) + 2.0, 0.45)))
    clock(p, W / 2, 1360, 130, 14, int(lerp(0, 4, prog(t, cs(1), 3.0))))


def s2(p, t):
    big(p, [('The ERP knows.', False), ("The spreadsheet doesn't.", True)], y=340, size=70, step=92)
    panel(p, 80, 660, 500, 1100, 'ERP', 60, GREEN)
    b = ease_out(prog(t, cs(2) + 1.3, 0.4))
    panel(p, 580, 660 + (1 - b) * 40, 1000, 1100 + (1 - b) * 40, 'Shipping spreadsheet', 40, mix(INK, RED, prog(t, cs(2) + 2.3, 0.4)), head=(40, 120, 72))
    y = 1230
    p.line([(290, 1100), (290, y), (480, y)], INK, 14); p.line([(790, 1100), (790, y), (600, y)], INK, 14)
    a = ease_out(prog(t, cs(2) + 2.3, 0.35))
    if a > 0:
        r = 46 * a
        p.line([(540 - r, y - r), (540 + r, y + r)], RED, 16); p.line([(540 - r, y + r), (540 + r, y - r)], RED, 16)
    p.text(W / 2, 1390, 'Nothing connects them', 40, 700, mix(BG, MUTE, a), anchor='ms')


def worker(p, x, base, sc=1.2, arm=None):
    figure(p, x, base, sc, SKIN[1], (232, 120, 40), (40, 30, 26), (60, 66, 80), arm=arm, hair_style='cap')


def s3(p, t):
    big(p, [('So the warehouse', False), ('picks 40.', True)], y=340)
    p.rect(0, 1440, W, 1600, DOCK)
    n = int(round(lerp(0, 40, ease_in_out(prog(t, cs(3) + 0.1, 1.5)))))
    stack(p, n, 420, 1440, cols=6)
    worker(p, 220, 1440, 1.25, arm=(340, 1010))
    p.rect(300, 920, 440, 1100, WHITE, r=12, outline=INK, width=5)
    p.text(370, 990, 'PICK', 30, 800, MUTE, anchor='ms'); p.text(370, 1064, '40', 60, 800, INK, anchor='ms')


def s4(p, t):
    big(p, [('The truck leaves', False), ('20 cases short.', True)], y=340)
    p.rect(0, 1440, W, 1600, DOCK)
    dx = ease_in_out(prog(t, cs(4) + 0.15, 1.7)) * 760
    x = 120 + dx
    p.rect(x, 900, x + 520, 1340, WHITE, r=18, outline=(200, 196, 190), width=5)
    p.text(x + 260, 1140, '40 cases', 60, 800, INK, anchor='ms')
    p.rect(x + 535, 1060, x + 700, 1340, (60, 90, 140), r=28); p.rect(x + 590, 1090, x + 682, 1190, (190, 214, 238), r=12)
    for wx in (x + 100, x + 220, x + 610): p.ell(wx, 1370, 56, 56, (46, 46, 50)); p.ell(wx, 1370, 20, 20, STEEL)
    g = ease_out(prog(t, cs(4) + 0.9, 0.5))
    if g > 0: stack(p, 0, 90, 1440, cols=5, ghost=int(round(20 * g)))
    if t > cs(4) + 1.4: p.text(340, 1060, '20 still on order', 44, 800, RED, anchor='ms')


def end(p, t):
    lg = logo(420, 'light'); p.paste(lg, (W - 420) / 2, 430)
    for i, ln in enumerate(['Which spreadsheet', 'sits between two', 'of your systems?']):
        p.text(W / 2, 720 + i * 92, ln, 72, 800, INK, anchor='ms')
    b = ease_out(prog(t, cs(5) + 2.75, 0.4))
    button, url = 'Book a free technology review', 'platsera.com'
    fs = 52
    while p.tw(button, fs, 800) + 110 > W - 160: fs -= 2
    bw, bh = p.tw(button, fs, 800) + 110, 128; x0 = (W - bw) / 2; y0 = 1070
    p.rect(x0, y0, x0 + bw, y0 + bh, mix(BG, AMB, b), r=64)
    p.text(W / 2, y0 + 82, button, fs, 800, mix(BG, INK, b), anchor='ms')
    p.text(W / 2, y0 + bh + 100, url, 46, 700, mix(BG, INK, b), anchor='ms')


frame = make_frame(C, [s0, s1, s2, s3, s4], 'FOR OPERATIONS LEADERS', end, xfade=0.18)
if __name__ == '__main__':
    cli(frame, TOTAL)
