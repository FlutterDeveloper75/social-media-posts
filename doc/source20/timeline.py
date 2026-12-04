import json
FPS = 30
v = json.load(open('voice.json'))
LEAD = {'s1': 0.05}; TAIL = {'s8': 1.5}
scenes, caps, t = [], [], 0.0
for o in v:
    sid = o['scene']; start = t; c = t + LEAD.get(sid, 0.08)
    caps.append({'scene': sid, 'file': o['file'], 'text': o['text'], 'start': round(c, 3), 'end': round(c + o['dur'], 3)})
    end = c + o['dur'] + TAIL.get(sid, 0.0)
    nfr = round((end - start) * FPS); end = start + nfr / FPS
    scenes.append({'id': sid, 'start': round(start, 4), 'dur': round(nfr / FPS, 4), 'frames': nfr})
    t = end
json.dump({'scenes': scenes, 'caps': caps, 'total': round(t, 3)}, open('timeline.json', 'w'), indent=1)
for s in scenes: print(s)
print('total', round(t, 2))
