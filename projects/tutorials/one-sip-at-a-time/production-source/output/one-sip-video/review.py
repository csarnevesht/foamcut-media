from pathlib import Path
from PIL import Image,ImageDraw
import json,subprocess
p=Path(__file__).resolve().parent
edit=json.load(open(p/'edit.json'))
selected=['full-00','full-01','full-03','full-05','full-06','mug-0','mug-1','mug-2','full-07','full-08','full-09','full-10','view-1','full-12','full-13','full-14','full-16','full-18','full-19']
canvas=Image.new('RGB',(1440,5*250),'#d9c6b3');draw=ImageDraw.Draw(canvas)
for n,name in enumerate(selected):
 c=next(c for c in edit['chapters']if c['name']==name);t=c['duration']*(.8 if name in ['full-01','full-05','full-12']else .5)
 f=p/f'review-{name}.jpg';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',c['file'],'-frames:v','1',str(f)],check=True)
 im=Image.open(f);im.thumbnail((360,225));x=(n%4)*360;y=(n//4)*250;canvas.paste(im,(x,y));draw.text((x+6,y+229),name,fill='black')
canvas.save(p/'full-review.jpg')
reel=p/'one-sip-at-a-time-reel.mp4';canvas=Image.new('RGB',(1080,960),'#44271e')
for n,t in enumerate([1,7.5,10.5,13.5,17,21,27,30]):
 f=p/f'reel-review-{n}.jpg';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(reel),'-frames:v','1','-vf','scale=270:480',str(f)],check=True);canvas.paste(Image.open(f),((n%4)*270,(n//4)*480))
canvas.save(p/'reel-review.jpg')
print('Created full and reel visual review sheets.')
