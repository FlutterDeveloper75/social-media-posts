"""One page guide: 30 post ideas for January (restaurants). Letter size at 200 dpi, saved as PDF. Run: BRAND_DIR=<logo dir> python3 guide_january.py <out.pdf>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'wk2', 'source'))
import lib
lib.BRAND = os.environ.get('BRAND_DIR')
from lib import *
from PIL import Image, ImageDraw
W, H, M = 1700, 2200, 110
SECTIONS = [
 ('Dishes', ['The dish people order most, shot from above.', 'A new year special, written the way you say it at the counter.', 'One ingredient, up close.', 'A soup or comfort dish for a cold night.', 'The first plate out of the kitchen today.', 'A regular\'s favorite dish, with their okay.']),
 ('People', ['Meet the cook: first name, years in the kitchen, the dish they love to make.', 'Meet a server and what they recommend.', 'Your opening routine in 10 seconds of video.', 'The person who has been with you longest.', 'A thank you to the crew after a busy night.', 'The owner in the kitchen, not posed.']),
 ('Regulars', ['A regular\'s usual order (ask first).', 'A post on your slowest night naming what is cooking.', 'Your January hours, pinned to the top.', 'A thank you for the holidays with your hours.', 'A weeknight special, posted before lunch.', 'One small reason to come in this week.']),
 ('Behind the kitchen', ['Morning prep: chopping, stirring, labeling.', 'How a signature dish is made, in three photos.', 'The delivery that just arrived.', 'A handwritten recipe card, without the real recipe.', 'A clean kitchen at closing time.', 'The sound of a busy line, 10 seconds.']),
 ('Questions and replies', ['Answer the question guests ask most: parking, patio, party size.', 'Say whether you take a party of twelve.', 'Ask: what should we cook next? Give two options.', 'Ask: soup or sandwich?', 'Reply to a comment with a photo.', 'Ask regulars to name their favorite seat.']),
]
img = Image.new('RGB', (W, H), L_BG); d = ImageDraw.Draw(img)
lg = logo(300, 'light'); img.paste(lg, (W - M - lg.width, M - 10), lg)
d.text((M, M + 70), 'FOR RESTAURANT OWNERS', font=font(30, 800), fill=L_MUTED, anchor='ls')
f = font(104, 800); t1, t2 = '30 post ideas', 'for January.'
d.text((M, M + 190), t1, font=f, fill=L_INK, anchor='ls')
w2 = f.getlength(t2); d.rectangle([M - 14, M + 218, M + w2 + 14, M + 330], fill=AMBER); d.text((M, M + 310), t2, font=f, fill=L_INK, anchor='ls')
for k, ln in enumerate(wrap('Pick one a week or one a day, in any order. Shoot it on your phone. Name your neighborhood or suburb in the caption.', font(32, 600), W - 2 * M)): d.text((M, M + 400 + k * 42), ln, font=font(32, 600), fill=L_MUTED, anchor='ls')
colw = (W - 2 * M - 90) // 2
cols = [[0, 1, 2], [3, 4]]
n = 0; y_end = [0, 0]
for ci, secs in enumerate(cols):
    x = M + ci * (colw + 90); y = 610
    for si in secs:
        name, items = SECTIONS[si]
        d.text((x, y), name.upper(), font=font(30, 800), fill=L_INK, anchor='ls')
        d.line([x, y + 18, x + colw, y + 18], fill=AMBER, width=8); y += 58
        for it in items:
            n += 1
            d.ellipse([x, y - 27, x + 50, y + 23], fill=L_INK); d.text((x + 25, y - 2), str(n), font=font(22, 800), fill=L_BG, anchor='mm')
            ft = font(26, 600); lines = wrap(it, ft, colw - 84)
            for k, ln in enumerate(lines): d.text((x + 76, y + k * 31), ln, font=ft, fill=L_INK, anchor='lm')
            y += 31 * len(lines) + 16
        y += 22
    y_end[ci] = y
# closing box in right column
bx = M + (colw + 90); by = y_end[1] + 10
d.rounded_rectangle([bx, by, bx + colw, by + 400], radius=30, fill=L_ALT, outline=L_LINE, width=3)
d.text((bx + 36, by + 64), 'One rule that helps', font=font(32, 800), fill=L_INK, anchor='ls')
for k, ln in enumerate(wrap('Reply to every comment the same day, even with one word.', font(29, 600), colw - 72)): d.text((bx + 36, by + 112 + k * 38), ln, font=font(29, 600), fill=L_INK, anchor='ls')
d.text((bx + 36, by + 232), 'Want a second pair of eyes?', font=font(32, 800), fill=L_INK, anchor='ls')
for k, ln in enumerate(wrap("Send us your page. We'll send back 3 fixes within 48 hours.", font(29, 600), colw - 72)): d.text((bx + 36, by + 280 + k * 38), ln, font=font(29, 600), fill=L_INK, anchor='ls')
d.text((M, H - 80), 'Platsera  ·  platsera.com/growth', font=font(28, 700), fill=L_MUTED, anchor='ls')
print('items', n, 'y_end', y_end)
img.save(sys.argv[1], 'PDF', resolution=200.0)
img.save(sys.argv[1].replace('.pdf', '-preview.png'))
