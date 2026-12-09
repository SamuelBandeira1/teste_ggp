// Renderiza as cenas de um arquivo de cenas e salva PNGs.
// Uso: node render/rodar.cjs render/cenas_c1.cjs prints/conceitos   (servidor local na porta 8765)
// Filtro opcional: SO=hero node render/rodar.cjs ...
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const [, , arquivoCenas, saida] = process.argv;
const cenas = require(path.resolve(arquivoCenas));

(async () => {
  const browser = await chromium.launch({
    args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'],
  });
  fs.mkdirSync(saida, { recursive: true });
  for (const c of cenas) {
    if (process.env.SO && !c.name.includes(process.env.SO)) continue;
    const ctx = await browser.newContext({
      viewport: c.viewport || { width: 1400, height: 1000 },
      deviceScaleFactor: c.dpr || 2,
    });
    const page = await ctx.newPage();
    page.on('pageerror', e => console.log('pageerror:', e.message));
    page.on('console', m => { if (m.type() === 'error') console.log('console:', m.text()); });
    await page.addInitScript(s => { window.SCENE = s; }, c.scene);
    await page.goto('http://127.0.0.1:8765/render/render.html');
    await page.waitForFunction(() => window.__ready === true, null, { timeout: 240000 });
    await page.waitForTimeout(400);
    const erro = await page.evaluate(() => window.__error);
    if (erro) console.log(c.name, 'ERRO', erro);
    await page.screenshot({ path: path.join(saida, c.name + '.png'), omitBackground: !!c.scene.transparente });
    console.log('ok', c.name);
    await ctx.close();
  }
  await browser.close();
})();
