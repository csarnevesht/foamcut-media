import fs from'node:fs';import{synthesizeSpeechClip}from'../../demos/scripts/tts.mjs';
process.env.PW_TTS_VOICE_ID='xt1AC3mKnyqJYvD3KK90';process.env.ELEVENLABS_STABILITY='0.5';process.env.ELEVENLABS_SIMILARITY_BOOST='0.75';for(const k of['ELEVENLABS_STYLE','ELEVENLABS_SPEED','ELEVENLABS_USE_SPEAKER_BOOST'])delete process.env[k];
const org=[...fs.readFileSync('output/one-sip-v3/build-organize-demo.mjs','utf8').matchAll(/cue\('[^']+','([^']+)'\)/g)].map(m=>m[1]);
const lines={
'fit-0':'Here are the cup, heart, steam, face, and lettering outlines with the base we drew and refined. Our message is One Sip at a Time, Enjoy the Moment. The single large heart will be red. Before organizing the cutting layout, let us fit the handle and heart to the cup.',
'route-3':'Select the large heart on its own. Generate its cutting route, download the G code, and save the editable project. This is the single red heart that sits behind the mug.',
'route-4':'Select the lettering group. All three lines are included: One Sip, At a Time, and Enjoy the Moment. Generate their route together, including the letter openings. Download the program and save its project.',
'route-5':'The last group holds the coffee, eyes, smile, and cheeks. Cut these six surface details from thin foam and paint each color, or use their outlines as painting references. Save this route separately.',
'finish':'After cutting, paint the pieces and assemble them in layers: one large red heart behind the smiling cream mug, steam above, and cream words on the caramel base. One Sip at a Time. Enjoy the Moment. Made with FoamCut Drafting Tools.',
'reel-finish':'Paint, layer, and make it yours. One Sip at a Time. Enjoy the Moment.'};
for(const i of[4,5,6,7])lines[`organize-${i}`]=org[i];
fs.writeFileSync('output/one-sip-v3/narration.json',JSON.stringify(lines,null,2));for(const[name,text]of Object.entries(lines)){const outputPath=`output/one-sip-v3/audio/${name}.mp3`;if(!fs.existsSync(outputPath))await synthesizeSpeechClip({text,outputPath,provider:'elevenlabs',voice:'Talia - Warm Confident Narrator',modelId:'eleven_v4'});console.log('Voiced',name);}
