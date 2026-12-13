"""wk5 static posts, 1080x1350. FB/IG: button 'Book your 30 minute review' + platsera.com/growth. LinkedIn: 'Book a free technology review' + platsera.com.
Run: python3 images_wk5.py <out dir>   (writes PNGs; Instagram JPEGs q92 go to <out dir>/ig)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'wk2', 'source'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'wk4', 'source'))
import lib
lib.BRAND = os.environ.get('BRAND_DIR', '/tmp/claude-0/-home-claude-social-media-posts/1768cef0-2c41-5113-9b81-7c57c550c2b5/scratchpad/brand')
from lib import *
import images_wk4 as w4
from images_wk4 import closing, logo_tr, chip, headline, canvas, tick, M, W, H
import images as old
lib.BRAND = os.environ.get('BRAND_DIR', '/tmp/claude-0/-home-claude-social-media-posts/1768cef0-2c41-5113-9b81-7c57c550c2b5/scratchpad/brand')

FB_BTN, FB_URL = 'Book your 30 minute review', 'platsera.com/growth'


def numbered(d, rows, y0, step, size=34):
    for i, (n, t) in enumerate(rows):
        yy = y0 + i * step
        d.ellipse([M, yy, M + 76, yy + 76], fill=L_INK); d.text((M + 38, yy + 40), n, font=font(40, 800), fill=L_BG, anchor='mm')
        f = font(size, 700); lines = wrap(t, f, W - 2 * M - 120); ty = yy + 40 - (len(lines) - 1) * 21
        for k, ln in enumerate(lines): d.text((M + 110, ty + k * 42), ln, font=f, fill=L_INK, anchor='lm')


# P3 tip, Wed Dec 23, restaurants
def photo_tip():
    img, d = canvas(); chip(d, 'FOR RESTAURANT OWNERS  ·  FREE TIP'); logo_tr(img)
    headline(d, [('Better food photos', False), ('in 3 steps.', True)], y=330)
    numbered(d, [('1', 'Sit by a window. Turn off the overhead lights.'), ('2', 'Wipe the rim of the plate.'), ('3', 'Hold your phone straight above the dish.')], 560, 140)
    closing(img, d, FB_BTN, FB_URL); return img


# P7 three fixes, Thu Dec 24, HVAC (made-up business)
def three_fixes():
    img, d = canvas(); chip(d, 'HVAC AND TRADES OWNERS'); logo_tr(img)
    headline(d, [('3 fixes for a', False), ('heating page.', True)], y=330)
    d.rounded_rectangle([M, 500, W - M, 1000], radius=30, fill=L_ALT, outline=L_LINE, width=3)
    d.ellipse([M + 30, 530, M + 100, 600], fill=AMBER)
    d.text((M + 120, 560), 'Sample Heating and Air', font=font(34, 800), fill=L_INK, anchor='lm')
    d.text((M + 120, 596), 'Illustrative page. Made-up business.', font=font(24, 600), fill=L_MUTED, anchor='lm')
    d.line([M + 30, 630, W - M - 30, 630], fill=L_LINE, width=2)
    rows = [('1', 'Pin one finished job to the top'), ('2', 'Use a real crew photo as the cover'), ('3', 'List your service area in About')]
    for i, (n, t) in enumerate(rows):
        yy = 666 + i * 108
        d.ellipse([M + 30, yy, M + 94, yy + 64], fill=L_INK); d.text((M + 62, yy + 34), n, font=font(34, 800), fill=L_BG, anchor='mm')
        d.text((M + 120, yy + 34), t, font=font(33, 700), fill=L_INK, anchor='lm')
    closing(img, d, FB_BTN, FB_URL); return img


# P8 offer, Sat Dec 26, restaurants (plans, no price on the image)
def plans():
    img, d = canvas(); chip(d, 'FOR RESTAURANT OWNERS'); logo_tr(img)
    headline(d, [('Starter or Local?', False), ('Pick by posts.', True)], y=330)
    cols = [('Starter', ['8 posts a month', '2 platforms', 'Review replies']), ('Local', ['12 posts a month', '3 platforms', 'Short videos', '1 email a month'])]
    cw = (W - 2 * M - 30) // 2
    for i, (name, items) in enumerate(cols):
        x0 = M + i * (cw + 30)
        d.rounded_rectangle([x0, 520, x0 + cw, 1000], radius=30, fill=L_ALT, outline=(L_INK if i == 1 else L_LINE), width=(4 if i == 1 else 3))
        d.text((x0 + 36, 590), name, font=font(48, 800), fill=L_INK, anchor='ls')
        d.line([x0 + 36, 622, x0 + cw - 36, 622], fill=L_LINE, width=2)
        for k, t in enumerate(items):
            yy = 680 + k * 76
            tick(d, x0 + 56, yy); d.text((x0 + 96, yy + 2), t, font=font(30, 700), fill=L_INK, anchor='lm')
    closing(img, d, FB_BTN, FB_URL); return img


# LinkedIn E3 promo (re-render of li-ai-agents with the current closing block)
def li_agents():
    old.footer = w4.new_footer
    return old.agents().convert('RGB')


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out + '/ig', exist_ok=True)
    for name, fn, ig in [('fb-photo-tip-restaurant', photo_tip, True), ('fb-hvac-three-fixes', three_fixes, True), ('fb-restaurant-plans-offer', plans, True), ('li-ai-agents-v2', li_agents, False)]:
        im = fn().convert('RGB'); im.save(f'{out}/{name}.png'); print(name, im.size)
        if ig: im.save(f'{out}/ig/{name}.jpg', quality=92, subsampling=0)
