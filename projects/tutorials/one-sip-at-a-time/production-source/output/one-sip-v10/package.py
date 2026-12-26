from pathlib import Path
import zipfile,json,shutil,subprocess
p=Path(__file__).resolve().parent;root=p.parent.parent;old=p.parent/'one-sip-video'
readme='''# One Sip at a Time — Enjoy the Moment

Full tutorial and 33-second reel with the approved Enjoy the Moment rendering as their cover and the approved Talia voice. Preview only; not posted. Earlier editions are preserved.

The display has ONE large red heart behind the smiling cream mug. The base reads ONE SIP / AT A TIME / Enjoy the Moment. There is no small heart and no location-specific wording.

The base is drawn and refined in the app and retained throughout the design. Two redundant shoulder anchors are removed, then the curve handles are aligned horizontally with Edit shape → Curve point. This creates tangent joins to the flat top while preserving the 10.8 by 3.8 inch size. The handle and heart are fitted to copies of the cup edge with pinned Section Delete (D), Trim Two Lines (Shift+E), and Connect Pieces. The actual parts are organized for cutting.

Open assembly.foamcut for the fitted design or cutting.foamcut for the separated layout. The matching DXF files use inch coordinates. The base and red heart remain independent. The cream group contains the mug, C-shaped handle and both steam curls. The lettering group contains all three lines, including their eight inner openings. The six surface details are the coffee, two eyes, smile and two cheeks. Paint their individual colors or use them as painting references.

Five saved routes each include a machine G-code (.nc) program and an editable FoamCut (.foamcut) snapshot: base; cream pieces; large red heart; lettering; surface details. Reopen a snapshot to return to that route. Review dimensions, material, home position and machine settings before cutting; the included settings demonstrate the workflow. Auto measures the selected outline’s endpoint gap; a manual maximum gap is available only under Advanced options. Connect Pieces merges the touching endpoints into one anchor, preserving the adjoining curves without adding a closing loop. Both corrected fitted shapes have been checked for duplicate adjacent anchors and self-crossings.

The remaining prepared outlines are introduced after the actual base lesson. The video does not claim to draw every outline from scratch. The cover is the approved digital assembly rendering. The video’s 3D section uses FoamCut’s actual right-panel 3D Preview and its Full Screen control. No external assembly simulation is used.
''' 
(p/'README.md').write_text(readme)

exports=p/'saved-routes'
with zipfile.ZipFile(p/'one-sip-design-and-scripts-v10.zip','w',zipfile.ZIP_DEFLATED) as z:
 for name in ['auto-preview.png','auto-verification.json','handle-fixed.png','closure-verification.json','native-3d-panel.png','native-3d-fullscreen.png','connect-script.md','connect-verification.json','smoothing-script.md','base-smoothing-verification.json','README.md','script.md','reel-script.md','one-sip-at-a-time-full-tutorial-v10.srt','assembly.foamcut','cutting.foamcut','drawn-and-refined-base.foamcut','one-sip-assembly.dxf','one-sip-cutting.dxf','rendered-cover.png']:
  f=p/name
  if f.exists():z.write(f,name)
 for f in sorted(exports.iterdir()):z.write(f,'saved-routes/'+f.name)
print('Packaged revised projects, saved routes and scripts.',flush=True)
