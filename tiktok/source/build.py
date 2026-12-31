"""TikTok cuts T01 to T10: same story films, new first line that names the audience in the voice, headline and subtitle.
Usage: ROOT=repo BRAND_DIR=dir_with_logo-light.png WORK=dir python3 build.py prep|stills|render|mux t01 [...]"""
import os, sys, json, re, subprocess, shutil
ROOT = os.environ['ROOT']; BRAND = os.environ['BRAND_DIR']; WORK = os.environ['WORK']
AUD = ROOT + '/audio/elevenlabs/tiktok'
SRC = {'t01': ('wk6/source/film-s-reminder', 'hvac-new-year-reminder'), 't02': ('wk7/source/film-onedish', 'restaurant-one-dish-week'),
       't03': ('wk5/source/film-s-fbyoung', 'hvac-facebook-young'), 't04': ('wk6/source/film-r-threefixes', 'cafe-three-fixes'),
       't05': ('wk4/source/film-hvac-word-of-mouth', 'hvac-word-of-mouth'), 't06': ('wk5/source/film-r-special', 'special-before-lunch'),
       't07': ('wk7/source/film-nephew', 'hvac-nephew-page'), 't08': ('wk3/source/film-dec8', 'fresh-post-story'),
       't09': ('wk3/source/film-hvac-help', 'hvac-how-we-help'), 't10': (None, 'three-questions')}
R, V = 'Restaurant owners,', 'HVAC owners,'
HEAD = {'t01': (V, ['have your past', 'customers', 'forgotten you?'], 84, 270, 100), 't02': (R, ['nothing to post', 'this week?'], 88, 500, 108),
        't03': (V, ['think Facebook is', 'just for young', 'people?'], 80, 268, 98), 't04': (R, ['is your page turning', 'guests away?'], 82, 290, 102),
        't05': (V, ['a referral looks', 'you up.', 'Then what?'], 96, 330, 112), 't06': (R, ['are you posting your', 'special too late?'], 80, 330, 108),
        't07': (V, ['who posts when your', "nephew's at school?"], 80, 300, 108), 't08': (R, ['would a hungry', 'family pick', 'your page?'], 90, 330, 110),
        't09': (V, ['too busy to post?', 'Customers', 'still check.'], 92, 320, 108)}


def sub1(s, a, b, n=1):
    assert s.count(a) >= 1, a
    return s.replace(a, b, n)


def headline(k, fn='marker_line', center=False):
    who, lines, sz, y, st = HEAD[k]; o = []
    for i, tx in enumerate([who] + lines):
        x = f'(W - p.tw({tx!r}, {sz}, 800)) / 2' if center else '90'
        o.append(f'    {fn}(p, {x}, {y + i * st}, {tx!r}, {sz}, hl={i == 0})')
    return '\n'.join(o) + '\n'


def word(k, line, w):
    """Seconds from the start of a spoken line to a word in it."""
    d = json.load(open(f'{AUD}/{k}.json')); a = d['alignment']; pos = sum(len(x) + 1 for x in d['lines'][:line]); st = a['character_start_times_seconds']
    return round((st[pos + d['lines'][line].index(w)] - st[pos]) / 1.06, 2)


def fix_paths(s, d):
    s = s.replace('/home/claude/social-media-posts', ROOT)
    s = re.sub(r"lib\.BRAND = .*", f"lib.BRAND = {BRAND!r}", s)
    return re.sub(r"open\('(/home/claude/film[89]/)?timeline\.json'\)", f"open({d + '/timeline.json'!r})", s)


def prep(k):
    d = f'{WORK}/{k}'; os.makedirs(d, exist_ok=True)
    sp = fix_paths(open(f'{ROOT}/wk6/source/film-s-reminder/split.py').read(), d).replace("open('timeline.json','w')", f"open({d + '/timeline.json'!r},'w')")
    open(d + '/split.py', 'w').write(sp)
    mx = fix_paths(open(f'{ROOT}/wk6/source/film-s-reminder/mix.py').read(), d); open(d + '/mix.py', 'w').write(mx)
    subprocess.run([sys.executable, 'split.py', f'{AUD}/{k}.mp3', '1.4' if k == 't10' else '1.6'], cwd=d, check=True); subprocess.run([sys.executable, 'mix.py'], cwd=d, check=True)
    # The voice take spells it H-vac so it is said as a word; the screen keeps HVAC.
    tl = open(d + '/timeline.json').read().replace('H-vac', 'HVAC'); open(d + '/timeline.json', 'w').write(tl)
    if k == 't10': return
    src = ROOT + '/' + SRC[k][0]; s = open(src + '/film.py').read()
    if k in ('t01', 't02', 't03', 't04', 't06', 't07'):
        s = s.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')", repr(os.path.dirname(src)), 1)
        s = s.replace("load_timeline(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'timeline.json'))", "load_timeline('timeline.json')")
    s = fix_paths(s, d)
    m = re.search(r'def s[01]\(p, t.*?\n(?=\ndef |\n\n)', s, re.S) if k not in ('t08', 't05', 't09') else re.search(r'def s1\(p, t.*?\n\n', s, re.S)
    blk = m.group(0); new = blk
    fn = 'K.marker_line' if k == 't09' else 'marker_line'
    if k == 't02':
        a = blk.index("    s1_, s2_"); b = blk.index("    p.rect(0, 1360"); new = blk[:a] + headline(k, center=True) + blk[b:]
        for nm, line, w in (('MON', 2, 'Monday'), ('TUE', 2, 'Tuesday'), ('WED', 2, 'Wednesday'), ('THU', 3, 'Thursday'), ('FRI', 4, 'Friday')): pass
        s = sub1(s, 'MON, TUE, WED, THU, FRI = 3.29, 4.88, 6.35, 7.95, 10.26', f"MON, TUE, WED, THU, FRI = cs(2), cs(2) + {word(k, 2, 'Tuesday')}, cs(2) + {word(k, 2, 'Wednesday')}, cs(3), cs(4)")
        s = sub1(s, 'WEEK = 11.8', f"WEEK = cs(4) + {word(k, 4, 'One dish')}")
    elif k == 't07':
        new = re.sub(r"    big\(p, \[.*\n", lambda _: headline(k, center=True), blk, count=1)
        j = word(k, 4, 'One job')
        s = sub1(s, 'cs(4) + 1.75, 0.6', f'cs(4) + {j + .2:.2f}, 0.6'); s = sub1(s, 'cs(4) + 1.45', f'cs(4) + {j - .1:.2f}'); s = sub1(s, 'cs(4) + 2.5, 0.4', f'cs(4) + {j + .95:.2f}, 0.4')
    else:
        ls = blk.split('\n'); idx = [i for i, l in enumerate(ls) if fn + '(' in l]; assert idx and idx[-1] - idx[0] == len(idx) - 1, (k, idx)
        new = '\n'.join(ls[:idx[0]] + headline(k, fn).rstrip('\n').split('\n') + ls[idx[-1] + 1:])
    s = sub1(s, blk, new) if k != 't02' and k != 't07' else s.replace(blk, new, 1)
    assert HEAD[k][0] in s
    if k == 't04':
        s = sub1(s, 'cs(1) + 2.3, 0.3', f"cs(1) + {word(k, 1, 'Old')}, 0.3"); s = sub1(s, 'cs(1) + 3.45, 0.3', f"cs(1) + {word(k, 1, 'A dark')}, 0.3")
        s = sub1(s, 'cs(2) + 1.15, cs(2) + 2.2, cs(2) + 3.2', f"cs(2) + {word(k, 2, 'Right')}, cs(2) + {word(k, 2, 'A bright')}, cs(2) + {word(k, 2, 'Today')}")
    if k == 't09':
        s = sub1(s, "'December'", "'January'")
        kd = d + '/kit'; os.makedirs(kd, exist_ok=True)
        open(kd + '/film.py', 'w').write(fix_paths(open(ROOT + '/wk3/source/film-dec8/film.py').read(), d))
        s = s.replace("'/home/claude/film8'", repr(kd))
    s = re.sub(r"/tmp/(still|f8|f9)_\{tt\}\.png", d + '/still_{tt}.png', s)
    open(d + '/story.py', 'w').write(s)


def env(): return dict(os.environ, BRAND_DIR=BRAND, TEMPO='1.06', NO_SFX='1')


HTML = """<!doctype html><meta charset=utf-8><style>@font-face{font-family:Montserrat;src:url('file:///usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf');font-weight:100 900}
body{margin:0;background:#fff}#a{display:block}#l{position:absolute}</style><svg id=a xmlns="http://www.w3.org/2000/svg"></svg><img id=l src="file://BRANDDIR/logo-crop.png">
<script>const W=1080,H=1920;</script><script src="lib.js"></script><script src="items.js"></script><script>
const IT=ITEMS['f5-hook3'];const a=document.getElementById('a'),l=document.getElementById('l');a.setAttribute('width',W);a.setAttribute('height',H);
l.style.left=IT.logo.x+'px';l.style.top=IT.logo.y+'px';l.style.width=IT.logo.w+'px';window.setT=t=>{a.innerHTML=IT.draw(t)};
Promise.all([500,600,700,800].map(w=>document.fonts.load(w+' 40px Montserrat'))).then(()=>l.decode()).then(()=>{setT(0);window.READY=true});</script>"""


def t10(mode, times=()):
    from playwright.sync_api import sync_playwright
    d = f'{WORK}/t10'; js = open(ROOT + '/wk3/source/items.js').read()
    a = js.index("ITEMS['f5-hook3']"); b = js.index('function regularsHook3'); it = js[a:b]
    it = sub1(it, 'Is your marketing actually bringing in calls? Ask three questions.', 'HVAC owners, is your marketing bringing in calls? Ask three questions.')
    it = sub1(it, "${HL(90, 650, 'Is your marketing [[bringing in calls?]]', 900, { size: 104, lh: 1.12, sweep: 1 }).svg}",
              "${HL(90, 650, '[[HVAC owners,]]', 900, { size: 104, lh: 1.12, sweep: 1 }).svg}${HL(90, 772, 'is your marketing bringing in calls?', 860, { size: 104, lh: 1.12, sweep: 1 }).svg}")
    open(d + '/items.js', 'w').write('const ITEMS = {};\n' + it); shutil.copy(ROOT + '/wk3/source/lib.js', d + '/lib.js')
    from PIL import Image
    im = Image.open(BRAND + '/logo-light.png').convert('RGBA'); im.crop(im.getbbox()).save(BRAND + '/logo-crop.png')
    open(d + '/index.html', 'w').write(HTML.replace('BRANDDIR', BRAND))
    T = json.load(open(d + '/timeline.json')); old = [0.05, 3.0, 8.0, 13.0, 18.5, 22.8, 27.0]; new = [c['start'] for c in T['caps']] + [T['total']]
    kn = [(0, 0)] + list(zip(new, old))
    def tm(x):
        for (x0, y0), (x1, y1) in zip(kn, kn[1:]):
            if x <= x1: return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
        return kn[-1][1]
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox', '--allow-file-access-from-files']); pg = br.new_page(viewport={'width': 1080, 'height': 1920}); pg.on('pageerror', lambda e: print('ERR', e))
        pg.goto(f'file://{d}/index.html'); pg.wait_for_function('window.READY===true')
        if mode == 'stills':
            for x in times: pg.evaluate(f'setT({tm(float(x))})'); pg.screenshot(path=f'{d}/still_{x}.png')
            return
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', d + '/silent.mp4'], stdin=subprocess.PIPE)
        for i in range(round(T['total'] * 30)):
            pg.evaluate(f'setT({tm(i / 30)})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=93))
        ff.stdin.close(); ff.wait(); br.close()


def mux(k):
    d = f'{WORK}/{k}'; out = f'{WORK}/out/{k}-{SRC[k][1]}.mp4'; os.makedirs(WORK + '/out', exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', d + '/silent.mp4', '-i', d + '/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000',
                    '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-shortest', '-movflags', '+faststart', out], check=True); print('muxed', out, flush=True)


if __name__ == '__main__':
    mode = sys.argv[1]
    for k in sys.argv[2].split(','):
        if mode == 'prep': print('==', k); prep(k)
        elif mode == 'stills':
            t10('stills', sys.argv[3:]) if k == 't10' else subprocess.run([sys.executable, 'story.py', 'stills'] + sys.argv[3:], cwd=f'{WORK}/{k}', env=env(), check=True)
        elif mode == 'render':
            t10('render') if k == 't10' else subprocess.run([sys.executable, 'story.py', 'render', 'silent.mp4'], cwd=f'{WORK}/{k}', env=env(), check=True, stdout=subprocess.DEVNULL)
            mux(k)
