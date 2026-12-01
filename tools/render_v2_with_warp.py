import sys, os, subprocess, shutil
from playwright.sync_api import sync_playwright

BASE = '/home/claude/v2'
OUT = f'{BASE}/out'
FR = '/tmp/v2frames'
FPS = 30


def open_page(p, id_):
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--disable-gpu'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.on('pageerror', lambda e: print('PAGE ERROR', id_, e))
    pg.goto(f'file://{BASE}/index.html#{id_}')
    pg.wait_for_function('window.READY===true', timeout=15000)
    info = pg.evaluate('({w:IT.w,h:IT.h,dur:IT.dur})')
    pg.set_viewport_size({'width': info['w'], 'height': info['h']})
    return b, pg, info


def stills(id_, times):
    with sync_playwright() as p:
        b, pg, info = open_page(p, id_)
        for t in times:
            pg.evaluate(f'setT({t})')
            pg.screenshot(path=f'/tmp/{id_}_{t}.png')
            print('saved', f'/tmp/{id_}_{t}.png')
        b.close()


def render(id_, warp=None, out_name=None):
    import json as _j
    W_ = _j.load(open(warp)) if warp else None
    def tmap(x):
        if not W_: return x
        ks = W_['knots']
        for (x0, y0), (x1, y1) in zip(ks, ks[1:]):
            if x <= x1: return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
        return ks[-1][1]
    out_name = out_name or id_
    with sync_playwright() as p:
        b, pg, info = open_page(p, id_)
        if W_: info['dur'] = W_['total']
        if info['dur'] == 0:
            pg.evaluate('setT(0)')
            pg.screenshot(path=f'{OUT}/{id_}.png')
            b.close()
            print('image', id_)
            return
        d = f'{FR}/{id_}'
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
        n = int(info['dur'] * FPS)
        for i in range(n):
            pg.evaluate(f'setT({tmap(i / FPS)})')
            pg.screenshot(path=f'{d}/{i:05d}.jpg', type='jpeg', quality=92)
        b.close()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{d}/%05d.jpg',
                    '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-movflags', '+faststart', f'{OUT}/{out_name}.mp4'], check=True)
    print('video', id_)


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        stills(sys.argv[2], [float(x) for x in sys.argv[3].split(',')])
    elif sys.argv[1] == 'warp':
        render(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        for i in sys.argv[1:]:
            render(i)
