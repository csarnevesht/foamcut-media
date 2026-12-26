from pathlib import Path
import subprocess,json
p=Path(__file__).resolve().parent;edit=json.load(open(p/'edit.json'));cs=edit['chapters']
ready=next(c['timelineStart'] for c in cs if c['name']=='cutting-ready')
advanced=next(c['timelineStart'] for c in cs if c['name']=='advanced-intro')
marks=[(0,ready,'Basic workflow - prepare, generate, download'),(ready,advanced,'Cutting files ready - you can stop here'),(advanced,edit['duration'],'Optional advanced - Assembled Preview')]
metadata=p/'chapters.ffmetadata';metadata.write_text(';FFMETADATA1\n'+''.join(f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(a*1000)}\nEND={round(b*1000)}\ntitle={title}\n' for a,b,title in marks))
source=p/'one-sip-at-a-time-full-tutorial-v12.mp4';target=p/'chaptered-full.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-i',str(source),'-f','ffmetadata','-i',str(metadata),'-map','0','-map_chapters','1','-map_metadata','0','-c','copy','-movflags','+faststart',str(target)],check=True)
target.replace(source)
print('Cutting complete',ready,'Optional advanced',advanced,flush=True)
