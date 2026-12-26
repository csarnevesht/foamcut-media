from pathlib import Path
import json, subprocess
p=Path(__file__).resolve().parent

def run(args):
 r=subprocess.run([str(x) for x in args],capture_output=True,text=True)
 if r.returncode:raise RuntimeError(r.stderr[-2500:])
 return r.stdout

def dur(f):return float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
prior=json.load(open(p.parent/'one-sip-v12/edit.json'));by={c['name']:c for c in prior['chapters']}
full=dict(by['assembly-5']);full['start']=dur(full['source'])-15;full['span']=14.8;full['file']=str(p/'clips/assembly-5.mp4')
full['title']='Full Screen · See the whole assembled display after Apply'
graph=f'[0:v]setpts=(PTS-STARTPTS)*{full["duration"]/full["span"]},fps=25,tpad=stop_mode=clone:stop_duration=1,format=yuv420p[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={full["duration"]}[a]'
run(['ffmpeg','-v','error','-y','-ss',full['start'],'-t',full['span'],'-i',full['source'],'-i',full['audio'],'-filter_complex_threads','1','-filter_complex',graph,'-map','[v]','-map','[a]','-t',full['duration'],'-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',full['file']])
beauty=p/'clips/assembly-beauty.mp4'
run(['ffmpeg','-v','error','-y','-ss',full['duration']-5,'-i',full['file'],'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-map','0:v:0','-map','1:a:0','-t',5,'-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',beauty])
chapters=[dict(c,reused=True) for c in prior['chapters'] if c['name'] not in ['assembly-4','assembly-5']]
chapters.extend([full,dict(by['assembly-4'],title='Close Full Screen · Save the project'),dict(name='assembly-beauty',title='Full Screen · Finished assembled display',text='',speechDuration=0,file=str(beauty),duration=dur(beauty))])
listing=p/'concat.txt';listing.write_text(''.join(f"file '{c['file']}'\n" for c in chapters));visual=p/'full-visual.mp4'
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',listing,'-c','copy',visual]);final=p/'one-sip-at-a-time-full-tutorial-v13.mp4'
run(['ffmpeg','-v','error','-y','-i',visual,'-i',p/'rendered-cover.jpg','-map','0:v:0','-map','0:a:0','-map','1:v:0','-c','copy','-disposition:v:1','attached_pic','-movflags','+faststart',final])
script=['# One Sip at a Time — Enjoy the Moment — Drafting Tools','','Talia – Warm Confident Narrator. Same approved cover. Preview only; not posted.','','The basic cutting workflow and its stopping point are unchanged. Assembled Preview remains the final optional advanced section. Immediately after Apply, the film switches to footage of the actual native Full Screen preview, with the whole display visible. Then close Full Screen to save the project. The ending holds a clean fullscreen view for five seconds. No cutting geometry or machine files are changed.',''];srt=[];counter=1;t=0

def stamp(t):
 m=round(t*1000);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}'
for c in chapters:
 c['duration']=dur(c['file']);c['timelineStart']=t
 script.extend([f'## {int(t)//60:02}:{int(t)%60:02} · {c["title"]}','',c['text'] or '[Silent fullscreen view.]',''])
 words=c['text'].split()
 for i in range(0,len(words),12):
  a=t+c['speechDuration']*i/len(words);b=t+c['speechDuration']*min(i+12,len(words))/len(words)
  srt.extend([str(counter),f'{stamp(a)} --> {stamp(b)}',' '.join(words[i:i+12]),'']);counter+=1
 t+=c['duration']
(p/'script.md').write_text('\n'.join(script));(p/'one-sip-at-a-time-full-tutorial-v13.srt').write_text('\n'.join(srt));(p/'edit.json').write_text(json.dumps(dict(chapters=chapters,duration=dur(final),published=False),indent=2));print('Full',dur(final),'Fullscreen begins',full['timelineStart'],flush=True)
