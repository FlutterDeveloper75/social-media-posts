"""wk7 static posts, 1080x1350. FB/IG: button 'Book your 30 minute review' + platsera.com/growth. LinkedIn: 'Book a free technology review' + platsera.com.
Run: BRAND_DIR=<dir with logo-light.png> python3 images_wk7.py <out dir>   (PNGs; Instagram JPEGs q92 go to <out dir>/ig)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'wk2', 'source'))
import lib
lib.BRAND = os.environ.get('BRAND_DIR')
from lib import *
from PIL import Image, ImageDraw
W, H, M = 1080, 1350, 90

FB_BTN, FB_URL = 'Book your 30 minute review', 'platsera.com/growth'
LI_BTN, LI_URL = 'Book a free technology review', 'platsera.com'


def closing(d, button, url):
    y = 1050
    d.line([M, y, W - M, y], fill=L_LINE, width=2)
    f = font(50, 800)
    while f.getlength(button) + 110 > W - 2 * M: f = font(f.size - 2, 800)
    bw, bh = f.getlength(button) + 110, 124; x0 = (W - bw) / 2; y0 = y + 52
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

def card(d, x0, y0, x1, y1, fill=L_ALT):
    d.rounded_rectangle([x0, y0, x1, y1], radius=30, fill=fill, outline=L_LINE, width=3)

def num(d, cx, cy, n, r=30, fill=L_INK, col=L_BG):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill); d.text((cx, cy + 2), n, font=font(r * 1.05, 800), fill=col, anchor='mm')


# Wed Jan 6, restaurants, P3 location tags (question hook)
def location_tip():
    img, d = canvas(); chip(d, 'FOR RESTAURANT OWNERS'); logo_tr(img)
    headline(d, [('Does your post', False), ('say where you are?', True)], y=310, size=86, step=102)
    card(d, M, 490, W - M, 1000)
    rows = ['Add your location tag before you post.', 'Name your neighborhood in the caption.', 'Use three local hashtags, not thirty.', 'Check the tag shows your current address.']
    for i, t in enumerate(rows):
        yy = 570 + i * 116
        num(d, M + 66, yy, str(i + 1))
        d.text((M + 122, yy + 2), t, font=font(32, 700), fill=L_INK, anchor='lm')
        if i < 3: d.line([M + 122, yy + 58, W - M - 36, yy + 58], fill=L_LINE, width=2)
    closing(d, FB_BTN, FB_URL); return img


# Thu Jan 7, service businesses, P7 three fixes on a made-up snow crew page (statement hook)
def snow_fixes():
    img, d = canvas(); chip(d, 'SNOW AND LAWN CREWS'); logo_tr(img)
    headline(d, [('Three fixes for a', False), ("snow crew's page.", True)], y=300, size=84, step=100)
    # mock page
    card(d, M, 470, 520, 1000, fill=L_BG)
    d.rounded_rectangle([M + 22, 492, 498, 640], radius=18, fill=(214, 228, 242))
    for k in range(22):
        x = M + 46 + (k * 83) % 370; y = 508 + (k * 47) % 112
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=L_BG)
    d.text((M + 30, 682), 'Sample Snow and Lawn', font=font(29, 800), fill=L_INK, anchor='lm')
    d.text((M + 30, 720), 'Made-up business, Des Plaines', font=font(21, 600), fill=L_MUTED, anchor='lm')
    for i, (lab, y) in enumerate((('Taking new customers?', 772), ('When do you plow?', 852), ('Phone number?', 932))):
        d.rounded_rectangle([M + 22, y - 32, 498, y + 32], radius=16, fill=None, outline=RED, width=4)
        num(d, M + 62, y, str(i + 1), r=21, fill=RED)
        d.text((M + 96, y + 2), lab, font=font(23, 700), fill=L_INK, anchor='lm')
    # fixes
    fixes = [['Say if you are', 'taking new', 'customers.'], ['Say when you', 'come out, like', 'snow depth.'], ['Put your phone', 'number at the', 'top.']]
    for i, lines in enumerate(fixes):
        y0 = 470 + i * 180
        card(d, 550, y0, W - M, y0 + 165)
        num(d, 596, y0 + 82, str(i + 1), r=26)
        for k, ln in enumerate(lines): d.text((642, y0 + 42 + k * 40), ln, font=font(29, 700), fill=L_INK, anchor='lm')
    closing(d, FB_BTN, FB_URL); return img


# Fri Jan 8, restaurants, P8 offer with a Valentine's hook (statement hook, no price on the image)
def valentines():
    img, d = canvas(); chip(d, 'FOR RESTAURANT OWNERS'); logo_tr(img)
    headline(d, [("Valentine's Day is", False), ('five weeks away.', True)], y=310, size=84, step=100)
    card(d, M, 490, W - M, 1000)
    d.text((M + 40, 552), 'WHAT TO GET ON YOUR PAGE', font=font(26, 800), fill=L_MUTED, anchor='lm')
    rows = [('Early Jan', 'Decide if you will run a set menu.'), ('Late Jan', 'Post the menu and how to book.'), ('Early Feb', 'Show one dish from the menu.'), ('Feb 14', "Post tonight's hours.")]
    for i, (when, what) in enumerate(rows):
        yy = 638 + i * 92
        d.rounded_rectangle([M + 40, yy - 30, M + 240, yy + 30], radius=30, fill=L_INK)
        d.text((M + 140, yy + 2), when, font=font(27, 800), fill=AMBER, anchor='mm')
        d.text((M + 264, yy + 2), what, font=font(29, 700), fill=L_INK, anchor='lm')
    closing(d, FB_BTN, FB_URL); return img


# Fri Jan 8, LinkedIn E3 promo
def li_order_status():
    img, d = canvas(); chip(d, 'FOR OPERATIONS LEADERS'); logo_tr(img)
    headline(d, [('"Where is my order?"', False), ('Let an agent draft it.', True), ('A person sends it.', False)], y=300, size=68, step=88)
    card(d, M, 540, W - M, 1010, fill=L_BG)
    steps = [('Customer emails', 'asking where the order is', L_ALT), ('Agent drafts a reply', 'using your order and shipping data', L_ALT), ('A person checks it', 'edits it, then approves', (255, 240, 196)), ('The reply goes out', 'and the approval is logged', L_ALT)]
    for i, (a, b, col) in enumerate(steps):
        y0 = 562 + i * 111
        d.rounded_rectangle([M + 24, y0, W - M - 24, y0 + 94], radius=22, fill=col, outline=L_LINE, width=2)
        num(d, M + 76, y0 + 47, str(i + 1), r=26)
        d.text((M + 124, y0 + 31), a, font=font(31, 800), fill=L_INK, anchor='lm')
        d.text((M + 124, y0 + 68), b, font=font(24, 600), fill=L_MUTED, anchor='lm')
    closing(d, LI_BTN, LI_URL); return img


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out + '/ig', exist_ok=True)
    for name, fn, ig in [('fb-location-tip', location_tip, True), ('fb-snow-three-fixes', snow_fixes, True), ('fb-valentines-offer', valentines, True), ('li-order-status-draft', li_order_status, False)]:
        im = fn().convert('RGB'); im.save(f'{out}/{name}.png'); print(name, im.size)
        if ig: im.save(f'{out}/ig/{name}.jpg', quality=92, subsampling=0)
