import fs from 'node:fs/promises';
import {chromium} from '@playwright/test';
import opentype from 'opentype.js';
import {unzipSync,zipSync,strFromU8,strToU8} from 'fflate';
const dir='output/one-sip-video';
const template=JSON.parse(strFromU8(unzipSync(await fs.readFile('output/surf-pinned/surf-photo-cutting.foamcut'))['project.json']));
const font=opentype.loadSync('/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf');
const lettering=['ONE SIP','AT A TIME','Los Gatos'].map(t=>font.getPath(t,0,0,100).toPathData(5));
const browser=await chromium.launch();
try {
const page=await browser.newPage();await page.goto('http://127.0.0.1:5178');
const result=await page.evaluate(async lettering=>{
 const {default:paper}=await import('/node_modules/.vite/deps/paper.js');
 const p=new paper.PaperScope();p.setup(new p.Size(1440,900));
 const cs=[];const add=(id,group,path,hole=false,parent)=>{cs.push({id,groupId:group,islandId:parent||id,isHole:hole,parentId:parent,path});return path;};
 const shape=(id,g,d)=>add(id,g,new p.Path(d));
 shape('base','base','M3 -3.2 C3 -3.8 3.5 -4 4.2 -4 L12.3 -4 C13.1 -4 13.6 -3.5 13.6 -2.9 L13.6 -1 C13.6 -.4 13.2 -.2 12.6 -.2 L3.7 -.2 C3 -.2 2.8 -.5 2.8 -1.1 Z');
 shape('big-heart','coral','M5.2 -4 C4.4 -5.2 1 -5.7 1 -8 C1 -10 3.1 -10.5 4.2 -9 C5 -11 7.1 -10.5 7.2 -8.7 C7.3 -6.6 5.9 -5.4 5.2 -4 Z');
 const outer=add('handle','cream',new p.Path.Ellipse(new p.Rectangle(10,-8.7,3.5,4.4)));
 add('handle-hole','cream',new p.Path.Ellipse(new p.Rectangle(10.75,-7.9,1.9,2.8)),true,'handle');
 shape('mug','cream','M5.2 -8.5 C6.1 -8.95 10.1 -8.95 11 -8.5 L10.65 -5.1 C10.55 -4.35 10.2 -4 9.5 -4 L6.4 -4 C5.7 -4 5.35 -4.35 5.3 -5.1 Z');
 add('coffee','brown',new p.Path.Ellipse(new p.Rectangle(5.6,-8.66,5,0.55)));
 const steam='M7.4 -8.8 C6 -9.9 6.2 -11.1 7.6 -11.7 C8.6 -12.2 9.1 -12.6 8.6 -13.5 C10.1 -13.5 10.1 -11.8 8.8 -11.1 C7.6 -10.4 7.1 -10.2 7.8 -8.8 Z';
 shape('steam-left','cream',steam);
 const s=shape('steam-right','cream',steam);s.scale(.74,s.bounds.bottomLeft);s.translate([1.8,0]);
 const eye='M6.5 -7.25 C6.55 -7.75 7.2 -7.75 7.25 -7.25 C7.22 -7.06 7.06 -7.06 7.02 -7.23 C6.97 -7.42 6.78 -7.42 6.73 -7.23 C6.69 -7.06 6.53 -7.06 6.5 -7.25 Z';
 shape('eye-left','face-brown',eye);const eyeR=shape('eye-right','face-brown',eye);eyeR.translate([2.1,0]);
 shape('smile','face-brown','M7.5 -6.8 C7.75 -6.35 8.45 -6.35 8.7 -6.8 C8.8 -7 8.58 -7.1 8.48 -6.91 C8.24 -6.63 7.96 -6.63 7.72 -6.91 C7.62 -7.1 7.4 -7 7.5 -6.8 Z');
 add('cheek-left','coral',new p.Path.Ellipse(new p.Rectangle(6,-6.96,.75,.52)));
 add('cheek-right','coral',new p.Path.Ellipse(new p.Rectangle(9.7,-6.96,.75,.52)));
 const heart='M0 1 C-.3 .6 -1 .2 -1 -.35 C-1 -1 -.3 -1.2 0 -.6 C.3 -1.2 1 -1 1 -.35 C1 .2 .3 .6 0 1 Z';
 const h=shape('red-heart','red',heart);h.scale(.44);h.position=new p.Point(5.3,-1.05);
 for(let row=0;row<lettering.length;row++){
  const cp=new p.CompoundPath(lettering[row]);const bounds=cp.bounds.clone();const width=[6.5,8.5,5.2][row];
  cp.scale(width/bounds.width,[.78,.78,.65][row]/bounds.height);cp.position=new p.Point([8.2,8.2,8.6][row],[-3.12,-2.12,-1.03][row]);
  const paths=cp.removeChildren();cp.remove();
  paths.forEach((path,i)=>{const parent=paths.find((other,j)=>j!==i&&Math.abs(other.area)>Math.abs(path.area)&&other.contains(path.interiorPoint));add(`text-${row}-${i}`,'letters',path,!!parent,parent?`text-${row}-${paths.indexOf(parent)}`:undefined);});
 }
 const point=q=>({x:q.x,y:q.y});
 const serialize=c=>({id:c.id,groupId:['brown','face-brown','red'].includes(c.groupId)?'details':c.groupId,islandId:c.islandId,isHole:c.isHole,parentId:c.parentId,closed:c.path.closed,area:c.path.area,bounds:{x:c.path.bounds.x,y:c.path.bounds.y,width:c.path.bounds.width,height:c.path.bounds.height},segments:c.path.segments.map(s=>({point:point(s.point),handleIn:point(s.handleIn),handleOut:point(s.handleOut)}))});
 const assembly=cs.map(serialize);
 const colors={base:'#a6612d',coral:'#fc8d76',cream:'#fff0d5',brown:'#77401c','face-brown':'#77401c',red:'#e32327',letters:'#fff0d5'};
 const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -14 15 15" width="1000" height="1000"><rect x="0" y="-14" width="15" height="15" fill="#f5e4d1"/>${cs.filter(c=>!c.isHole).map(c=>`<path d="${c.path.pathData} ${cs.filter(h=>h.parentId===c.id).map(h=>h.path.pathData).join(' ')}" fill="${colors[c.groupId]}" fill-rule="evenodd"/>`).join('')}</svg>`;
 const groups=['base','cream','coral','brown','face-brown','red','letters'];
 const cutting=[];let y=-1;
 for(const group of groups){let x=1;let rowHeight=0;const items=cs.filter(c=>c.groupId===group&&!c.isHole);
  for(const c of items){const related=[c,...cs.filter(h=>h.parentId===c.id)];const b=c.path.bounds.clone();if(x+b.width>23){x=1;y-=rowHeight+1;rowHeight=0;}for(const item of related)item.path.translate([x-b.left,y-b.bottom]);x+=b.width+.7;rowHeight=Math.max(rowHeight,b.height);cutting.push(...related.map(serialize));}y-=rowHeight+1.2;
 }
 return {assembly,cutting,svg,groups,verification:cs.map(c=>({id:c.id,closed:c.path.closed,area:Math.abs(c.path.area)}))};
},lettering);
for(const [name,contours] of [['assembly',result.assembly],['cutting',result.cutting],['base',result.assembly.filter(c=>c.id==='base')]]){
 const document={...template,settings:{...template.settings,origin:{x:0,y:0},kerf:.02},contours,optimizedPath:null,customEntryPoints:[],customBridgePoints:[],customBridgePaths:[],traceImages:[],downloadNaming:{jobFilenameBase:`one-sip-${name}`},view:{centerX:8,centerY:-7,zoom:45}};
 await fs.writeFile(`${dir}/${name}.foamcut`,zipSync({'project.json':strToU8(JSON.stringify(document))}));
}
await fs.writeFile(`${dir}/assembly.svg`,result.svg);await fs.writeFile(`${dir}/geometry.json`,JSON.stringify(result,null,2));
await page.setContent(result.svg);await page.locator('svg').screenshot({path:`${dir}/draft-preview.png`});
// Simple high-contrast source for an actual Quick Trace demonstration.
await page.setContent('<style>body{margin:0;background:white}</style><svg width="600" height="600" viewBox="0 0 6 6"><path fill="black" d="M3 5.5 C2 4.5 .4 3.5 .4 2 C.4 .5 2 .3 3 1.8 C4 .3 5.6 .5 5.6 2 C5.6 3.5 4 4.5 3 5.5 Z"/></svg>');
await page.locator('svg').screenshot({path:`${dir}/heart-trace.png`});
console.log(`Prepared ${result.assembly.length} closed contours and matched assembly preview.`);
}finally{await browser.close();}
