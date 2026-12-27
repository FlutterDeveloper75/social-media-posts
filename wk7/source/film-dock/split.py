import sys, json, os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools'))
os.environ['TEMPO']='1.06'; os.environ['NO_SFX']='1'
import narrate_el as N, soundfile as sf
take=sys.argv[1]; extra=float(sys.argv[2])
segs=N.split_aligned(N.load(take), take[:-4]+'.json')
lines=json.load(open(take[:-4]+'.json'))['lines']
FPS=30; t=0.05; caps=[]
for k,(s,txt) in enumerate(zip(segs,lines)):
    fn=f'v{k}.wav'; sf.write(fn,s.astype('float32'),N.SR); d=len(s)/N.SR
    caps.append({'i':k,'file':fn,'text':txt,'start':round(t,3),'end':round(t+d,3)}); t+=d+0.12
total=round((t-0.12+extra)*FPS)/FPS
json.dump({'caps':caps,'total':total},open('timeline.json','w'),indent=1)
for c in caps: print(c['start'],c['end'],c['text'])
print('total',total)
