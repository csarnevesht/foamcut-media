import fs from 'node:fs';
import { synthesizeSpeechClip } from '../../demos/scripts/tts.mjs';
process.env.PW_TTS_VOICE_ID='xt1AC3mKnyqJYvD3KK90';
process.env.ELEVENLABS_STABILITY='0.5';
process.env.ELEVENLABS_SIMILARITY_BOOST='0.75';
for(const k of ['ELEVENLABS_STYLE','ELEVENLABS_SPEED','ELEVENLABS_USE_SPEAKER_BOOST'])delete process.env[k];
const lines=JSON.parse(fs.readFileSync('output/one-sip-v12/new-narration.json','utf8'));
for(const [name,text] of Object.entries(lines)) {
 const outputPath=`output/one-sip-v12/audio/${name}.mp3`;
 if(fs.existsSync(outputPath))continue;
 await synthesizeSpeechClip({text,outputPath,provider:'elevenlabs',voice:'Talia - Warm Confident Narrator',modelId:'eleven_v4'});
 console.log('Voiced',name);
}
