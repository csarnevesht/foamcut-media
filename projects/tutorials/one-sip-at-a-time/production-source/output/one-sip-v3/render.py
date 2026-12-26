from pathlib import Path
import json,subprocess,math,re,concurrent.futures,os
p=Path(__file__).resolve().parent;root=p.parent.parent;old=p.parent/'one-sip-video';v2=p.parent/'one-sip-v2';clips=p/'clips';clips.mkdir(exist_ok=True)
def run(args):
 r=subprocess.run([str(x) for x in args],capture_output=True,text=True)
 if r.returncode:raise RuntimeError(r.stderr[-3000:])
 return r.stdout
def dur(f):return float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
prior=json.load(open(v2/'edit.json'));by={c['name']:c for c in prior['chapters']};narration=json.load(open(p/'narration.json'));chapters=[]
for c in prior['chapters']:
 if c['name']=='fit-0':break
 c=dict(c);c['reused']=True
 if c['name']=='intro':c.update(reused=False,photo=True,image=str(p/'rendered-cover.png'))
 chapters.append(c)
def batch(prefix,slug,runid,count):
 d=root/'demos/results'/f'proof-and-showcase-one-sip-moment-{slug}-demo-chromium-{runid}';ts=json.load(open(d/'narration-timings.json'));source=d/'video.webm';src=(root/f'demos/promo-files/proof-and-showcase-one-sip-moment-{slug}.demo.txt').read_text();titles=re.findall(r'Subtitle 100ms "([^"]+)"',src)
 for i in range(count):
  name=f'{prefix}-{i}';previous=by[name];start=ts[i]['timestamp']/1000+.03;end=ts[i+1]['timestamp']/1000-.03 if i+1<len(ts) else dur(source)-.2
  audio=str(p/'audio'/f'{name}.mp3') if name in narration else previous['audio'];text=narration.get(name,previous['text'])
  chapters.append(dict(name=name,source=str(source),start=start,span=max(.5,end-start),audio=audio,text=text,title=titles[i]))
batch('fit','fitted','moment-fit-v1',10)
if os.environ.get('SIP_ORG'):
 batch('organize','organize','moment-organize-v1',8)
if not os.environ.get('SIP_EARLY'):
 batch('organize','organize','moment-organize-v1',8)
 batch('route','exports','moment-exports-v1',7)
 chapters.append(dict(name='finish',photo=True,image=str(p/'rendered-cover.png'),audio=str(p/'audio/finish.mp3'),text=narration['finish'],title='Enjoy the Moment · Cut, paint, and assemble'))
def render(c):
 if c.get('reused'):return c
 spoken=dur(c['audio']);target=math.ceil((spoken+1.25 if c.get('photo') else max(c['span'] if c['name'] in ['fit-3','fit-4','fit-7','fit-8'] else min(c['span'],spoken+5),spoken+1))*25)/25
 out=clips/(c['name']+'.mp4');c.update(file=str(out),duration=target,speechDuration=spoken)
 if out.exists() and out.stat().st_mtime>Path(c['audio']).stat().st_mtime:return c
 if c.get('photo'):
  inputs=['-loop','1','-i',c.get('image',old/'rendered-cover.png'),'-i',c['audio']]
  graph=f'[0:v]scale=1440:900:force_original_aspect_ratio=decrease,pad=1440:900:(ow-iw)/2:(oh-ih)/2:color=0xe9cbb0,setsar=1,fps=25,format=yuv420p[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={target}[a]'
  if c['name']=='shape-actions':
   graph=graph.replace('format=yuv420p[v]', 'format=yuv420p[photo];[photo]split=3[main][actions][toggle];[actions]crop=600:45:450:315,scale=900:68[a1];[toggle]crop=160:52:1125:35,scale=480:156[a2];[main][a1]overlay=270:680[b1];[b1][a2]overlay=915:150[v]')
 else:
  inputs=['-ss',c['start'],'-t',c['span'],'-i',c['source'],'-i',c['audio']]
  graph=f'[0:v]setpts=(PTS-STARTPTS)*{target/c["span"]},fps=25,tpad=stop_mode=clone:stop_duration=1[base]';last='base'
  mags=[]
  if c['name'] in ['fit-3','fit-4','fit-7','fit-8']:mags=[(0,88,105,70,315,210,1080,125,0,min(target,10))]
  if c['name']=='base-0':mags=[(1125,35,160,52,480,156,915,150,target*.72,target*.85),(450,315,600,45,900,68,270,680,target*.9,target)]
  if c['name'] in ['organize-0','organize-1']:mags=[(1344,125,40,95,120,285,1170,230,0,target)]
  for k,(x,y,w,h,sw,sh,ox,oy,a,b) in enumerate(mags):
   graph+=f';[{last}]split=2[main{k}][copy{k}];[copy{k}]crop={w}:{h}:{x}:{y},scale={sw}:{sh},pad=iw+8:ih+8:4:4:color=0xb78765[mag{k}];[main{k}][mag{k}]overlay={ox}:{oy}:enable=between(t\\,{a}\\,{b})[detail{k}]';last=f'detail{k}'
  graph+=f';[{last}]format=yuv420p[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={target}[a]'
 run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex_threads','1','-filter_complex',graph,'-map','[v]','-map','[a]','-t',target,'-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',out]);print('Rendered',c['name'],target,flush=True);return c
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:chapters=list(pool.map(render,chapters))
if os.environ.get('SIP_EARLY'):exit()
for c in chapters:c['duration']=dur(c['file'])
listing=p/'concat.txt';listing.write_text(''.join(f"file '{c['file']}'\n" for c in chapters));visual=p/'full-visual.mp4'
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',listing,'-c','copy',visual]);final=p/'one-sip-at-a-time-full-tutorial-v3.mp4'
run(['ffmpeg','-v','error','-y','-i',visual,'-i',p/'rendered-cover.jpg','-map','0:v:0','-map','0:a:0','-map','1:v:0','-c','copy','-disposition:v:1','attached_pic','-movflags','+faststart',final])
t=0;script=['# One Sip at a Time — Enjoy the Moment — Drafting Tools','','Talia – Warm Confident Narrator. Revised preview; not posted.','','The base is drawn and refined in the app and retained unchanged in the assembly. The remaining prepared outlines illustrate fitting, grouping and output; the tutorial does not draw every outline from scratch. The approved Enjoy the Moment rendering is the cover and assembly concept. The design has one large red heart and no small heart.',''];srt=[];counter=1
def stamp(t):
 m=round(t*1000);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}'
for c in chapters:
 c['timelineStart']=t;script.extend([f'## {int(t)//60:02}:{int(t)%60:02} · {c["title"]}','',c['text'],'']);words=c['text'].split()
 for i in range(0,len(words),12):
  a=t+c['speechDuration']*i/len(words);b=t+c['speechDuration']*min(i+12,len(words))/len(words);srt.extend([str(counter),f'{stamp(a)} --> {stamp(b)}',' '.join(words[i:i+12]),'']);counter+=1
 t+=c['duration']
(p/'script.md').write_text('\n'.join(script));(p/'one-sip-at-a-time-full-tutorial-v3.srt').write_text('\n'.join(srt));(p/'edit.json').write_text(json.dumps(dict(chapters=chapters,duration=dur(final),published=False),indent=2));print(final,dur(final),flush=True)
