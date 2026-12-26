import fs from'node:fs/promises';import{chromium}from'@playwright/test';
const data=JSON.parse(await fs.readFile('output/one-sip-video/geometry.json','utf8'));
const b=await chromium.launch();try{const page=await b.newPage();await page.goto('http://127.0.0.1:5178');
const out=await page.evaluate(async cs=>{const{default:paper}=await import('/node_modules/.vite/deps/paper.js');const p=new paper.PaperScope();p.setup(new p.Size(1000,800));
const make=id=>{const c=cs.find(c=>c.id===id);return new p.Path({closed:c.closed,segments:c.segments.map(s=>new p.Segment(s.point,s.handleIn,s.handleOut))});};const cup=make('mug'),outer=make('handle'),inner=make('handle-hole'),heart=make('big-heart');
const ring=outer.subtract(inner,{insert:false});const hf=ring.subtract(cup,{insert:false});const bf=heart.subtract(cup,{insert:false});
const brief=path=>({class:path.className,closed:path.closed,children:path.children?.map(c=>({closed:c.closed,area:c.area})),area:path.area,pathData:path.pathData});
const hits=(path)=>cup.getIntersections(path).map(h=>({cupT:h.offset,pathT:h.intersection.offset,point:{x:h.point.x,y:h.point.y}}));
return{handleOuter:hits(outer),handleInner:hits(inner),heart:hits(heart),handleFinal:brief(hf),heartFinal:brief(bf),cupLength:cup.length};},data.assembly);
await fs.writeFile('output/one-sip-v2/fit-probe.json',JSON.stringify(out,null,2));console.log(JSON.stringify(out,null,2));}finally{await b.close();}
