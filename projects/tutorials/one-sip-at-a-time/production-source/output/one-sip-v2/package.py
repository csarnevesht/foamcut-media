from pathlib import Path
import zipfile,json,shutil,subprocess
p=Path(__file__).resolve().parent;root=p.parent.parent;old=p.parent/'one-sip-video'
readme='''# One Sip at a Time — revised coffee display

Full tutorial and 33-second reel with the approved rendered cover and Talia voice. Preview only; not posted.

The base is drawn, refined, and retained. The handle and large heart are fitted to copies of the cup edge using pinned Section Delete (D), Trim Two Lines (Shift+E), and Join segments (B). Actual outlines are selected, moved and grouped for cutting.

Open assembly.foamcut for the fitted design or cutting.foamcut for the organized material groups. The base stays independent. Cream: mug, fitted C-shaped handle and both steam curls. Coral: fitted large heart and cheeks. Lettering: all three lines and their inner openings. Details: coffee, face and small heart. The small heart is red; paint or cut the surface details from thin foam.

Saved routes include a machine G-code (.nc) file and an editable FoamCut (.foamcut) snapshot. Reopen the corresponding FoamCut snapshot to revisit a route. The generated settings demonstrate the workflow; inspect material, dimensions, home position and machine settings before cutting.

The prepared cup and decoration outlines are introduced after the base lesson. The video does not claim that every outline was drawn from scratch. The cover is the approved digital assembly rendering.
'''
(p/'README.md').write_text(readme)
shutil.copy2(old/'rendered-cover.png',p/'rendered-cover.png')
exports=root/'demos/results/proof-and-showcase-one-sip-exports-demo-chromium-exports-v1/downloads'
with zipfile.ZipFile(p/'one-sip-design-and-scripts-v2.zip','w',zipfile.ZIP_DEFLATED) as z:
 for name in ['README.md','script.md','reel-script.md','one-sip-at-a-time-full-tutorial-v2.srt','assembly.foamcut','cutting.foamcut','drawn-and-refined-base.foamcut','one-sip-assembly.dxf','one-sip-cutting.dxf','rendered-cover.png']:
  f=p/name
  if f.exists():z.write(f,name)
 for f in sorted(exports.iterdir()):z.write(f,'saved-routes/'+f.name)
print('Packaged revised projects, saved routes and scripts.',flush=True)
