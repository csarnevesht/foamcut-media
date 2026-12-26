from pathlib import Path
import subprocess,json
p=Path(__file__).resolve().parent
cover=p/'rendered-cover.png'
def run(args):
 r=subprocess.run([str(x) for x in args],capture_output=True,text=True)
 if r.returncode:raise RuntimeError(r.stderr[-2500:])
run(['ffmpeg','-v','error','-y','-i',cover,'-frames:v','1','-q:v','2',p/'rendered-cover.jpg'])
for name,w,h,fps,span in [('full-tutorial',1440,900,25,19.56),('reel',1080,1920,30,6)]:
 src=p/f'one-sip-at-a-time-{name}.mp4';temp=p/f'{name}-cover-update.mp4';final=p/f'one-sip-at-a-time-{name}-rendered-cover.mp4'
 graph=f'[1:v]scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=0xe9cbb0,setsar=1,fps={fps},trim=duration={span},setpts=PTS-STARTPTS[cover];[0:v]trim=start={span},setpts=PTS-STARTPTS,fps={fps}[rest];[cover][rest]concat=n=2:v=1:a=0,format=yuv420p[v]'
 run(['ffmpeg','-v','error','-y','-i',src,'-loop','1','-i',cover,'-filter_complex_threads','1','-filter_complex',graph,'-map','[v]','-map','0:a:0','-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-c:a','copy','-movflags','+faststart',temp])
 run(['ffmpeg','-v','error','-y','-i',temp,'-i',p/'rendered-cover.jpg','-map','0:v:0','-map','0:a:0','-map','1:v:0','-c','copy','-disposition:v:1','attached_pic','-metadata:s:v:1','title=Cover','-movflags','+faststart',final])
 run(['ffmpeg','-v','error','-y','-i',final,'-frames:v','1',p/f'{name}-cover-preview.jpg'])
 run(['ffmpeg','-v','error','-i',final,'-map','0:v:0','-map','0:a:0','-f','null','-'])
 print('Updated',final,flush=True)
