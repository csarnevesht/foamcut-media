import fs from 'node:fs';
import {synthesizeSpeechClip} from '../../demos/scripts/tts.mjs';
process.env.PW_TTS_VOICE_ID='xt1AC3mKnyqJYvD3KK90';
process.env.ELEVENLABS_STABILITY='0.5';process.env.ELEVENLABS_SIMILARITY_BOOST='0.75';
for(const k of ['ELEVENLABS_STYLE','ELEVENLABS_SPEED','ELEVENLABS_USE_SPEAKER_BOOST'])delete process.env[k];
const demo=fs.readFileSync('demos/promo-files/proof-and-showcase-one-sip.demo.txt','utf8');
const tutorial=[...demo.matchAll(/spoken "([^"]+)"/g)].map(m=>m[1]);
const reel=[
 'A little coffee. A lot of heart. Meet One Sip at a Time.',
 'Shape the curves. Trace a heart. Add your words with FoamCut Drafting Tools.',
 'Select your pieces, generate the cutting path, and download the G code for your foam-cutting machine.',
 'Paint, layer, and make it yours. One Sip at a Time. With love, from Los Gatos.'
];
fs.mkdirSync('output/one-sip-video/audio',{recursive:true});
fs.writeFileSync('output/one-sip-video/narration.json',JSON.stringify({tutorial,reel},null,2));
const items=[...tutorial.map((text,i)=>({text,name:`full-${String(i).padStart(2,'0')}`})),...reel.map((text,i)=>({text,name:`reel-${i}`}))];
for(const item of items){const outputPath=`output/one-sip-video/audio/${item.name}.mp3`;if(fs.existsSync(outputPath))continue;await synthesizeSpeechClip({text:item.text,outputPath,provider:'elevenlabs',voice:'Talia - Warm Confident Narrator',modelId:'eleven_v4'});console.log('Voiced',item.name);}
