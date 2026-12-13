"""wk5 LinkedIn promo film (E1): the invoice does not match the order. Illustrated, 1080x1920."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from filmlib import *

C, TOTAL = load_timeline('timeline.json', captions=[
    "Why doesn't your invoice match the order?",
    "Typed into the ERP. Typed again into billing.",
    "One digit slips. The customer pays less.",
    "Finding it takes an afternoon.",
    "We connect your systems. The number's typed once.",
    "Want to see where your handoffs break? Book a free technology review.",
])
def cs(i): return C[i]['start']

WOOD = (150, 98, 62)
PAPER = (255, 255, 255)


def screen(p, x0, y0, x1, y1, title, accent=AMB):
    p.rect(x0, y0, x1, y1, INK, r=22)
    p.rect(x0 + 10, y0 + 10, x1 - 10, y1 - 10, (248, 250, 252), r=14)
    p.rect(x0 + 10, y0 + 10, x1 - 10, y0 + 70, accent, r=14)
    p.rect(x0 + 10, y0 + 50, x1 - 10, y0 + 70, accent)
    p.text(x0 + 30, y0 + 54, title, 30, 800, INK)
    p.rect((x0 + x1) / 2 - 18, y1, (x0 + x1) / 2 + 18, y1 + 36, (70, 74, 82))
    p.rect((x0 + x1) / 2 - 70, y1 + 36, (x0 + x1) / 2 + 70, y1 + 52, (70, 74, 82), r=8)


def doc(p, x0, y0, w, h, title, qty, bad=False, tilt=0):
    p.rect(x0, y0, x0 + w, y0 + h, PAPER, r=14, outline=(206, 200, 192), width=3)
    p.rect(x0, y0, x0 + w, y0 + 70, (236, 230, 220), r=14)
    p.rect(x0, y0 + 40, x0 + w, y0 + 70, (236, 230, 220))
    p.text(x0 + 26, y0 + 48, title, 32, 800, INK)
    for k in range(3):
        p.rect(x0 + 26, y0 + 100 + k * 36, x0 + w - 26 - (k * 40), y0 + 112 + k * 36, (222, 218, 210), r=6)
    p.text(x0 + 26, y0 + h - 40, 'Qty', 30, 700, MUTE)
    p.text(x0 + w - 26, y0 + h - 34, qty, 64, 800, REDT if bad else INK, anchor='rs')


def person(p, cx, base, sc, shirt, skin_i=0, hair='short'):
    seated(p, cx, base, sc, SKIN[skin_i], shirt, hair_style=hair)


def desk(p, y=1420):
    p.rect(60, y, W - 60, y + 40, WOOD, r=10)


def s0(p, t):
    marker_line(p, 90, 330, "Why doesn't", 88, hl=False)
    marker_line(p, 90, 440, 'your invoice', 88, hl=False)
    marker_line(p, 90, 550, 'match the order?', 88)
    q = ease_out(prog(t, 0.2, 0.5))
    y = 720 + (1 - q) * 40
    doc(p, 90, y, 400, 520, 'ORDER', '120')
    doc(p, 590, y, 400, 520, 'INVOICE', '102', bad=True)
    p.text(540, y + 300, '≠', 120, 800, REDT, anchor='ms')


def s1(p, t):
    p.text(W / 2, 270, 'Illustrative example. The details are invented.', 28, 700, MUTE, anchor='ms')
    screen(p, 70, 420, 470, 760, 'ERP')
    screen(p, 610, 420, 1010, 760, 'BILLING')
    # typed number 1 (ERP), then again in billing
    a = prog(t, cs(1) + 0.3, 0.9); b = prog(t, cs(1) + 2.0, 0.9)
    def typed(x, y, a):
        n = int(round(a * 3)); p.text(x, y, '120'[:n] + ('|' if 0 < a < 1 else ''), 90, 800, INK, anchor='ms')
    p.text(270, 590, 'Qty', 28, 700, MUTE, anchor='ms'); typed(270, 690, a)
    p.text(810, 590, 'Qty', 28, 700, MUTE, anchor='ms'); typed(810, 690, b)
    # person between, typing twice
    person(p, 540, 1480, 1.15, (60, 104, 160), 1, 'short')
    p.rect(300, 1480, 780, 1520, WOOD, r=10)
    # hand arrow hint
    p.text(270, 880, 'Typed once', 34, 800, MUTE, anchor='ms') if a >= 1 else None
    p.text(810, 880, 'Typed again', 34, 800, REDT, anchor='ms') if b >= 1 else None


def s2(p, t):
    p.text(W / 2, 270, 'Illustrative example. The details are invented.', 28, 700, MUTE, anchor='ms')
    screen(p, 190, 420, 890, 860, 'BILLING')
    p.text(540, 640, 'Qty', 32, 700, MUTE, anchor='ms')
    sw = ease_in_out(prog(t, cs(2) + 0.25, 0.4))
    col = mix(INK, REDT, sw)
    p.text(540, 760, '120' if sw < 0.5 else '102', 130, 800, col, anchor='ms')
    if sw > 0.5:
        p.rect(560 - 26, 660 - 6, 560 + 100, 800, (0, 0, 0, 0)) if False else None
        p.rect(540 - 40, 784, 540 + 40, 792, REDT, r=4)
    # invoice shortfall
    a = ease_out(prog(t, cs(2) + 1.3, 0.5))
    if a > 0:
        y = 1040 + (1 - a) * 40
        p.rect(190, y, 890, y + 270, mix(BG, (253, 232, 226), a), r=30)
        p.text(540, y + 120, 'Customer pays', 52, 800, mix(BG, INK, a), anchor='ms')
        p.text(540, y + 210, '18 units less', 80, 800, mix(BG, REDT, a), anchor='ms')


def s3(p, t):
    p.rect(0, 420, W, 1560, (240, 236, 228))
    clock(p, 540, 640, 150, 1, 0)
    # clock hands sweep from 1:00 to 4:30
    q = ease_in_out(prog(t, cs(3) + 0.1, 1.9))
    mins = q * 210
    hh = 1 + int(mins // 60); mm = int(mins % 60)
    p.rect(300, 470, 780, 810, (240, 236, 228))
    clock(p, 540, 640, 150, hh, mm)
    p.text(540, 880, f'{hh}:{mm:02d} PM', 70, 800, INK, anchor='ms')
    # two people hunting through paper
    desk(p, 1400)
    person(p, 280, 1400, 1.0, (180, 96, 110), 2, 'long')
    person(p, 800, 1400, 1.0, (60, 104, 160), 1, 'short')
    for k, x in enumerate((420, 540, 650)):
        r = math.sin(t * 3 + k) * 4
        p.rect(x, 1340 + r, x + 90, 1400, PAPER, r=6, outline=(206, 200, 192), width=3)
    p.text(540, 1010, 'Searching two systems', 38, 700, MUTE, anchor='ms')


def link(p, x0, x1, y, a, t):
    p.line([(x0, y), (lerp(x0, x1, a), y)], AMB, 18)
    if a >= 1:
        for k in range(3):
            u = (t * 0.9 + k / 3.0) % 1.0
            p.ell(lerp(x0, x1, u), y, 14, 14, WHITE)


def s4(p, t):
    p.text(W / 2, 270, 'Illustrative example. The details are invented.', 28, 700, MUTE, anchor='ms')
    screen(p, 70, 420, 470, 760, 'ERP')
    screen(p, 610, 420, 1010, 760, 'BILLING')
    a = ease_out(prog(t, cs(4) + 0.3, 0.7))
    link(p, 470, 610, 590, a, t)
    p.text(270, 590, 'Qty', 28, 700, MUTE, anchor='ms')
    p.text(270, 690, '120', 90, 800, INK, anchor='ms')
    b = prog(t, cs(4) + 1.2, 0.5)
    p.text(810, 590, 'Qty', 28, 700, MUTE, anchor='ms')
    if b > 0:
        p.text(810, 690, '120', 90, 800, mix(BG, GREEN, ease_out(b)), anchor='ms')
        p.ell(940, 520, 28, 28, GREEN)
        p.line([(927, 520), (937, 532), (955, 508)], WHITE, 7)
    p.text(270, 880, 'Typed once', 34, 800, INK, anchor='ms')
    p.text(810, 880, 'Arrives on its own', 34, 800, GREEN, anchor='ms') if b >= 1 else None
    person(p, 540, 1480, 1.15, (60, 104, 160), 1, 'short')
    p.rect(300, 1480, 780, 1520, WOOD, r=10)


def end(p, t):
    endcard(p, t, cs(5), 'Want to see where', 'your handoffs break?', 'Book a free technology review', 'platsera.com')


frame = make_frame(C, [s0, s1, s2, s3, s4], 'CUSTOM SOFTWARE AND AUTOMATION', end, label='Illustrative example')
if __name__ == '__main__':
    cli(frame, TOTAL)
