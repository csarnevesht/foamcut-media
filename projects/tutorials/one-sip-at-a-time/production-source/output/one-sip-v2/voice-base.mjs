import fs from'node:fs';import{synthesizeSpeechClip}from'../../demos/scripts/tts.mjs';
process.env.PW_TTS_VOICE_ID='xt1AC3mKnyqJYvD3KK90';process.env.ELEVENLABS_STABILITY='0.5';process.env.ELEVENLABS_SIMILARITY_BOOST='0.75';for(const k of['ELEVENLABS_STYLE','ELEVENLABS_SPEED','ELEVENLABS_USE_SPEAKER_BOOST'])delete process.env[k];
fs.mkdirSync('output/one-sip-v2/audio',{recursive:true});
const lines=[...fs.readFileSync('demos/promo-files/proof-and-showcase-one-sip-base-refine.demo.txt','utf8').matchAll(/spoken "([^"]+)"/g)].map(m=>m[1]);
fs.writeFileSync('output/one-sip-v2/base-narration.json',JSON.stringify(lines,null,2));
for(const[i,text]of lines.entries()){const outputPath=`output/one-sip-v2/audio/base-${i}.mp3`;if(!fs.existsSync(outputPath))await synthesizeSpeechClip({text,outputPath,provider:'elevenlabs',voice:'Talia - Warm Confident Narrator',modelId:'eleven_v4'});console.log('Voiced base',i);}
