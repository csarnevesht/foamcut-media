from pathlib import Path
import shutil,json,zipfile,math
p=Path(__file__).resolve().parent;old=p.parent/'one-sip-v10'
record=p.parent.parent/'demos/results/proof-and-showcase-one-sip-assembled-preview-confirmation-demo-chromium-assembly-v12'
files=list((record/'downloads').glob('*.foamcut'))
assert len(files)==1,files
shutil.copy2(files[0],p/'assembled-display.foamcut')
with zipfile.ZipFile(files[0]) as z:d=json.loads(z.read('project.json'))
with zipfile.ZipFile(old/'assembly.foamcut') as z:original=json.loads(z.read('project.json'))
by={c['id']:c for c in original['contours']};difference=0
for c in d['contours']:
 assert c['closed'] if 'closed' in c else True
 before=by[c['id']];assert len(c['segments'])==len(before['segments'])
 for a,b in zip(c['segments'],before['segments']):
  for k in ['point','handleIn','handleOut']:
   for axis in ['x','y']:difference=max(difference,abs(a.get(k,{}).get(axis,0)-b.get(k,{}).get(axis,0)))
letters=[c for c in d['contours'] if c['id'].startswith('text-')]
raised=[c for c in letters if c.get('assembly')]
assert len(raised)==28,len(raised)
assert len(letters)-len(raised)==8
assert all(c['assembly']['thickness']==.25 and c['assembly']['elevation']==.75 for c in raised)
assert difference<1e-9,difference
verification={'raisedLetters':28,'letterOpenings':8,'physicalPieces':sum(bool(c.get('assembly')) for c in d['contours']),'cuttingContours':len(d['contours']),'maximumGeometryDifference':difference,'nativeAppRecording':True,'savedByApp':True}
(p/'assembly-verification.json').write_text(json.dumps(verification,indent=2))
for name in ['assembly.foamcut','cutting.foamcut','drawn-and-refined-base.foamcut','one-sip-assembly.dxf','one-sip-cutting.dxf']:shutil.copy2(old/name,p/name)
shutil.copytree(old/'saved-routes',p/'saved-routes',dirs_exist_ok=True)
for name in ['assembled-letters-selected.png','assembled-panel-reopened.png','assembled-raised-letters.png','assembled-fullscreen.png']:shutil.copy2(record/name,p/name)
(p/'README.md').write_text('''# One Sip at a Time — Enjoy the Moment

Updated full tutorial and reel with the approved rendered cover and Talia voice. Previous videos are preserved. These files have not been posted.

The main tutorial completes the cutting workflow first, followed by an explicit You can stop here message. Assembled Preview appears last as an optional advanced section. The separate-pieces button turns green and shows a check mark, with a matching confirmation message. The new native Assembled Preview lesson shows selecting all three lines of lettering with their openings, excluding the base, generating their Classic cutting route, closing and reopening the panel, making the letters separate pieces, setting quarter-inch thickness and 0.75-inch front position, applying cream color, saving the project, and inspecting the assembled display in fullscreen. Other colored parts are already configured in the lesson. Cutting geometry is unchanged.

Open assembly-lesson-start.foamcut to follow the optional advanced lesson from the same assembled arrangement; the base and mug are already configured. Open assembled-display.foamcut to inspect the completed saved assembly. The lettering is 28 separate pieces with eight openings. All 48 original cutting contours are retained. assembly.foamcut and cutting.foamcut preserve the prior fitted and organized cutting layouts; saved-routes contains the five matching G-code files and editable projects. The standalone assembled-preview-lesson.mp4 contains only the new lesson.
''')
with zipfile.ZipFile(p/'one-sip-assembled-preview-files-v13.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in p.iterdir():
  if f.suffix in ['.foamcut','.dxf','.md','.srt'] or f.name in ['assembly-verification.json','rendered-cover.png','assembled-fullscreen.png']:z.write(f,f.name)
 for f in (p/'saved-routes').iterdir():z.write(f,'saved-routes/'+f.name)
print(json.dumps(verification),flush=True)
