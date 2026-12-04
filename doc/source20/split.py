import sys, json, os
sys.path.insert(0,'/home/claude/social-media-posts/tools')
os.environ.setdefault('TEMPO','1.06')
import narrate_el as N
import soundfile as sf
take='/home/claude/social-media-posts/audio/elevenlabs/doc/doc20.mp3'
segs=N.split_aligned(N.load(take), take[:-4]+'.json')
lines=json.load(open(take[:-4]+'.json'))['lines']
scenes=['s1','s2','s4','s7','s8']
out=[]
for k,(s,t) in enumerate(zip(segs,lines)):
    fn=f'v_{k}.wav'; sf.write(fn, s.astype('float32'), N.SR)
    out.append({'scene':scenes[k],'i':0,'file':fn,'text':t,'dur':round(len(s)/N.SR,3)})
    print(scenes[k], round(len(s)/N.SR,2), t)
json.dump(out,open('voice.json','w'),indent=1)
