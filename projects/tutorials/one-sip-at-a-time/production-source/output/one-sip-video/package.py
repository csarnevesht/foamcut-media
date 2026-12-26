from pathlib import Path
import json,re,zipfile,shutil,subprocess
p=Path(__file__).resolve().parent;root=p.parent.parent
edit=json.load(open(p/'edit.json'))
main=(root/'demos/promo-files/proof-and-showcase-one-sip.demo.txt').read_text()
titles={f'full-{i:02}':m for i,m in enumerate(re.findall(r'Subtitle 100ms "([^"]+)"',main))}
for kind in ['mug','view']:
 s=(root/f'demos/promo-files/proof-and-showcase-one-sip-{kind}.demo.txt').read_text()
 titles.update({f'{kind}-{i}':m for i,m in enumerate(re.findall(r'Subtitle 100ms "([^"]+)"',s))})
def stamp(t,separator=','):
 ms=round(t*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02}{separator}{ms%1000:03}'
script=['# One Sip at a Time — FoamCut Drafting Tools','','Full tutorial and 31-second Instagram reel. Both use Talia – Warm Confident Narrator (ElevenLabs eleven_v4). Preview only; neither is posted.','','The cover and final reveal are an assembly concept. The tutorial demonstrates drawing techniques, then opens the included prepared outlines for the complete layout. Paint and assemble the separate foam pieces after cutting.','']
srt=[];counter=1
for c in edit['chapters']:
 title=titles[c['name']];c['title']=title;t=c['timelineStart']
 script.extend([f'## {int(t)//60:02}:{int(t)%60:02} · {title}','',c['text'],''])
 words=c['text'].split();total=len(words)
 for i in range(0,total,12):
  chunk=' '.join(words[i:i+12]);start=t+c['speechDuration']*i/total;end=t+c['speechDuration']*min(i+12,total)/total
  srt.extend([str(counter),f'{stamp(start)} --> {stamp(end)}',chunk,'']);counter+=1
(p/'script.md').write_text('\n'.join(script));(p/'one-sip-at-a-time-full-tutorial.srt').write_text('\n'.join(srt))
(p/'edit.json').write_text(json.dumps(edit,indent=2))
saves=root/'demos/results/proof-and-showcase-one-sip-routes-demo-chromium-coffee-routes-v1/downloads'
readme='''# One Sip at a Time — video and design files

The tutorial and reel are preview editions. Neither has been posted.

Start with `assembly.foamcut` to inspect the assembled design. Open `cutting.foamcut` for the separate parts. The DXF files provide portable outlines; the FoamCut projects preserve editable curves and groups.

The display uses a solid coral heart behind a cream smiling mug, a round handle, cream steam, and a caramel base. The small heart beside Los Gatos is red. Face details and coffee can be painted or cut from thin foam.

Saved routes:
1. Base
2. Cream mug, handle and steam, including the handle opening
3. Coral heart and cheeks
4. All three lines of lettering, including inner contours
5. Optional coffee, face and red-heart details

For each route, `.nc` is the machine program and `.foamcut` is the editable design with the active route. Reopen the appropriate `.foamcut` snapshot to return to that route. Review dimensions, machine settings, home position and material before cutting; the supplied settings demonstrate the workflow.

The full tutorial opens the prepared design after showing the tools. It does not claim to recreate every detail of the photo from scratch. The photo is a digital assembly concept.
'''
(p/'README.md').write_text(readme)
with zipfile.ZipFile(p/'one-sip-design-and-scripts.zip','w',zipfile.ZIP_DEFLATED) as z:
 for name in ['README.md','script.md','reel-script.md','one-sip-at-a-time-full-tutorial.srt','assembly.foamcut','cutting.foamcut','base.foamcut','one-sip-assembly.dxf','one-sip-cutting.dxf','cover.png','heart-trace.png']:
  z.write(p/name,name)
 for f in sorted(saves.iterdir()):z.write(f,'saved-routes/'+f.name)
# Technical decode validation, plus reference frames for visual inspection.
verification={}
for name in ['one-sip-at-a-time-full-tutorial.mp4','one-sip-at-a-time-reel.mp4']:
 f=p/name;r=subprocess.run(['ffmpeg','-v','error','-i',str(f),'-f','null','-'],capture_output=True,text=True)
 if r.returncode or r.stderr.strip():raise RuntimeError(r.stderr)
 meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(f)]));verification[name]={'duration':float(meta['format']['duration']),'video':[{k:s[k]for k in ['codec_name','width','height']if k in s}for s in meta['streams']],'decodePassed':True,'bytes':f.stat().st_size}
(p/'verification.json').write_text(json.dumps(verification,indent=2));print(json.dumps(verification,indent=2))
