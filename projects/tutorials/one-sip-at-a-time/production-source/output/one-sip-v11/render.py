from pathlib import Path
import json, subprocess, math, concurrent.futures, re
from datetime import datetime
p=Path(__file__).resolve().parent; root=p.parent.parent

def run(args):
 r=subprocess.run([str(x) for x in args],capture_output=True,text=True)
 if r.returncode: raise RuntimeError(r.stderr[-3000:])
 return r.stdout

def dur(f): return float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
record=root/'demos/results/proof-and-showcase-one-sip-assembled-preview-demo-chromium-assembly-v11d'
ts=json.load(open(record/'narration-timings.json')); lines=json.load(open(p/'narration.json')); source=record/'video.webm'
titles=['Choose the letters · Keep their openings','Generate Path is for cutting · Reopen Panels','Make the lettering separate pieces','Raise the letters · 0.25 thick, front position 0.75','Save the assembly with the project','Native Assembled Preview · Inspect the raised lettering']
new=[]
marks={}
for line in (record/'step-log.txt').read_text().splitlines():
 m=re.search(r'\[(.*?)\] START (\d+):',line)
 if m:marks[int(m[2])]=datetime.fromisoformat(m[1].replace('Z','+00:00'))
pre_roll=(marks[9]-marks[5]).total_seconds()+.14
for i,t in enumerate(ts):
 start=max(0,t['timestamp']/1000-pre_roll-.15) if i==0 else t['timestamp']/1000+.03
 end=ts[i+1]['timestamp']/1000-.03 if i+1<len(ts) else dur(source)-.2
 new.append(dict(name=f'assembly-{i}',source=str(source),start=start,span=end-start,text=lines[i],title=titles[i],audio=str(p/'audio'/f'assembly-{i}.mp3')))

def render(c):
 spoken=dur(c['audio']); target=math.ceil((spoken+1.5)*25)/25
 out=p/'clips'/(c['name']+'.mp4');c.update(file=str(out),duration=target,speechDuration=spoken)
 graph=f'[0:v]setpts=(PTS-STARTPTS)*{target/c["span"]},fps=25,tpad=stop_mode=clone:stop_duration=1,format=yuv420p[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={target}[a]'
 run(['ffmpeg','-v','error','-y','-ss',c['start'],'-t',c['span'],'-i',source,'-i',c['audio'],'-filter_complex_threads','1','-filter_complex',graph,'-map','[v]','-map','[a]','-t',target,'-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',out])
 print('Rendered',c['name'],target,flush=True);return c
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:new=list(pool.map(render,new))
previous=json.load(open(p.parent/'one-sip-v10/edit.json'))['chapters'];chapters=[]
for c in previous:
 if c['name']=='native-3d':chapters.extend(new)
 else:chapters.append(dict(c,reused=True))
listing=p/'concat.txt';listing.write_text(''.join(f"file '{c['file']}'\n" for c in chapters))
visual=p/'full-visual.mp4';run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',listing,'-c','copy',visual])
final=p/'one-sip-at-a-time-full-tutorial-v11.mp4'
run(['ffmpeg','-v','error','-y','-i',visual,'-i',p/'rendered-cover.jpg','-map','0:v:0','-map','0:a:0','-map','1:v:0','-c','copy','-disposition:v:1','attached_pic','-movflags','+faststart',final])
t=0;script=['# One Sip at a Time — Enjoy the Moment — Drafting Tools','','Talia – Warm Confident Narrator. Revised native Assembled Preview lesson. Preview only; not posted.','','All preceding drawing, fitting, pin, hotkey, Connect Auto, selection, zoom and export lessons are preserved. The approved rendered cover is unchanged. In the new lesson the other colored parts are already configured; the letter assembly settings are created on camera. Assembly settings leave the cutting geometry and G-code unchanged.',''];srt=[];counter=1

def stamp(t):
 m=round(t*1000);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}'
for c in chapters:
 c['duration']=dur(c['file']);c['timelineStart']=t
 script.extend([f'## {int(t)//60:02}:{int(t)%60:02} · {c["title"]}','',c['text'],''])
 words=c['text'].split()
 for i in range(0,len(words),12):
  a=t+c['speechDuration']*i/len(words);b=t+c['speechDuration']*min(i+12,len(words))/len(words)
  srt.extend([str(counter),f'{stamp(a)} --> {stamp(b)}',' '.join(words[i:i+12]),'']);counter+=1
 t+=c['duration']
(p/'script.md').write_text('\n'.join(script));(p/'one-sip-at-a-time-full-tutorial-v11.srt').write_text('\n'.join(srt))
(p/'edit.json').write_text(json.dumps(dict(chapters=chapters,duration=dur(final),published=False),indent=2))
print('Full tutorial',dur(final),flush=True)
