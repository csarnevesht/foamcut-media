from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent
cover=p/'rendered-cover.png'
def run(args):
 r=subprocess.run([str(x)for x in args],capture_output=True,text=True)
 if r.returncode:raise RuntimeError(r.stderr[-2000:])
for name,w,h,fps,span in [('full-tutorial',1440,900,25,19.56),('reel',1080,1920,30,6)]:
 intro=p/f'{name}-rendered-intro.mp4'
 vf=f'scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=0xe9cbb0,setsar=1,fps={fps},format=yuv420p'
 args=['ffmpeg','-v','error','-y','-loop','1','-i',cover]
 if name=='full-tutorial':args+=['-i',p/'clips/full-00.mp4','-map','0:v:0','-map','1:a:0','-c:a','copy']
 else:args+=['-map','0:v:0','-an']
 run(args+['-t',span,'-vf',vf,'-c:v','libx264','-preset','veryfast','-crf','19','-threads','2',intro])
 original=p/('full-concat.txt' if name=='full-tutorial' else 'reel-concat.txt')
 lines=original.read_text().splitlines();lines[0]=f"file '{intro}'"
 listing=p/f'{name}-rendered-concat.txt';listing.write_text('\n'.join(lines)+'\n')
 visual=p/f'{name}-rendered-visual.mp4'
 run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',listing,'-c','copy',visual])
 final=p/f'one-sip-at-a-time-{name}-rendered-cover.mp4'
 args=['ffmpeg','-v','error','-y','-i',visual]
 if name=='reel':
  args+=['-i',p/'one-sip-at-a-time-reel.mp4','-i',p/'rendered-cover.jpg','-map','0:v:0','-map','1:a:0','-map','2:v:0']
 else:args+=['-i',p/'rendered-cover.jpg','-map','0:v:0','-map','0:a:0','-map','1:v:0']
 run(args+['-c','copy','-disposition:v:1','attached_pic','-metadata:s:v:1','title=Cover','-movflags','+faststart',final])
 run(['ffmpeg','-v','error','-y','-i',final,'-map','0:v:0','-frames:v','1',p/f'{name}-cover-preview.jpg'])
 run(['ffmpeg','-v','error','-i',final,'-map','0:v:0','-map','0:a:0','-f','null','-'])
 print('Updated',final,flush=True)
