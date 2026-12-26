from pathlib import Path
import json, subprocess
p=Path(__file__).resolve().parent

def run(args):
 r=subprocess.run([str(x) for x in args],capture_output=True,text=True)
 if r.returncode:raise RuntimeError(r.stderr[-2000:])
cs={c['name']:c for c in json.load(open(p/'edit.json'))['chapters']}
parts=[]
for i,(name,start,length,target) in enumerate([('assembly-2',.15,.65,3),('assembly-3',.35,.6,4),('assembly-5',.65,.33,3)]):
 c=cs[name];span=c['duration']*length
 out=p/f'reel-native-{i}.mp4'
 crop=['385:760:1055:70','385:630:1055:200','680:600:360:160'][i]
 run(['ffmpeg','-v','error','-y','-ss',c['duration']*start,'-t',span,'-i',c['file'],'-vf',f'crop={crop},setpts=(PTS-STARTPTS)*{target/span},scale=1440:900:force_original_aspect_ratio=decrease,pad=1440:900:(ow-iw)/2:(oh-ih)/2:color=0xeee5d7,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=1','-an','-t',target,'-c:v','libx264','-preset','veryfast','-crf','19','-threads','2',out]);parts.append(out)
listing=p/'montage-concat.txt';listing.write_text(''.join(f"file '{f}'\n" for f in parts))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',listing,'-c','copy',p/'reel-assembly-montage.mp4'])
lesson=p/'lesson-concat.txt';lesson.write_text(''.join(f"file '{c['file']}'\n" for c in cs.values() if c['name']=='advanced-intro' or c['name'].startswith('assembly-')))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lesson,'-c','copy','-movflags','+faststart',p/'assembled-preview-lesson.mp4'])
