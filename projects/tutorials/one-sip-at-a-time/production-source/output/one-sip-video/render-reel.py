from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,subprocess
p=Path(__file__).resolve().parent
font='/System/Library/Fonts/Supplemental/Arial.ttf';bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def run(args):
 r=subprocess.run([str(x)for x in args],capture_output=True,text=True)
 if r.returncode:raise RuntimeError(r.stderr[-3000:])
 return r.stdout
chapters=json.load(open(p/'edit.json'))['chapters'];by={c['name']:c for c in chapters}
scenes=[
 ('hook',6,'photo',0,1,None,'COFFEE.\nWITH HEART.','Meet One Sip at a Time.'),
 ('curves',3,'mug-0',3,12,(250,100,1080,680),'SHAPE THE COZY.','Smooth curves with B-spline.'),
 ('heart',3,'full-07',.76,.23,(170,100,1180,680),'ADD A LITTLE LOVE.','Quick Trace turns a heart into an outline.'),
 ('text',3,'full-08',.78,.2,(160,100,1190,680),'MAKE IT PERSONAL.','Your words. Your hometown.'),
 ('generate',4,'full-12',.2,.65,(310,25,1000,750),'GENERATE THE PATH.','Select your foam pieces → Generate Path'),
 ('download',4,'full-13',.40,.35,(560,25,650,760),'DOWNLOAD THE CODE.','Save the G-code for your cutting machine.'),
 ('finish',8,'photo',0,1,None,'ONE SIP\nAT A TIME.','A little foam. A lot of love.'),
]
parts=[]
for i,(name,target,source,start,span,crop,title,caption) in enumerate(scenes):
 im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im)
 d.text((64,180),'FOAMCUT  /  DRAFTING TOOLS',font=ImageFont.truetype(bold,29),fill='#ffb99e')
 for j,line in enumerate(title.split('\n')):d.text((60,275+80*j),line,font=ImageFont.truetype(bold,60),fill='#fff3df')
 words=caption.split();lines=[];line=''
 for word in words:
  trial=(line+' '+word).strip()
  if d.textlength(trial,font=ImageFont.truetype(font,36))>950:lines.append(line);line=word
  else:line=trial
 lines.append(line)
 for j,line in enumerate(lines):d.text((64,1460+j*53),line,font=ImageFont.truetype(font,36),fill='#f7e1ce')
 d.line((64,1650,1016,1650),fill='#875346',width=2);d.text((64,1690),'foamcut.io',font=ImageFont.truetype(bold,42),fill='#ffb99e')
 d.text((64,1760),'Assembly concept' if source=='photo' else 'Actual FoamCut workflow · Edited for pace',font=ImageFont.truetype(font,24),fill='#cdaea1')
 overlay=p/f'reel-{name}-type.png';im.save(overlay)
 if source=='photo':inputs=['-loop','1','-i',p/'cover.png'];video='[0:v]scale=1000:900:force_original_aspect_ratio=decrease,setsar=1,fps=30[detail]'
 else:
  c=by[source]
  if source=='mug-0':left=start;length=min(span,c['duration']-left)
  else:left=c['duration']*start;length=c['duration']*span
  inputs=['-ss',left,'-t',length,'-i',c['file']];x,y,w,h=crop
  video=f'[0:v]crop={w}:{h}:{x}:{y},setpts=(PTS-STARTPTS)*{target/length},scale=1000:900:force_original_aspect_ratio=decrease,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=1[detail]'
 graph=video+f';color=c=0x44271e:s=1080x1920:r=30:d={target}[bg];[bg][detail]overlay=(W-w)/2:520+(900-h)/2[frame];[frame][1:v]overlay=0:0,format=yuv420p[v]'
 out=p/f'reel-{i:02}.mp4';run(['ffmpeg','-v','error','-y',*inputs,'-i',overlay,'-filter_complex_threads','1','-filter_complex',graph,'-map','[v]','-an','-t',target,'-c:v','libx264','-preset','veryfast','-crf','19','-threads','2',out]);parts.append(out)
listing=p/'reel-concat.txt';listing.write_text(''.join(f"file '{f}'\n"for f in parts));visual=p/'reel-visual.mp4';run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',listing,'-c','copy',visual])
args=['ffmpeg','-v','error','-y'];g=[]
for i,target in enumerate([6,9,8,8]):
 args+=['-i',p/'audio'/f'reel-{i}.mp3'];g.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={target},atrim=duration={target},asetpts=PTS-STARTPTS[a{i}]')
g.append('[a0][a1][a2][a3]concat=n=4:v=0:a=1[a]');narration=p/'reel-narration.wav';run(args+['-filter_complex',';'.join(g),'-map','[a]',narration])
final=p/'one-sip-at-a-time-reel.mp4';run(['ffmpeg','-v','error','-y','-i',visual,'-i',narration,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',final])
(p/'reel-script.md').write_text('# One Sip at a Time — Instagram reel\n\n31 seconds · 1080×1920 · Talia – Warm Confident Narrator. Preview only; not posted.\n\n'+'\n\n'.join(json.load(open(p/'narration.json'))['reel'])+'\n\nSuggested caption: A little coffee. A lot of heart. ☕❤️ Draft, trace, add your words, then generate and download the G-code with FoamCut. One Sip at a Time—with love, from Los Gatos.\n\n#FoamCut #FoamSigns #CoffeeDecor #DraftingTools #LosGatos\n')
print('Created',final,flush=True)
