// Fotografa a página do NFC como num celular (390 x 844, tela de 2x): a primeira tela e a página inteira.
// Precisa do servidor local na raiz do repositório: python3 -m http.server 8765 --bind 127.0.0.1
// Uso: node pagina_nfc/fotografar.cjs [lote ...]   (sem lote, fotografa todos os de NOMES)
// Saída: prints/pagina_nfc/tela_<nome>.png e pagina_<nome>_inteira.png
const path = require('path');
const { chromium } = require('playwright');

const NOMES = {
  'dia': 'palavra_do_dia',
  'batizado-miguel': 'lembranca_batizado',
  'celula-natal': 'lembranca_celula',
  'igreja-vida-nova': 'igreja',
};
const SAIDA = path.join(__dirname, '..', 'prints', 'pagina_nfc');

(async () => {
  const pedidos = process.argv.slice(2);
  const lotes = pedidos.length ? pedidos : Object.keys(NOMES);
  const navegador = await chromium.launch();
  for (const lote of lotes) {
    const nome = NOMES[lote] || lote;
    const pagina = await navegador.newPage({
      viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true,
    });
    // simula quem já encostou ontem e anteontem, para o print mostrar o contador de dias seguidos
    await pagina.addInitScript(() => {
      const d = new Date(); d.setDate(d.getDate() - 1);
      const chave = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
      localStorage.setItem('bnfc_ultimo', chave);
      localStorage.setItem('bnfc_seq', '2');
    });
    const erros = [];
    pagina.on('pageerror', (e) => erros.push(e.message));
    pagina.on('console', (m) => { if (m.type() === 'error') erros.push(m.text()); });
    await pagina.goto(`http://127.0.0.1:8765/pagina_nfc/?l=${lote}`, { waitUntil: 'networkidle' });
    await pagina.waitForSelector('#conteudo > *');
    await pagina.evaluate(() => document.fonts.ready);
    await pagina.screenshot({ path: path.join(SAIDA, `tela_${nome}.png`) });
    await pagina.screenshot({ path: path.join(SAIDA, `pagina_${nome}_inteira.png`), fullPage: true });
    const largura = await pagina.evaluate(() => document.documentElement.scrollWidth);
    console.log(lote, erros.length ? 'ERROS: ' + erros.join(' | ') : 'sem erro',
      '| largura', largura, largura > 390 ? '(estoura)' : 'ok');
    await pagina.close();
  }
  await navegador.close();
})();
