import fs from 'node:fs/promises';
import {unzipSync,strFromU8} from 'fflate';
import {chromium} from '@playwright/test';
const file=process.argv[2]||'demos/results/proof-and-showcase-one-sip-connect-fixed-fitted-demo-chromium-connect-fixed-fit-v1/downloads/one-sip-connect-assembly.foamcut';
const doc=JSON.parse(strFromU8(unzipSync(await fs.readFile(file))['project.json']));
if(doc.contours.length!==48||doc.contours.some(c=>!c.closed))throw Error('Expected 48 closed outlines');
const browser=await chromium.launch();
try{const page=await browser.newPage();await page.goto('http://127.0.0.1:5178');const report=await page.evaluate(async contours=>{
 const{default:paper}=await import('/node_modules/.vite/deps/paper.js');const scope=new paper.PaperScope();scope.setup(new scope.Size(800,600));
 return contours.filter(c=>['handle','big-heart'].includes(c.id)).map(c=>{
  const p=new scope.Path({closed:c.closed,segments:c.segments.map(s=>new scope.Segment(s.point,s.handleIn,s.handleOut))});
  const lengths=p.curves.map(c=>c.length);const crossings=p.getIntersections().filter(hit=>hit.isCrossing()).length;
  const gaps=p.segments.map((s,i)=>s.point.getDistance(p.segments[(i+1)%p.segments.length].point));
  return{id:c.id,closed:p.closed,anchors:p.segments.length,minimumEdgeLength:Math.min(...lengths),minimumAnchorSpacing:Math.min(...gaps),selfCrossings:crossings,area:Math.abs(p.area)};
 });},doc.contours);
 for(const c of report)if(c.selfCrossings||c.minimumAnchorSpacing<1e-8||c.minimumEdgeLength<1e-6)throw Error('Invalid closure '+JSON.stringify(c));
 await fs.writeFile('output/one-sip-v9/closure-verification.json',JSON.stringify({source:file,contours:48,checks:report},null,2));console.log(JSON.stringify(report,null,2));
}finally{await browser.close()}
