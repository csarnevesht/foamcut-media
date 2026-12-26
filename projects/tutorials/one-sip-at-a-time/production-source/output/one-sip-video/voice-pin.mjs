import fs from 'node:fs';import{synthesizeSpeechClip}from'../../demos/scripts/tts.mjs';
process.env.PW_TTS_VOICE_ID='xt1AC3mKnyqJYvD3KK90';process.env.ELEVENLABS_STABILITY='0.5';process.env.ELEVENLABS_SIMILARITY_BOOST='0.75';for(const k of['ELEVENLABS_STYLE','ELEVENLABS_SPEED','ELEVENLABS_USE_SPEAKER_BOOST'])delete process.env[k];
const lines=[...fs.readFileSync('demos/promo-files/proof-and-showcase-one-sip-mug.demo.txt','utf8').matchAll(/spoken "([^"]+)"/g)].map(m=>m[1]);
await synthesizeSpeechClip({text:lines[1],outputPath:'output/one-sip-video/audio/mug-1-pin.mp3',provider:'elevenlabs',voice:'Talia - Warm Confident Narrator',modelId:'eleven_v4'});
const file='output/one-sip-video/extras-narration.json';const data=JSON.parse(fs.readFileSync(file));data.mug=lines;fs.writeFileSync(file,JSON.stringify(data,null,2));
