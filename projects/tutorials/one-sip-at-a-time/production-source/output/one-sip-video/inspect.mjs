import{chromium}from'@playwright/test';
const b=await chromium.launch({headless:true,args:['--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1440,height:900}});await p.goto('http://127.0.0.1:5178/?workflow=2D_PARTS');await p.getByRole('button',{name:'Generate Path',exact:false}).waitFor();await p.locator('[data-tour-dropdown="file"]').click();
const chooser=p.waitForEvent('filechooser');await p.getByText('Load Project',{exact:true}).click();await(await chooser).setFiles('output/one-sip-video/assembly.foamcut');await p.waitForTimeout(2000);
console.log((await p.getByRole('button').all()).length);
console.log(await p.getByRole('button').evaluateAll(els=>els.map(e=>({label:e.getAttribute('aria-label'),title:e.getAttribute('title'),text:e.textContent})).filter(x=>/select|point|shape|zoom|draft|panel|text|circle|download/i.test(JSON.stringify(x)))));
await p.screenshot({path:'output/one-sip-video/inspect-assembly.png'});await b.close();
