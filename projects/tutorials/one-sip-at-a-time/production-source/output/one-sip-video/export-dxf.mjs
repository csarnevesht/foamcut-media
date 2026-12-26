import fs from 'node:fs';
const data=JSON.parse(fs.readFileSync('output/one-sip-video/geometry.json','utf8'));
for(const kind of ['assembly','cutting']){
 const lines=['0','SECTION','2','HEADER','9','$ACADVER','1','AC1015','9','$INSUNITS','70','1','0','ENDSEC','0','SECTION','2','ENTITIES'];
 for(const contour of data[kind]){
  const points=[];const ss=contour.segments;
  for(let i=0;i<ss.length;i++){
   const a=ss[i],b=ss[(i+1)%ss.length];
   const cp=[a.point,{x:a.point.x+a.handleOut.x,y:a.point.y+a.handleOut.y},{x:b.point.x+b.handleIn.x,y:b.point.y+b.handleIn.y},b.point];
   for(let n=0;n<20;n++){const t=n/20,u=1-t;points.push({x:u*u*u*cp[0].x+3*u*u*t*cp[1].x+3*u*t*t*cp[2].x+t*t*t*cp[3].x,y:u*u*u*cp[0].y+3*u*u*t*cp[1].y+3*u*t*t*cp[2].y+t*t*t*cp[3].y});}
  }
  lines.push('0','LWPOLYLINE','100','AcDbEntity','8',contour.groupId,'100','AcDbPolyline','90',String(points.length),'70','1');
  for(const q of points)lines.push('10',q.x.toFixed(7),'20',(-q.y).toFixed(7));
 }
 lines.push('0','ENDSEC','0','EOF');fs.writeFileSync(`output/one-sip-video/one-sip-${kind}.dxf`,lines.join('\n')+'\n');
}
console.log('Exported editable assembly and separated-cutting DXF files.');
