"""wk4 static posts, 1080x1350. FB/IG: button 'Book your 30 minute review' + platsera.com/growth. LinkedIn: 'Book a free technology review' + platsera.com."""
import sys
sys.path.insert(0, '/home/claude/social-media-posts/wk2/source')
import lib
lib.BRAND = '/tmp/claude-0/-home-claude-social-media-posts/988d2154-4ea4-5f85-b628-2be9f0c01349/scratchpad/brand'
from lib import *
from PIL import Image, ImageDraw
import images as old

W, H, M = 1080, 1350, 90

def closing(img, d, button, url):
    y = 1050
    d.line([M, y, W - M, y], fill=L_LINE, width=2)
    f = font(50, 800); tw = f.getlength(button); bw, bh = tw + 110, 124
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

def new_footer(img, d, dark, cta, url):
    logo_tr(img); closing(img, d, cta, url)

def canvas():
    img = Image.new('RGB', (W, H), L_BG); return img, ImageDraw.Draw(img)

def tick(d, x, y, col=(40, 150, 84)):
    d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=col)
    d.line([x - 10, y, x - 3, y + 8, x + 11, y - 9], fill=L_BG, width=6)

# A. Restaurants P8 offer, holiday hook (Wed Dec 16)
def holiday_ready():
    img, d = canvas(); chip(d, 'FOR RESTAURANT OWNERS'); logo_tr(img)
    headline(d, [('Holiday guests', False), ('are choosing', False), ('where to go.', False), ('Is your page ready?', True)], y=320, size=88, step=100)
    for i, t in enumerate(['Holiday hours', 'Gift cards', 'Party bookings']):
        y0 = 710 + i * 104
        d.rounded_rectangle([M, y0, W - M, y0 + 86], radius=22, fill=L_ALT, outline=L_LINE, width=2)
        tick(d, M + 52, y0 + 43); d.text((M + 100, y0 + 44), t, font=font(38, 700), fill=L_INK, anchor='lm')
        d.text((W - M - 30, y0 + 44), 'Posted', font=font(28, 600), fill=L_MUTED, anchor='rm')
    closing(img, d, 'Book your 30 minute review', 'platsera.com/growth'); return img

# B. Service P3 tip, meet the crew (Thu Dec 17)
def crew():
    img, d = canvas(); chip(d, 'PLUMBING AND HVAC OWNERS  ·  FREE TIP'); logo_tr(img)
    headline(d, [('Put a face', False), ('on your crew.', True)], y=330)
    d.rounded_rectangle([M, 560, W - M, 1000], radius=30, fill=L_ALT, outline=L_LINE, width=3)
    d.ellipse([M + 40, 610, M + 220, 790], fill=(214, 208, 199)); d.ellipse([M + 90, 640, M + 170, 720], fill=(236, 232, 226)); d.pieslice([M + 60, 720, M + 200, 860], 180, 360, fill=(236, 232, 226))
    d.text((M + 260, 660), '[First name]', font=font(46, 800), fill=L_INK, anchor='ls')
    d.text((M + 260, 716), '[Trade]  ·  [years in the trade]', font=font(32, 600), fill=L_MUTED, anchor='ls')
    d.text((M + 260, 764), '[One thing they like about the job]', font=font(32, 600), fill=L_MUTED, anchor='ls')
    for k, t in enumerate(['1  A photo on the job, with permission', '2  First name and years in the trade', '3  One line in their own words']):
        d.text((M + 40, 860 + k * 46), t, font=font(30, 600), fill=L_INK, anchor='ls')
    d.text((W - M - 40, 984), 'Illustrative template', font=font(24, 600), fill=L_MUTED, anchor='rs')
    closing(img, d, 'Book your 30 minute review', 'platsera.com/growth'); return img

# C. Restaurants P6, what happens in the review (Fri Dec 18)
def review_steps():
    img, d = canvas(); chip(d, 'FOR RESTAURANT OWNERS'); logo_tr(img)
    headline(d, [('A 30 minute review:', False), ('what to do first,', False), ('what to skip.', True)], y=330, size=84, step=104)
    rows = [('1', '30 minutes of your time'), ('2', 'We tell you what we would do first and what we would skip'), ('3', 'No deck. No pitch.')]
    y0 = 680
    for i, (n, t) in enumerate(rows):
        yy = y0 + i * 118
        d.ellipse([M, yy, M + 76, yy + 76], fill=L_INK); d.text((M + 38, yy + 40), n, font=font(40, 800), fill=L_BG, anchor='mm')
        f = font(34, 700); lines = wrap(t, f, W - 2 * M - 120); ty = yy + 44 - (len(lines) - 1) * 21
        for k, ln in enumerate(lines): d.text((M + 110, ty + k * 42), ln, font=f, fill=L_INK, anchor='lm')
    closing(img, d, 'Book your 30 minute review', 'platsera.com/growth'); return img

# D. LinkedIn promo (E1), re-rendered closing block
def li_gap():
    old.footer = new_footer
    return old.integration().convert('RGB')

if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('fb-holiday-ready-offer', holiday_ready), ('fb-trades-meet-crew', crew), ('fb-restaurant-review-steps', review_steps), ('li-integration-gap-v2', li_gap)]:
        fn().convert('RGB').save(f'{out}/{name}.png'); print(name)
