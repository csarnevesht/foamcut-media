from pathlib import Path
import json,subprocess
p=Path(__file__).resolve().parent

def run(args):
 r=subprocess.run([str(x) for x in args],capture_output=True,text=True)
 if r.returncode:raise RuntimeError(r.stderr[-2500:])
 return r.stdout
result={}
for name in ['one-sip-at-a-time-full-tutorial-v13.mp4','one-sip-at-a-time-reel-v13.mp4','assembled-preview-lesson.mp4']:
 f=p/name;info=json.loads(run(['ffprobe','-v','error','-show_format','-show_streams','-of','json',f]));videos=[s for s in info['streams'] if s['codec_type']=='video' and not s.get('disposition',{}).get('attached_pic')];audios=[s for s in info['streams'] if s['codec_type']=='audio']
 assert len(videos)==len(audios)==1
 duration=float(info['format']['duration']);assert abs(float(videos[0]['duration'])-float(audios[0]['duration']))<.25
 result[name]={'duration':duration,'width':videos[0]['width'],'height':videos[0]['height'],'hasAudio':True,'coverAttached':any(s.get('disposition',{}).get('attached_pic') for s in info['streams'])}
 run(['ffmpeg','-v','error','-y','-i',f,'-frames:v','1',p/(name+'.first.jpg')])
 r=subprocess.run(['ffmpeg','-hide_banner','-ss','0','-t','5','-i',str(f),'-vf','blackdetect=d=0.15:pix_th=0.1','-an','-f','null','-'],capture_output=True,text=True)
 assert r.returncode==0
 assert 'black_start:' not in r.stderr,(name,'black lead-in')
cs=json.load(open(p/'edit.json'))['chapters'];new=[c for c in cs if c['name'].startswith('assembly-')]
result['cuttingWorkflowStop']=next(c['timelineStart'] for c in cs if c['name']=='cutting-ready');result['optionalAdvancedStart']=next(c['timelineStart'] for c in cs if c['name']=='advanced-intro');result['assemblyLessonStart']=new[0]['timelineStart'];result['assemblyLessonEnd']=new[-1]['timelineStart']+new[-1]['duration']
(p/'media-verification.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
