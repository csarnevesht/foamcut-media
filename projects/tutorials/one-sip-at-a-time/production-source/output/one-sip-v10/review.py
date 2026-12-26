from pathlib import Path
from PIL import Image,ImageDraw
import subprocess,json
p=Path(__file__).resolve().parent
files=['one-sip-at-a-time-full-tutorial-v10.mp4','one-sip-at-a-time-reel-v10.mp4'];report={}
def run(a):
 r=subprocess.run([str(x)for x in a],capture_output=True,text=True)
 if r.returncode:raise RuntimeError(r.stderr[-2500:])
 return r
for name in files:
 f=p/name;meta=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f]).stdout);r=run(['ffmpeg','-v','error','-i',f,'-map','0:v:0','-map','0:a:0','-f','null','-']);assert not r.stderr.strip(),r.stderr
 b=run(['ffmpeg','-hide_banner','-i',f,'-t','8','-vf','blackdetect=d=0.1:pix_th=0.10:pic_th=0.98','-an','-f','null','-']).stderr;assert 'black_start:' not in b,b
 report[name]={'duration':float(meta['format']['duration']),'bytes':f.stat().st_size,'decoded':True,'noBlackOpening':True,'streams':[{k:s[k]for k in ['codec_name','width','height','sample_rate']if k in s}for s in meta['streams']]}
 run(['ffmpeg','-v','error','-y','-i',f,'-map','0:v:0','-frames:v','1',p/(name+'.first.jpg')])
edit=json.load(open(p/'edit.json'));cs=edit['chapters'];selected=[c for c in cs if c['name'] in ['intro','shape-actions','smooth-2','fit-3','fit-4','fit-8','organize-3','organize-7','route-0','route-1','route-4','finish']];sheet=Image.new('RGB',(1080,225*len(selected)//3+90),'#eee3d6');d=ImageDraw.Draw(sheet)
for i,c in enumerate(selected):
 t=c['timelineStart']+c['duration']*.65;frame=p/f'review-{i}.jpg';run(['ffmpeg','-v','error','-y','-ss',t,'-i',p/files[0],'-map','0:v:0','-frames:v','1',frame]);im=Image.open(frame);im.thumbnail((350,210));x=(i%3)*360;y=(i//3)*225;sheet.paste(im,(x,y));d.text((x+3,y+210),f'{int(t)//60}:{int(t)%60:02} {c["name"]}',fill='black')
sheet.save(p/'review-contact-sheet.jpg');(p/'verification.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
