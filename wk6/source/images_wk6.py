"""wk6 static posts, 1080x1350. FB/IG: button 'Book your 30 minute review' + platsera.com/growth. LinkedIn: 'Book a free technology review' + platsera.com.
Run: BRAND_DIR=<dir with logo-light.png> python3 images_wk6.py <out dir>   (PNGs; Instagram JPEGs q92 go to <out dir>/ig)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'wk2', 'source'))
import lib
lib.BRAND = os.environ.get('BRAND_DIR')
from lib import *
W, H, M = 1080, 1350, 90
from PIL import Image, ImageDraw

FB_BTN, FB_URL = 'Book your 30 minute review', 'platsera.com/growth'
LI_BTN, LI_URL = 'Book a free technology review', 'platsera.com'


def closing(img, d, button, url):
    y = 1050
    d.line([M, y, W - M, y], fill=L_LINE, width=2)
    f = font(50, 800)
    while f.getlength(button) + 110 > W - 2 * M: f = font(f.size - 2, 800)
    tw = f.getlength(button); bw, bh = tw + 110, 124
    x0 = (W - bw) / 2; y0 = y + 52
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=62, fill=AMBER)
    d.text((W / 2, y0 + bh / 2 + 2), button, font=f, fill=L_INK, anchor='mm')
    d.text((W / 2, y0 + bh + 62), url, font=font(40, 700), fill=L_INK, anchor='mm')

def logo_tr(img):
    lg = logo(210, 'light'); img.paste(lg, (W - M - lg.width, M - 4), lg)

def chip(d, txt):
    f = font(25, 800); w = f.getlength(txt)
    d.rounded_rectangle([M, M, M + w + 48, M + 56], radius=28, fill=L_INK)
    d.text((M + 24, M + 29), txt, font=f, fill=L_BG, anchor='lm')

def headline(d, lines, y=300, size=92, step=106):
    for i, (txt, hl) in enumerate(lines):
        f = font(size, 800); w = f.getlength(txt); yy = y + i * step
        if hl: d.rectangle([M - 14, yy - size * 0.84, M + w + 14, yy + size * 0.22], fill=AMBER)
        d.text((M, yy), txt, font=f, fill=L_INK, anchor='ls')

def canvas():
    img = Image.new('RGB', (W, H), L_BG); return img, ImageDraw.Draw(img)

def tick(d, x, y, col=(40, 150, 84)):
    d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=col)
    d.line([x - 10, y, x - 3, y + 8, x + 11, y - 9], fill=L_BG, width=6)

def numbered(d, rows, y0, step, size=34):
    for i, (n, t) in enumerate(rows):
        yy = y0 + i * step
        d.ellipse([M, yy, M + 76, yy + 76], fill=L_INK); d.text((M + 38, yy + 40), n, font=font(40, 800), fill=L_BG, anchor='mm')
        f = font(size, 700); lines = wrap(t, f, W - 2 * M - 120); ty = yy + 40 - (len(lines) - 1) * 21
        for k, ln in enumerate(lines): d.text((M + 110, ty + k * 42), ln, font=f, fill=L_INK, anchor='lm')


# Mon Dec 28, restaurants, P3 January guide (keyword comment)
def january_guide():
    img, d = canvas(); chip(d, 'FOR RESTAURANT OWNERS  ·  FREE GUIDE'); logo_tr(img)
    headline(d, [('30 post ideas', False), ('for January.', True)], y=330)
    d.rounded_rectangle([M, 520, W - M, 1000], radius=30, fill=L_ALT, outline=L_LINE, width=3)
    rows = ['Dishes you can shoot in a minute', 'People in your kitchen and dining room', 'Reasons for regulars to come back', 'Questions guests already ask you']
    for i, t in enumerate(rows):
        yy = 580 + i * 70
        tick(d, M + 56, yy + 8); d.text((M + 100, yy + 10), t, font=font(32, 700), fill=L_INK, anchor='lm')
    f = font(44, 800); txt = 'Comment JANUARY'
    bw = f.getlength(txt) + 90; x0 = (W - bw) / 2
    d.rounded_rectangle([x0, 860, x0 + bw, 960], radius=50, fill=L_INK)
    d.text((W / 2, 912), txt, font=f, fill=AMBER, anchor='mm')
    closing(img, d, FB_BTN, FB_URL); return img


# Thu Dec 31, HVAC and trades, P5 myth (busy enough)
def busy_enough():
    img, d = canvas(); chip(d, 'HVAC AND TRADES OWNERS'); logo_tr(img)
    headline(d, [('Busy now.', False), ('What does April', False), ('look like?', True)], y=330, size=88, step=102)
    d.rounded_rectangle([M, 680, W - M, 1000], radius=30, fill=L_ALT, outline=L_LINE, width=3)
    d.text((M + 40, 740), 'THE MYTH', font=font(26, 800), fill=L_MUTED, anchor='lm')
    d.text((M + 40, 806), '"We are busy enough already."', font=font(44, 800), fill=L_INK, anchor='lm')
    d.line([M + 40, 850, W - M - 40, 850], fill=L_LINE, width=2)
    for k, ln in enumerate(wrap('A post you make today is still on your page when the calendar turns.', font(32, 700), W - 2 * M - 80)):
        d.text((M + 40, 900 + k * 44), ln, font=font(32, 700), fill=L_INK, anchor='lm')
    closing(img, d, FB_BTN, FB_URL); return img


# Sat Jan 2, restaurants, P8 founding rate with January hook (no price on the image)
def founding_rate():
    img, d = canvas(); chip(d, 'FOR RESTAURANT OWNERS'); logo_tr(img)
    headline(d, [('A steady page', False), ('for the new year.', True)], y=330)
    d.rounded_rectangle([M, 520, W - M, 1000], radius=30, fill=L_ALT, outline=L_LINE, width=3)
    d.text((M + 40, 590), 'FOUNDING RATE', font=font(26, 800), fill=L_MUTED, anchor='lm')
    d.text((M + 40, 664), 'The first 20 restaurants', font=font(46, 800), fill=L_INK, anchor='lm')
    d.text((M + 40, 722), 'keep their price for 12 months.', font=font(46, 800), fill=L_INK, anchor='lm')
    d.line([M + 40, 774, W - M - 40, 774], fill=L_LINE, width=2)
    for i, t in enumerate(['Cancel anytime', 'No setup fee']):
        yy = 836 + i * 72
        tick(d, M + 62, yy); d.text((M + 106, yy + 2), t, font=font(34, 700), fill=L_INK, anchor='lm')
    closing(img, d, FB_BTN, FB_URL); return img


# Thu Dec 31, LinkedIn E3 promo
def li_three_questions():
    img, d = canvas(); chip(d, 'FOR OPERATIONS LEADERS'); logo_tr(img)
    headline(d, [('Before an AI agent', False), ('goes live, ask', False), ('three questions.', True)], y=330, size=84, step=100)
    numbered(d, [('1', 'What did it change?'), ('2', 'What did it skip?'), ('3', 'Who approved it?')], 640, 122, size=40)
    closing(img, d, LI_BTN, LI_URL); return img


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out + '/ig', exist_ok=True)
    for name, fn, ig in [('fb-january-guide', january_guide, True), ('fb-hvac-busy-enough', busy_enough, True), ('fb-restaurant-founding-rate', founding_rate, True), ('li-agent-three-questions', li_three_questions, False)]:
        im = fn().convert('RGB'); im.save(f'{out}/{name}.png'); print(name, im.size)
        if ig: im.save(f'{out}/ig/{name}.jpg', quality=92, subsampling=0)
