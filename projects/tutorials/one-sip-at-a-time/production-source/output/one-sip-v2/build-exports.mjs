import fs from'node:fs/promises';
const dir='output/one-sip-v2';const source=process.argv[2]||'demos/results/proof-and-showcase-one-sip-organize-demo-chromium-organize-v1/downloads/one-sip-organized.foamcut';
let s=await fs.readFile('demos/promo-files/proof-and-showcase-one-sip-routes.demo.txt','utf8');s=s.slice(s.indexOf('Subtitle 100ms "1 · Base'));
s=s.slice(0,s.indexOf('Subtitle 100ms "Cut separate pieces'));
s=s.replaceAll('Click contour id "base"','Click contour id "c_1"').replaceAll('coffee-base','coffee-base-v2').replaceAll('coffee-cream','coffee-cream-v2').replaceAll('coffee-coral','coffee-coral-v2').replaceAll('coffee-lettering','coffee-lettering-v2').replaceAll('coffee-details','coffee-details-v2');
s=s.replace('demos/results/proof-and-showcase-one-sip-routes-demo-chromium-coffee-routes-v1/downloads/01-coffee-base-v2.foamcut','demos/results/proof-and-showcase-one-sip-exports-demo-chromium-exports-v1/downloads/01-coffee-base-v2.foamcut');
const header=['name: proof-and-showcase-one-sip-exports','experienceMode: standard','Navigate to /?workflow=2D_PARTS','Wait for "Generate Path"','Click "File"',`Upload ${source} via "Load Project"`,'Click "Open drafting tools"','Click "Dismiss Draft Tools notice"','Click "Select shapes"','Click "Fit drawing in view"'];
await fs.writeFile('demos/promo-files/proof-and-showcase-one-sip-exports.demo.txt',header.join('\n')+'\n'+s);
