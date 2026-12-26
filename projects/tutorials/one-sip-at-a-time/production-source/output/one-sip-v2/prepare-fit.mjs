import fs from'node:fs/promises';import{chromium}from'@playwright/test';
const data=JSON.parse(await fs.readFile('output/one-sip-video/geometry.json','utf8'));
const b=await chromium.launch();try{const page=await b.newPage();await page.goto('http://127.0.0.1:5178');
const result=await page.evaluate(async cs=>{
 const source=await(await fetch('/src/components/canvas/cadEditTools.ts')).text();const{default:paper}=await import(source.match(/from ["']([^"']*paper\.js[^"']*)["']/)[1]);
 const{deleteSection,commitCadEdits,pickCadPath}=await import('/src/components/canvas/cadEditTools.ts');const{trimLines}=await import('/src/components/canvas/cadEditTrim.ts');
 paper.setup(new paper.Size(1400,900));const P=q=>({x:q.x,y:q.y});const make=id=>{const c=cs.find(c=>c.id===id);return new paper.Path({closed:c.closed,segments:c.segments.map(s=>new paper.Segment(s.point,s.handleIn,s.handleOut))});};
 const serialize=c=>({...c,path:undefined,closed:c.path.closed,bounds:{x:c.path.bounds.x,y:c.path.bounds.y,width:c.path.bounds.width,height:c.path.bounds.height},area:c.path.area,segments:c.path.segments.map(s=>({point:P(s.point),handleIn:P(s.handleIn),handleOut:P(s.handleOut)}))});
 const results={};
 for(const role of ['handle','heart']){
  const cup=make('mug');const outer=make(role==='handle'?'handle':'big-heart');const inner=role==='handle'?make('handle-hole'):null;const filled=inner?outer.subtract(inner,{insert:false}):outer;const ideal=filled.subtract(cup,{insert:false});
  const guide=cup.clone();const state={contours:[{id:'part',isHole:false,path:outer,groupId:role},{id:'guide',isHole:false,path:guide},...(inner?[{id:'inner',isHole:true,parentId:'part',path:inner,groupId:role}]:[])],beginBatch(){},endBatch(){},setContours(c){this.contours=c},setSelectedContourIds(){},setOptimizedPath(){}};
  const hits=[...cup.getIntersections(outer).map(h=>({kind:'outer',point:h.point,cupOffset:h.offset,pathOffset:h.intersection.offset})),...(inner?cup.getIntersections(inner).map(h=>({kind:'inner',point:h.point,cupOffset:h.offset,pathOffset:h.intersection.offset})):[])].sort((a,b)=>a.cupOffset-b.cupOffset);
  const picks=hits.map(hit=>{const path=hit.kind==='outer'?outer:inner;const outside=[-.15,.15,-.1,.1].map(d=>path.getPointAt((hit.pathOffset+d+path.length)%path.length)).find(q=>!cup.contains(q));if(!outside)throw Error('Missing outside pick');const delta=role==='heart'?(hit.cupOffset<10?-.15:.15):(hits.indexOf(hit)%2===0?.15:-.15);return{kind:hit.kind,part:P(outside),guide:P(cup.getPointAt((hit.cupOffset+delta+cup.length)%cup.length)),intersection:P(hit.point)};});
  const operations=[];const cut=box=>{const edits=deleteSection(state.contours,new paper.Rectangle(new paper.Point(box[0],box[1]),new paper.Point(box[2],box[3])),false);operations.push({box,edited:edits.map(e=>e.source.id)});if(!edits.length)throw Error('Empty deletion');commitCadEdits(state,edits);};
  if(role==='handle'){
   cut([4.9,-9.1,10.45,-3.7]);
   cut([10.7,-6.85,10.78,-6.45]);
   cut([10.78,-6.85,10.90,-6.5]);
  }else{
   cut([7.4,-9.1,11.2,-3.8]);
   const t=(hits[0].pathOffset+hits[1].pathOffset)/2;const q=outer.getPointAt(t);cut([q.x-.08,q.y-.08,q.x+.08,q.y+.08]);
  }
  const afterDelete=state.contours.map(serialize);const trims=[];
  for(let n=0;n<picks.length;n++){
   const pair=picks[n];const firstPoint=n===1&&role==='handle'?pair.guide:pair.part;const secondPoint=n===1&&role==='handle'?pair.part:pair.guide;
   const a=pickCadPath(state.contours,new paper.Point(firstPoint),.12,true,undefined,true);const bb=a&&pickCadPath(state.contours,new paper.Point(secondPoint),.12,true,a,true);
   if(!a||!bb)throw Error(`Missing pick ${role} ${n}`);const edits=trimLines(a,bb,'trim-two',{shorter:false,pickedOnly:false});if(!commitCadEdits(state,edits))throw Error(`Trim failed ${role} ${n}`);trims.push({first:firstPoint,second:secondPoint,sources:[a.source.id,bb.source.id]});
  }
  const verification=state.contours.map(c=>({id:c.id,closed:c.path.closed,area:Math.abs(c.path.area),gap:c.path.firstSegment.point.getDistance(c.path.lastSegment.point)}));
  if(state.contours.length!==1)throw Error(`Extra paths ${role}: ${JSON.stringify(verification)}`);
  const fitted=state.contours[0].path;const difference=fitted.exclude(ideal,{insert:false});if(Math.abs(difference.area)>1e-6)throw Error(`Mismatch ${role}: ${difference.area}`);
  results[role]={operations,trims,afterDelete,final:state.contours.map(serialize),verification,differenceArea:Math.abs(difference.area),ideal:ideal.pathData};
 }
 return results;
},data.assembly);
await fs.writeFile('output/one-sip-v2/fit-plan.json',JSON.stringify(result,null,2));console.log(JSON.stringify(Object.fromEntries(Object.entries(result).map(([k,v])=>[k,{verification:v.verification,differenceArea:v.differenceArea}]))));
}finally{await b.close();}
