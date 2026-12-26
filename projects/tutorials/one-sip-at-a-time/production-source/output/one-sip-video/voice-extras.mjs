import fs from 'node:fs';
import {synthesizeSpeechClip} from '../../demos/scripts/tts.mjs';
process.env.PW_TTS_VOICE_ID='xt1AC3mKnyqJYvD3KK90';process.env.ELEVENLABS_STABILITY='0.5';process.env.ELEVENLABS_SIMILARITY_BOOST='0.75';
for(const k of ['ELEVENLABS_STYLE','ELEVENLABS_SPEED','ELEVENLABS_USE_SPEAKER_BOOST'])delete process.env[k];
const result={};
for(const kind of ['mug','view']){
 const demo=fs.readFileSync(`demos/promo-files/proof-and-showcase-one-sip-${kind}.demo.txt`,'utf8');
 result[kind]=[...demo.matchAll(/spoken "([^"]+)"/g)].map(m=>m[1]);
 for(const [i,text]of result[kind].entries()){const outputPath=`output/one-sip-video/audio/${kind}-${i}.mp3`;if(!fs.existsSync(outputPath))await synthesizeSpeechClip({text,outputPath,provider:'elevenlabs',voice:'Talia - Warm Confident Narrator',modelId:'eleven_v4'});console.log('Voiced',kind,i);}
}
fs.writeFileSync('output/one-sip-video/extras-narration.json',JSON.stringify(result,null,2));
