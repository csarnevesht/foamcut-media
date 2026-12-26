from pathlib import Path
import shutil,json
p=Path(__file__).resolve().parent;downloads=Path('/Users/carolinasarneveshtair/Downloads')
items={
 'one-sip-at-a-time-full-tutorial-v11.mp4':'one-sip-assembled-preview-full-tutorial.mp4',
 'one-sip-at-a-time-reel-v11.mp4':'one-sip-assembled-preview-reel.mp4',
 'assembled-preview-lesson.mp4':'one-sip-assembled-preview-lesson.mp4',
 'script.md':'one-sip-assembled-preview-full-script.md',
 'reel-script.md':'one-sip-assembled-preview-reel-script.md',
 'one-sip-assembled-preview-files-v11.zip':'one-sip-assembled-preview-files.zip',
 'assembled-display.foamcut':'one-sip-assembled-display.foamcut',
}
delivered={}
for source,name in items.items():
 target=downloads/name
 if target.exists():
  target=downloads/(target.stem+'-v11'+target.suffix)
  if target.exists():raise FileExistsError(target)
 shutil.copy2(p/source,target);delivered[source]=str(target)
(p/'delivery.json').write_text(json.dumps(delivered,indent=2));print(json.dumps(delivered,indent=2))
