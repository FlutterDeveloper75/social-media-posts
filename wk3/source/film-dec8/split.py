import sys, json, os
sys.path.insert(0,'/home/claude/social-media-posts/tools')
import narrate_el as N, soundfile as sf
take='/home/claude/social-media-posts/audio/elevenlabs/wk3/fresh-post.mp3'
segs=N.split_aligned(N.load(take), take[:-4]+'.json')
lines=json.load(open(take[:-4]+'.json'))['lines']
FPS=30; t=0.05; caps=[]
for k,(s,txt) in enumerate(zip(segs,lines)):
    fn=f'v{k}.wav'; sf.write(fn,s.astype('float32'),N.SR); d=len(s)/N.SR
    caps.append({'i':k,'file':fn,'text':txt,'start':round(t,3),'end':round(t+d,3)}); t+=d+0.04
total=round((t-0.04+1.7)*FPS)/FPS
json.dump({'caps':caps,'total':total},open('timeline.json','w'),indent=1)
for c in caps: print(c['start'],c['end'],c['text'])
print('total',total)
