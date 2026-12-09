// Gera o PDF de impressão (60 x 90 mm, ou maior se o HTML foi gerado com --sangria; frente e verso) e a prévia em PNG de um cartão do chaveiro.
// Uso (servidor local na raiz do repositório, porta 8765):
//   node embalagem/imprimir_cartao.cjs dia batizado-miguel
const { chromium } = require('playwright');
const path = require('path');

const lotes = process.argv.slice(2);
const SAIDA = path.join(__dirname, 'saida');

(async () => {
  const browser = await chromium.launch();
  for (const lote of lotes) {
    const url = `http://127.0.0.1:8765/embalagem/saida/cartao_${lote}.html`;
    const erros = [];

    // PDF: uma página por lado, no tamanho do cartão, com as cores de fundo
    const pdf = await browser.newPage();
    pdf.on('pageerror', e => erros.push(e.message));
    await pdf.goto(url);
    await pdf.evaluate(() => document.fonts.ready);
    await pdf.pdf({ path: path.join(SAIDA, `cartao_${lote}.pdf`), width: '60mm', height: '90mm',
                    printBackground: true, preferCSSPageSize: true });
    await pdf.close();

    // prévia: os dois lados e o chaveiro ao lado, como vão no saquinho (200 x 120 mm)
    const ctx = await browser.newContext({ viewport: { width: 756, height: 454 }, deviceScaleFactor: 2.5 });
    const p = await ctx.newPage();
    p.on('pageerror', e => erros.push(e.message));
    await p.goto(url + '?previa');
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(SAIDA, `previa_${lote}.png`) });
    const transborda = await p.evaluate(() => [...document.querySelectorAll('.miolo > *:not(.moldura)')]
      .filter(e => e.scrollHeight > e.clientHeight + 1 || e.getBoundingClientRect().bottom > e.closest('.miolo').getBoundingClientRect().bottom + 0.5)
      .map(e => e.getAttribute('class')));
    console.log(lote, erros.length ? 'ERROS: ' + erros.join(' | ') : 'sem erro', '| passa da borda:', transborda.length ? transborda.join(', ') : 'nada');
    await ctx.close();
  }
  await browser.close();
})();
