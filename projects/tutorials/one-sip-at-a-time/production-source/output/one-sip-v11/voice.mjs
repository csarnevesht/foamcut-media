import fs from 'node:fs';
import { synthesizeSpeechClip } from '../../demos/scripts/tts.mjs';
process.env.PW_TTS_VOICE_ID='xt1AC3mKnyqJYvD3KK90';
process.env.ELEVENLABS_STABILITY='0.5';
process.env.ELEVENLABS_SIMILARITY_BOOST='0.75';
for(const k of ['ELEVENLABS_STYLE','ELEVENLABS_SPEED','ELEVENLABS_USE_SPEAKER_BOOST'])delete process.env[k];
const lines=[...fs.readFileSync('demos/promo-files/proof-and-showcase-one-sip-assembled-preview.demo.txt','utf8').matchAll(/spoken "([^"]+)"/g)].map(m=>m[1]);
fs.writeFileSync('output/one-sip-v11/narration.json',JSON.stringify(lines,null,2));
for(let i=0;i<lines.length;i++) {
 const outputPath=`output/one-sip-v11/audio/assembly-${i}.mp3`;
 if(fs.existsSync(outputPath))continue;
 await synthesizeSpeechClip({text:lines[i],outputPath,provider:'elevenlabs',voice:'Talia - Warm Confident Narrator',modelId:'eleven_v4'});
 console.log('Voiced assembly chapter',i);
}
const outputPath='output/one-sip-v11/audio/reel-assembly.mp3';
if(!fs.existsSync(outputPath))await synthesizeSpeechClip({text:'Preview the assembly. Select the letters, make them separate pieces, and place them above the base. Paint, layer, and make it yours. One Sip at a Time. Enjoy the Moment.',outputPath,provider:'elevenlabs',voice:'Talia - Warm Confident Narrator',modelId:'eleven_v4'});
