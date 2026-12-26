from pathlib import Path
import shutil,json
p=Path(__file__).resolve().parent;downloads=Path('/Users/carolinasarneveshtair/Downloads')
items={
 'one-sip-at-a-time-full-tutorial-v13.mp4':'one-sip-fullscreen-preview-full-tutorial.mp4',
 'one-sip-at-a-time-reel-v13.mp4':'one-sip-fullscreen-preview-reel.mp4',
 'assembled-preview-lesson.mp4':'one-sip-fullscreen-preview-assembly-lesson.mp4',
 'script.md':'one-sip-fullscreen-preview-full-script.md',
 'reel-script.md':'one-sip-fullscreen-preview-reel-script.md',
 'one-sip-assembled-preview-files-v13.zip':'one-sip-fullscreen-preview-files.zip',
 'assembled-display.foamcut':'one-sip-fullscreen-preview-display.foamcut',
}
delivered={}
for source,name in items.items():
 target=downloads/name
 if target.exists():
  target=downloads/(target.stem+'-v13'+target.suffix)
  if target.exists():raise FileExistsError(target)
 shutil.copy2(p/source,target);delivered[source]=str(target)
(p/'delivery.json').write_text(json.dumps(delivered,indent=2));print(json.dumps(delivered,indent=2))
