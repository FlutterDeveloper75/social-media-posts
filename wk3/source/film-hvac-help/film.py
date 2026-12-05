"""HVAC how-we-help film. Reuses the drawing kit from film8 (Pen, captions, end card)."""
import sys, json, math, subprocess
sys.path.insert(0, '/home/claude/film8')
import film as K                                  # film8 kit
from PIL import Image, ImageDraw
from film import Pen, W, H, FPS, S, BG, INK, MUTE, AMB, RED, WHITE, font, ease_out, ease_in_out, prog, clamp, mix, lerp, logo

TL = json.load(open('/home/claude/film9/timeline.json'))
K.C = TL['caps']; K.TL = TL; C = TL['caps']; TOTAL = TL['total']


def _captions(p, t):
    act = [c for c in C if c['start'] - 0.02 <= t <= c['end'] + 0.12]
    if not act: return
    c = act[-1]; f = font(40 * S, 600); lines = K.wrap(c['text'], f, (W - 220) * S)
    hh = 54 * len(lines) + 34; y0 = 1716 - hh / 2
    p.rect(90, y0, W - 90, y0 + hh, WHITE, r=24)
    for i, ln in enumerate(lines): p.text(W / 2, y0 + 58 + i * 54, ln, 40, 600, INK, anchor='ms')
K.captions = _captions
def cs(i): return C[i]['start']

NAVY = (34, 44, 78); NIGHT = (24, 30, 58); SNOW = (236, 240, 246); STEEL = (196, 202, 210); STEEL_D = (150, 158, 170)
CAP = (220, 70, 40); SKIN = (205, 150, 110); SKIN2 = (240, 200, 165); UNI = (46, 84, 130); UNI_D = (34, 62, 98)
BIZ = 'Oakline Heating & Air'


def chip(p, a=1.0):
    txt = 'FOR HVAC AND SERVICE PROS'; w = p.tw(txt, 26, 800)
    p.rect(90, 92, 90 + w + 48, 148, mix(BG, INK, a), r=28)
    p.text(114, 130, txt, 26, 800, mix(BG, WHITE, a))


def tech(p, cx, feet, sc=1.0, phone_up=0.0):
    """Standing HVAC tech with a red cap. Returns phone position if raised."""
    leg = 190 * sc; body = 250 * sc; hw = 64 * sc
    p.rect(cx - hw + 6, feet - leg, cx - 6, feet, UNI_D, r=int(18 * sc)); p.rect(cx + 6, feet - leg, cx + hw - 6, feet, UNI_D, r=int(18 * sc))
    p.rect(cx - hw - 6, feet - 24 * sc, cx - 4, feet, INK, r=int(10 * sc)); p.rect(cx + 4, feet - 24 * sc, cx + hw + 6, feet, INK, r=int(10 * sc))
    top = feet - leg - body
    p.rect(cx - hw, top, cx + hw, feet - leg + 20 * sc, UNI, r=int(50 * sc))
    hy = top - 56 * sc
    p.ell(cx, hy, 50 * sc, 54 * sc, SKIN)
    p.d.chord([(cx - 54 * sc) * S, (hy - 64 * sc) * S, (cx + 54 * sc) * S, (hy + 30 * sc) * S], 180, 360, fill=CAP)
    p.rect(cx, hy - 22 * sc, cx + 78 * sc, hy - 8 * sc, CAP, r=int(6 * sc))
    # left arm down with wrench
    p.line([(cx - hw + 10, top + 60 * sc), (cx - hw - 20 * sc, top + 210 * sc)], UNI, 32 * sc)
    p.line([(cx - hw - 20 * sc, top + 210 * sc), (cx - hw - 34 * sc, top + 290 * sc)], STEEL_D, 12 * sc)
    # right arm, raises the phone
    sx, sy = cx + hw - 10, top + 60 * sc
    hx = lerp(cx + hw + 20 * sc, cx + hw + 70 * sc, phone_up); hyy = lerp(top + 220 * sc, top - 10 * sc, phone_up)
    p.line([(sx, sy), (hx, hyy)], UNI, 32 * sc); p.ell(hx, hyy, 17 * sc, 17 * sc, SKIN)
    if phone_up > 0.05:
        p.rect(hx - 26 * sc, hyy - 100 * sc, hx + 26 * sc, hyy + 4 * sc, INK, r=int(10 * sc))
        p.rect(hx - 21 * sc, hyy - 94 * sc, hx + 21 * sc, hyy - 2 * sc, (180, 210, 240), r=int(6 * sc))
        return hx, hyy - 48 * sc
    return None


def furnace(p, x0, y0, sc=1.0):
    w, h = 300 * sc, 520 * sc
    p.rect(x0, y0, x0 + w, y0 + h, STEEL, r=int(14 * sc))
    p.rect(x0, y0, x0 + w, y0 + 60 * sc, STEEL_D, r=int(14 * sc))
    for k in range(5): p.rect(x0 + 40 * sc, y0 + (100 + 24 * k) * sc, x0 + w - 40 * sc, y0 + (110 + 24 * k) * sc, STEEL_D, r=4)
    p.rect(x0 + 100 * sc, y0 + 300 * sc, x0 + 200 * sc, y0 + 380 * sc, (60, 60, 66), r=int(10 * sc))
    p.ell(x0 + 150 * sc, y0 + 345 * sc, 22 * sc, 26 * sc, (90, 150, 255)); p.ell(x0 + 150 * sc, y0 + 350 * sc, 11 * sc, 14 * sc, (200, 230, 255))
    p.rect(x0 + 120 * sc, y0 - 160 * sc, x0 + 180 * sc, y0, STEEL_D)          # flue pipe


def basement(p):
    p.rect(0, 760, W, 1560, (214, 220, 228)); p.rect(0, 1440, W, 1560, (172, 168, 160))
    for k in range(6): p.rect(0, 800 + k * 110, W, 804 + k * 110, (204, 210, 218))
    furnace(p, 600, 920)
    p.rect(180, 1380, 380, 1450, (60, 60, 64), r=14); p.rect(230, 1350, 330, 1384, None, r=10, outline=(60, 60, 64), width=10)


def s1(p, t, phone_up=0.0):
    chip(p)
    K.marker_line(p, 90, 380, 'Too busy to post?', 96, hl=False)
    K.marker_line(p, 90, 505, 'Your customers', 96)
    K.marker_line(p, 90, 630, 'still check.', 96, hl=False)
    basement(p)
    return tech(p, 400, 1470, 1.0, phone_up)


def job_photo(p, x0, y0, w, h, kind=0):
    """Small illustrated job photo: 0 furnace, 1 AC unit, 2 van."""
    bgc = [(255, 222, 170), (200, 228, 245), (220, 236, 214)][kind % 3]
    p.rect(x0, y0, x0 + w, y0 + h, bgc, r=int(min(w, h) * 0.06))
    cx, cy, sc = x0 + w / 2, y0 + h / 2, min(w, h) / 600
    if kind % 3 == 0:
        f = sc * 0.62; furnace(p, cx - 150 * f, cy - 200 * f, f)
    elif kind % 3 == 1:
        p.rect(cx - 170 * sc, cy - 120 * sc, cx + 170 * sc, cy + 150 * sc, STEEL, r=int(18 * sc))
        p.ell(cx, cy + 15 * sc, 110 * sc, 110 * sc, STEEL_D); p.ell(cx, cy + 15 * sc, 90 * sc, 90 * sc, (120, 128, 140))
        for a in range(4):
            ang = a * math.pi / 2 + 0.4
            p.line([(cx, cy + 15 * sc), (cx + 80 * sc * math.cos(ang), cy + 15 * sc + 80 * sc * math.sin(ang))], STEEL, 18 * sc)
    else:
        van(p, cx - 230 * sc, cy + 140 * sc, sc * 0.9)


def van(p, x0, base, sc=1.0, lights=False):
    p.rect(x0, base - 230 * sc, x0 + 470 * sc, base - 40 * sc, WHITE, r=int(30 * sc))
    p.rect(x0 + 330 * sc, base - 200 * sc, x0 + 450 * sc, base - 120 * sc, (150, 190, 230), r=int(12 * sc))
    p.rect(x0, base - 120 * sc, x0 + 470 * sc, base - 90 * sc, CAP)
    p.ell(x0 + 100 * sc, base - 40 * sc, 44 * sc, 44 * sc, INK); p.ell(x0 + 370 * sc, base - 40 * sc, 44 * sc, 44 * sc, INK)
    p.ell(x0 + 100 * sc, base - 40 * sc, 18 * sc, 18 * sc, STEEL); p.ell(x0 + 370 * sc, base - 40 * sc, 18 * sc, 18 * sc, STEEL)
    if sc > 0.6: p.text(x0 + 30 * sc, base - 150 * sc, 'Oakline', int(44 * sc), 800, UNI)
    if lights: p.poly([(x0 + 470 * sc, base - 110 * sc), (x0 + 780 * sc, base - 160 * sc), (x0 + 780 * sc, base - 20 * sc)], (255, 240, 170))


def calendar(p, t, t0):
    """Week grid; post cards drop into Tue and Fri of three weeks."""
    x0, y0, x1 = 90, 300, 990; cw = (x1 - x0) / 7
    p.rect(x0 - 20, y0 - 20, x1 + 20, y0 + 1180, WHITE, r=36)
    p.text(x0 + 10, y0 + 70, 'December', 56, 800, INK)
    p.text(x1 - 10, y0 + 70, BIZ, 30, 700, MUTE, anchor='rs')
    for i, dname in enumerate('MTWTFSS'):
        p.text(x0 + cw * i + cw / 2, y0 + 150, dname, 30, 800, MUTE, anchor='ms')
    rows = 3; rh = 300; gy = y0 + 180
    for r in range(rows + 1): p.rect(x0, gy + r * rh, x1, gy + r * rh + 3, (230, 226, 220))
    slots = [(r, c) for r in range(rows) for c in (1, 4)]
    for k, (r, c) in enumerate(slots):
        q = ease_out(prog(t, t0 + 0.15 + k * 0.32, 0.35))
        if q <= 0: continue
        bw = cw * 1.7; bx = x0 + cw * c + cw / 2 - bw / 2; by = gy + r * rh + 18 - (1 - q) * 120
        p.rect(bx, by, bx + bw, by + rh - 36, (248, 246, 242), r=18)
        job_photo(p, bx + 10, by + 10, bw - 20, rh - 130, k)
        p.rect(bx + 14, by + rh - 106, bx + bw - 40, by + rh - 90, (210, 204, 196), r=8)
        p.rect(bx + 14, by + rh - 76, bx + bw * 0.55, by + rh - 62, (226, 220, 212), r=8)
        p.ell(bx + bw - 24, by + rh - 70, 12, 12, (40, 170, 90))


def check(p, x, y, sz, col):
    p.line([(x, y), (x + sz * .35, y + sz * .35), (x + sz, y - sz * .45)], col, sz * .22)


def polaroid(p, cx, cy, size):
    p.rect(cx - size / 2, cy - size / 2, cx + size / 2, cy + size / 2 + size * .16, WHITE, r=int(size * .04))
    job_photo(p, cx - size / 2 + size * .06, cy - size / 2 + size * .06, size * .88, size * .88, 0)


def night_house(p, t, van_q=None):
    p.rect(0, 160, W, 1600, NIGHT)
    p.ell(860, 330, 54, 54, (240, 236, 210))
    p.rect(0, 1330, W, 1600, SNOW)
    # house
    p.poly([(160, 820), (520, 560), (880, 820)], (70, 50, 52))
    p.rect(200, 820, 840, 1340, (120, 92, 82))
    p.rect(300, 920, 520, 1120, (255, 214, 140))                  # lit window
    p.rect(405, 920, 415, 1120, (120, 92, 82)); p.rect(300, 1015, 520, 1025, (120, 92, 82))
    # neighbor in a blanket at the window, shivering
    sh = 4 * math.sin(t * 40) if van_q is None else 0
    p.ell(470 + sh, 990, 34, 36, SKIN2); p.rect(420 + sh, 1022, 520 + sh, 1120, (150, 110, 190), r=30)
    p.rect(620, 1000, 760, 1340, (80, 60, 56), r=8)                # door
    p.rect(860, 1240, W, 1340, (90, 94, 104))                      # driveway
    for k in range(40):                                            # snow
        x = (k * 97 + 37) % W; y = 160 + ((k * 211 + t * 160 * (1 + k % 3)) % 1180)
        p.ell(x, y, 5 + k % 3, 5 + k % 3, (230, 236, 246))
    if van_q is not None:
        vx = lerp(-700, 560, van_q)
        van(p, vx, 1420, 0.95, lights=True)


def biz_page(p, t, tap_t, dy=0.0):
    """The business page on the neighbor's phone, drawn full screen in a phone frame."""
    x0, y0, x1, y1 = 160, 300 + dy, 920, 1600 + dy
    p.rect(x0, y0, x1, y1, INK, r=70); sx0, sy0, sx1, sy1 = x0 + 22, y0 + 22, x1 - 22, y1 - 22
    p.rect(sx0, sy0, sx1, sy1, WHITE, r=50)
    p.rect(sx0, sy0, sx1, sy0 + 210, (46, 84, 130), r=50); p.rect(sx0, sy0 + 150, sx1, sy0 + 210, (46, 84, 130))
    p.ell(sx0 + 100, sy0 + 230, 64, 64, CAP); p.text(sx0 + 100, sy0 + 248, 'OH', 40, 800, WHITE, anchor='ms')
    p.text(sx0 + 40, sy0 + 350, BIZ, 40, 800, INK)
    p.ell(sx0 + 52, sy0 + 386, 9, 9, (40, 170, 90)); p.text(sx0 + 70, sy0 + 398, 'Posted 2 days ago', 30, 700, (30, 140, 70))
    gw = (sx1 - sx0 - 60) / 2
    for k in range(4):
        gx = sx0 + 20 + (k % 2) * (gw + 20); gy = sy0 + 440 + (k // 2) * (gw + 20)
        q = ease_out(prog(t, cs(3) + 2.0 + k * 0.12, 0.3))
        if q > 0: job_photo(p, gx, gy + (1 - q) * 40, gw, gw, [0, 1, 2, 0][k])
    by = sy1 - 150
    pressed = tap_t is not None and t >= tap_t
    p.rect(sx0 + 30, by, sx1 - 30, by + 110, (40, 150, 80) if not pressed else (30, 120, 64), r=55)
    p.text((sx0 + sx1) / 2, by + 72, 'Call', 44, 800, WHITE, anchor='ms')
    if pressed and t < tap_t + 0.5:
        q = prog(t, tap_t, 0.5); r = 30 + 160 * q; cx, cy = (sx0 + sx1) / 2, by + 55
        p.d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], outline=WHITE, width=int((9 * (1 - q) + 1) * S))


def blend_into(p, other, q):
    if q <= 0: return
    p.im = other.im if q >= 1 else Image.blend(p.im, other.im, q); p.d = ImageDraw.Draw(p.im)


def frame(t):
    p = Pen()
    # 1-2: basement, hook fades, photo goes to Platsera
    if t < cs(2) + 0.3:
        up = ease_out(prog(t, cs(1) + 0.05, 0.5))
        q = Pen(); phone = s1(q, t, up)
        fade = ease_in_out(prog(t, cs(1) + 0.05, 0.4))
        if fade > 0:
            q.rect(0, 200, W, 740, mix(BG, BG, 1))   # clear the hook block
            chip(q)
            if fade < 1:
                q2 = Pen(); s1(q2, t, up); q.im = Image.blend(q2.im, q.im, fade); q.d = ImageDraw.Draw(q.im)
        p = q
        fl = cs(1) + 0.75
        if fl <= t < fl + 0.3 and phone:
            r = 40 + 260 * prog(t, fl, 0.3); a = 1 - prog(t, fl, 0.3)
            p.ell(phone[0], phone[1], r, r, mix(BG, WHITE, a) if False else (255, 255, 255))
        if t >= fl + 0.1 and phone:
            qf = ease_in_out(prog(t, fl + 0.1, 0.7))
            cx = lerp(phone[0], 540, qf); cy = lerp(phone[1], 470, qf); size = lerp(40, 330, qf)
            polaroid(p, cx, cy, size)
            qs = ease_out(prog(t, fl + 0.85, 0.3))
            if qs > 0:
                txt = 'Sent to Platsera'; tw = p.tw(txt, 38, 800); bx = 540 - (tw + 110) / 2
                p.rect(bx, 700, bx + tw + 110, 780, mix(BG, INK, qs), r=40)
                check(p, bx + 30, 742, 32, mix(BG, AMB, qs)); p.text(bx + 84, 754, txt, 38, 800, mix(BG, WHITE, qs))
    # 3: calendar
    if t >= cs(2) - 0.05:
        cp = Pen(); calendar(cp, t, cs(2)); chip(cp); K.illustrative(cp)
        blend_into(p, cp, ease_out(prog(t, cs(2) - 0.05, 0.25)))
    # 4: night house, then the business page
    if t >= cs(3) - 0.05:
        np_ = Pen(); night_house(np_, t); p.rect(0, 0, W, 160, BG)
        blend_into(p, np_, ease_out(prog(t, cs(3) - 0.05, 0.25)))
        ph = cs(3) + 1.75
        if t >= ph:
            bp = Pen(); night_house(bp, t)
            qy = ease_out(prog(t, ph, 0.45))
            biz_page(bp, t, cs(4) + 0.05, dy=(1 - qy) * 1400)
            p.im = bp.im; p.d = ImageDraw.Draw(p.im)
    # 5: van arrives
    va = cs(4) + 0.5
    if t >= va:
        vp = Pen(); night_house(vp, t, ease_out(prog(t, va, 0.9)))
        blend_into(p, vp, ease_out(prog(t, va, 0.15)))
    if cs(2) - 0.05 <= t < cs(5) - 0.05 or t < cs(2):
        p.rect(0, 0, W, 160, BG); p.rect(0, 1600, W, H, BG); chip(p)
        if t >= cs(2) - 0.05: K.illustrative(p)
    # 6: end card
    if t >= cs(5) - 0.05:
        ep = Pen(); K.endcard(ep, t)
        blend_into(p, ep, ease_out(prog(t, cs(5) - 0.05, 0.25)))
    K.captions(p, t)
    if t < cs(5) - 0.05:
        lg = logo(190, 'light'); p.paste(lg, 90, 1840 - lg.height)
    return p.out()


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'stills':
    for tt in sys.argv[2:]: frame(float(tt)).save(f'/tmp/f9_{tt}.png')

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'render':
    out = sys.argv[2]; n = int(round(TOTAL * FPS))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709',
                           '-color_trc', 'bt709', '-colorspace', 'bt709', out], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('done', out, n)

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'cal':
    p = Pen(); calendar(p, 9.0, 5.7); p.out().resize((540, 960)).save('/tmp/f9_cal.png')

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 's1':
    p = Pen(); s1(p, 0); p.out().resize((540, 960)).save('/tmp/f9_s1.png')
