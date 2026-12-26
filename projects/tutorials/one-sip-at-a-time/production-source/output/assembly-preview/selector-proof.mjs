import { chromium } from '@playwright/test';
import fs from 'node:fs/promises';
import { unzipSync, strFromU8 } from 'fflate';
const project = strFromU8(unzipSync(await fs.readFile('output/assembly-preview/coffee-display-assembled.foamcut'))['project.json']);
const browser = await chromium.launch({args:['--enable-webgl','--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
try {
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  page.setDefaultTimeout(15000);
  await page.addInitScript(() => {
    localStorage.setItem('foamcut-experience-mode','standard');
    localStorage.setItem('foamcut-experience-user-chosen','1');
  });
  await page.goto('http://127.0.0.1:5178/?workflow=2D_PARTS');
  await page.waitForFunction(() => !!window.foamCutStore && !!window.paper?.project);
  await page.evaluate(async json => {
    const { applyProjectFromJson } = await import('/src/utils/projectFile.ts');
    const { useExperienceStore } = await import('/src/state/experienceStore.ts');
    useExperienceStore.getState().setGuideCardsMode('off');
    applyProjectFromJson(json, window.foamCutStore);
  }, project);
  await page.getByRole('button', {name:'Open panels',exact:true}).click();
  const expand = page.getByRole('button', {name:'Expand 3D preview',exact:true});
  if (await expand.isVisible()) await expand.click();
  await page.getByRole('button', {name:'Assembled',exact:true}).click();
  const picker = page.getByRole('region', {name:'Choose shapes for Assembled preview'});
  await picker.scrollIntoViewIfNeeded();
  await page.screenshot({path:'output/assembly-preview/shape-selector.png'});
} finally { await browser.close(); }
