from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,subprocess,math,concurrent.futures,os
p=Path(__file__).resolve().parent
root=p.parent.parent
font='/System/Library/Fonts/Supplemental/Arial.ttf'
bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def run(args):
 r=subprocess.run([str(x) for x in args],capture_output=True,text=True)
 if r.returncode:raise RuntimeError(r.stderr[-4000:])
 return r.stdout
def duration(f):return float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def bundle(slug,runid):return root/'demos/results'/f'{slug}-demo-chromium-{runid}'
texts=json.load(open(p/'narration.json'));extras=json.load(open(p/'extras-narration.json'))
early=json.load(open(p/'early-timings.json'))
taildir=bundle('proof-and-showcase-one-sip-routes','coffee-routes-v1')
tail=json.load(open(taildir/'narration-timings.json'))
middle=json.load(open(p/'middle-timings.json'))
chapters=[]
def add(name,index,source,timings,texts,audio_prefix):
 start=timings[index]['timestamp']/1000+.05
 end=timings[index+1]['timestamp']/1000-.05 if index+1<len(timings) else duration(source)-.25
 chapters.append({'name':name,'source':str(source),'start':start,'span':max(.5,end-start),'text':texts[index], 'audio':str(p/'audio'/f'{audio_prefix}{index:02}.mp3')})
for i in range(7):add(f'full-{i:02}',i,p/'recording-early.webm',early,texts['tutorial'],'full-')
# Insert actual creation demonstrations before tracing.
for kind in ['mug']:
 d=bundle(f'proof-and-showcase-one-sip-{kind}',f'coffee-{kind}-v1');ts=json.load(open(d/'narration-timings.json'))
 for i in range(len(ts)):
  add(f'{kind}-{i}',i,d/'video.webm',ts,extras[kind],f'{kind}-');chapters[-1]['audio']=str(p/'audio'/f'{kind}-{i}.mp3')
for j in range(3):
 i=j+7;add(f'full-{i:02}',j,p/'recording-middle.webm',middle,texts['tutorial'][7:],'full-');chapters[-1]['audio']=str(p/'audio'/f'full-{i:02}.mp3')
for j in range(len(tail)):
 i=j+10;add(f'full-{i:02}',j,taildir/'video.webm',tail,texts['tutorial'][10:],'full-')
 chapters[-1]['audio']=str(p/'audio'/f'full-{i:02}.mp3')
 if i==10:
  d=bundle('proof-and-showcase-one-sip-view','coffee-view-v1');ts=json.load(open(d/'narration-timings.json'))
  for k in range(len(ts)):
   add(f'view-{k}',k,d/'video.webm',ts,extras['view'],'view-');chapters[-1]['audio']=str(p/'audio'/f'view-{k}.mp3')
clips=p/'clips';clips.mkdir(exist_ok=True)
def overlay_photo(title,filename):
 im=Image.new('RGBA',(1440,900),(0,0,0,0));d=ImageDraw.Draw(im)
 d.rectangle((0,0,435,900),fill='#44271e')
 d.text((38,100),'FOAMCUT',font=ImageFont.truetype(bold,31),fill='#ffb99e')
 d.text((38,152),'DRAFTING TOOLS',font=ImageFont.truetype(font,24),fill='#f7e1ce')
 for i,line in enumerate(title.split('\n')):d.text((38,280+70*i),line,font=ImageFont.truetype(bold,48),fill='#fff3df')
 d.text((38,680),'With love, from',font=ImageFont.truetype(font,25),fill='#f7e1ce')
 d.text((38,722),'Los Gatos',font=ImageFont.truetype(bold,34),fill='#fff3df')
 d.text((38,820),'foamcut.io',font=ImageFont.truetype(font,25),fill='#ffb99e')
 d.text((38,865),'Assembly concept',font=ImageFont.truetype(font,17),fill='#cdaea1')
 im.save(filename)
def render(c):
 audio=Path(c['audio']);audio=p/'audio/mug-1-pin.mp3' if c['name']=='mug-1' else p/'audio/full-12-revised.mp3' if c['name']=='full-12' else audio;spoken=duration(audio)
 target=math.ceil(max(min(c['span'],spoken+5),spoken+1)*25)/25
 out=clips/(c['name']+'.mp4')
 if c['name'] in ['full-00','full-19']:
  target=math.ceil((spoken+1.4)*25)/25
  overlay=p/(c['name']+'-title.png');overlay_photo('ONE SIP\nAT A TIME' if c['name']=='full-00' else 'CUT. PAINT.\nASSEMBLE.\nMAKE IT YOURS.',overlay)
  inputs=['-loop','1','-i',p/'cover.png','-i',overlay,'-i',audio]
  graph=f'[0:v]scale=1005:900:force_original_aspect_ratio=decrease,pad=1440:900:435+(1005-iw)/2:(900-ih)/2:color=0xe9cbb0,setsar=1,fps=25[photo];[photo][1:v]overlay=0:0,format=yuv420p[v];[2:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={target}[a]'
 else:
  factor=target/c['span'];inputs=['-ss',c['start'],'-t',c['span'],'-i',c['source'],'-i',audio]
  graph=f'[0:v]setpts=(PTS-STARTPTS)*{factor},fps=25,tpad=stop_mode=clone:stop_duration=1[base]'
  magnifiers={
   'full-01':[(10,285,345,90,690,180,500,320,1,target)],
   'full-05':[(1125,35,160,52,480,156,920,150,0,target*.55),(445,250,610,110,915,165,250,655,target*.75,target)],
   'mug-1':[(0,88,105,70,315,210,1090,135,target*.25,target*.85)],
   'full-12':[(530,635,300,110,750,275,650,490,target*.65,target)],
  }
  previous='base'
  for k,(x,y,w,h,sw,sh,ox,oy,a,b) in enumerate(magnifiers.get(c['name'],[])):
   graph+=f';[{previous}]split=2[main{k}][copy{k}];[copy{k}]crop={w}:{h}:{x}:{y},scale={sw}:{sh},pad=iw+8:ih+8:4:4:color=0xb78765[mag{k}];[main{k}][mag{k}]overlay={ox}:{oy}:enable=between(t\\,{a}\\,{b})[detail{k}]'
   previous=f'detail{k}'
  graph+=f';[{previous}]format=yuv420p[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={target}[a]'
 if os.environ.get('SIP_REUSE_CLIPS')=='1' and out.exists() and c['name'] not in ['full-05','full-12']:
  c.update(file=str(out),duration=target,speechDuration=spoken,audio=str(audio));return c
 run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex_threads','1','-filter_complex',graph,'-map','[v]','-map','[a]','-t',target,'-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',out])
 c.update(file=str(out),duration=target,speechDuration=spoken,audio=str(audio));print('Rendered',c['name'],target,flush=True);return c
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:chapters=list(pool.map(render,chapters))
listing=p/'full-concat.txt';listing.write_text(''.join(f"file '{c['file']}'\n" for c in chapters))
final=p/'one-sip-at-a-time-full-tutorial.mp4'
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',listing,'-c','copy','-movflags','+faststart',final])
t=0;script=['# One Sip at a Time — FoamCut Drafting Tools','','Voice: Talia – Warm Confident Narrator · ElevenLabs eleven_v4.','','The opening and closing images are assembly concepts. The app footage demonstrates drafting techniques and the included prepared outlines; the complete design is not drawn from scratch in real time.','']
for c in chapters:
 c['timelineStart']=t;script.extend([f"## {int(t)//60:02}:{int(t)%60:02} · {c['name']}",'',c['text'],'']);t+=c['duration']
(p/'script.md').write_text('\n'.join(script))
manifest={'title':'One Sip at a Time: Create a Cozy Foam Coffee Display','voiceId':'xt1AC3mKnyqJYvD3KK90','voiceModel':'eleven_v4','voiceSettings':{'stability':.5,'similarity_boost':.75},'published':False,'chapters':chapters,'duration':duration(final)}
(p/'edit.json').write_text(json.dumps(manifest,indent=2));print('Created',final,'duration',duration(final),flush=True)
