"""
Cartão que vai com o chaveiro Bíblia NFC: 60 x 90 mm, frente e verso, solto no saquinho junto com a peça.

Por que existe: no painel de clientes (docs/07), as seis pessoas travaram no mesmo ponto. O chaveiro não
se explica sozinho, ninguém sabe se o próprio celular tem NFC, e quem não tem fica com uma peça muda.
O cartão mostra onde encostar, avisa que não mexe no banco e traz um QR para quem não tem NFC.

Uso (gera embalagem/saida/cartao_<lote>.html; o PDF e a prévia saem de embalagem/imprimir_cartao.cjs):
  python3 embalagem/gerar_cartao.py --lote dia
  python3 embalagem/gerar_cartao.py --lote batizado-miguel --modo lembranca \
      --evento "Lembrança do Batizado" --nome Miguel --data "14 de dezembro de 2025"
Opções: --dominio meudominio.com.br (sem ele, o QR aponta para example.com e o cartão diz
"código de exemplo"), --ajuda "WhatsApp (85) 9xxxx-xxxx" (linha de ajuda no verso; sem ela, a linha some),
--sangria 2 (para gráfica: o fundo passa 2 mm do corte e a página fica com 64 x 94 mm),
--tema claro|escuro (padrão: claro, creme com azul, na lembrança; escuro, preto com dourado, no resto).
"""
import argparse
import html
import os

import segno

AQUI = os.path.dirname(os.path.abspath(__file__))

# desenho de onde encostar: costas do celular com o chaveiro encostado perto da câmera
DESENHO = """<svg class="desenho" viewBox="0 0 100 100" aria-hidden="true">
  <rect class="cel" x="24" y="4" width="46" height="92" rx="9" stroke-width="2.2"/>
  <rect class="tr" x="29.5" y="9.5" width="17" height="17" rx="4.5" fill="none" stroke-width="1.4"/>
  <circle class="tr" cx="34.8" cy="14.8" r="3" fill="none" stroke-width="1.2"/>
  <circle class="tr" cx="41.2" cy="21.2" r="3" fill="none" stroke-width="1.2"/>
  <circle class="arg" cx="51" cy="29" r="6.2" fill="none" stroke-width="1.5"/>
  <rect class="ch" x="50" y="30" width="22" height="30" rx="2" stroke-width="1.6"/>
  <rect class="tr" x="53.2" y="33.2" width="15.6" height="23.6" rx="0.8" fill="none" stroke-width="0.8"/>
  <path class="tr" d="M61 37.5v15M56.8 42h8.4" stroke-width="1.6" fill="none"/>
  <path class="tr" d="M77 38q4.5 7 0 14M82 34q8 11 0 22M87 30q11.5 15 0 30" stroke-width="1.6"
        fill="none" stroke-linecap="round"/>
</svg>"""


def qr_svg(url):
    q = segno.make(url, error="m")
    svg = q.svg_inline(dark="#17171a", light=None, border=2, omitsize=True)
    return svg.replace("<svg ", '<svg class="qr-svg" role="img" aria-label="Código QR" ', 1)


def frente(a):
    if a.modo == "lembranca":
        topo = (f'<p class="f-evento">{html.escape(a.evento.upper())}</p>'
                f'<p class="f-nome">{html.escape(a.nome)}</p>'
                f'<p class="f-data">{html.escape(a.data)}</p>')
        linha = "Encoste o celular no chaveiro para ver o recado e as fotos."
    else:
        topo = '<p class="f-titulo">PALAVRA<br>DE HOJE</p>'
        linha = "Encoste o celular no chaveiro e receba a Palavra do dia."
    return (f'<section class="lado frente {a.modo}"><div class="miolo"><div class="moldura"></div>'
            f'<div class="f-topo">{topo}</div>{DESENHO}'
            f'<p class="f-linha">{linha}</p></div></section>')


def verso(a, url, exemplo):
    ajuda = f'<p class="v-ajuda">Dúvida? {html.escape(a.ajuda)}</p>' if a.ajuda else ""
    nota = '<p class="v-exemplo">código de exemplo</p>' if exemplo else ""
    return f"""<section class="lado verso"><div class="miolo">
  <h2>COMO USAR</h2>
  <ol>
    <li>Desbloqueie o celular.</li>
    <li>Encoste as costas do celular no verso do chaveiro, o lado do símbolo, e espere 2 segundos. Não leu? Tente perto da câmera ou no meio.</li>
    <li>No iPhone, toque no aviso que aparece no alto da tela. No Android, a página abre sozinha, com o NFC ligado.</li>
  </ol>
  <div class="v-qr">
    <div class="qr">{qr_svg(url)}{nota}</div>
    <p><b>Não abriu?</b> Seu celular pode não ter NFC. Aponte a câmera para o código: abre a mesma página.</p>
  </div>
  <p class="v-seguranca">Precisa de internet. Só abre uma página: não mexe no seu banco nem nas suas senhas.</p>
  {ajuda}
</div></section>"""


CSS = """
@font-face { font-family: "Lora"; src: url("../../pagina_nfc/fontes/lora.woff2") format("woff2"); font-weight: 400 700; }
@font-face { font-family: "Lora"; src: url("../../pagina_nfc/fontes/lora-italico.woff2") format("woff2"); font-style: italic; }
@font-face { font-family: "Cinzel"; src: url("../../pagina_nfc/fontes/cinzel.woff2") format("woff2"); font-weight: 400 900; }
@page { size: __LARG__mm __ALT__mm; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: "Lora", Georgia, serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.lado { position: relative; width: __LARG__mm; height: __ALT__mm; overflow: hidden; page-break-after: always; break-after: page; }
/* miolo: o cartão no tamanho final (60 x 90 mm); em volta dele, a sangria, só com o fundo */
.miolo { position: absolute; left: __S__mm; top: __S__mm; width: 60mm; height: 90mm; }
.frente { background: #17171a; color: #f3ead6; text-align: center; }
.moldura { position: absolute; inset: 3mm; border: 0.35mm solid #d8b25a; border-radius: 1.6mm; }
.f-topo { position: absolute; left: 6mm; right: 6mm; top: 8.5mm; }
.f-titulo { margin: 0; font-family: "Cinzel", serif; font-weight: 700; font-size: 10.5pt; line-height: 1.25; letter-spacing: 0.8mm; color: #d8b25a; }
.f-evento { margin: 0 0 0.8mm; font-family: "Cinzel", serif; font-weight: 700; font-size: 6.6pt; letter-spacing: 0.45mm; color: #d8b25a; }
.f-nome { margin: 0; font-size: 18pt; font-weight: 600; line-height: 1.1; color: #f8f2e4; }
.f-data { margin: 0.8mm 0 0; font-size: 7.2pt; color: #e9dcb8; }
.desenho { position: absolute; left: 13mm; top: 25mm; width: 34mm; height: 34mm; }
.desenho .cel { fill: #26262b; stroke: #d8b25a; }
.desenho .ch { fill: #141416; stroke: #d8b25a; }
.desenho .tr { stroke: #d8b25a; }
.desenho .arg { stroke: #cfcfcf; }
.lembranca .desenho { top: 29mm; width: 30mm; height: 30mm; left: 15mm; }
.f-linha { position: absolute; left: 7mm; right: 7mm; bottom: 9mm; margin: 0; font-style: italic; font-size: 8pt;
           line-height: 1.35; color: #e9dcb8; }
.verso { background: #f8f2e4; color: #2b2622; }
.verso .miolo { padding: 7mm 5mm 0; }
.verso h2 { margin: 0 0 1.8mm; font-family: "Cinzel", serif; font-weight: 700; font-size: 7.8pt; letter-spacing: 0.6mm; color: #7a5c16; text-align: center; }
.verso ol { margin: 0; padding: 0; list-style: none; counter-reset: passo; }
.verso li { counter-increment: passo; position: relative; padding-left: 5mm; margin-bottom: 1.5mm; font-size: 7.4pt; line-height: 1.3; }
.verso li::before { content: counter(passo); position: absolute; left: 0; top: 0.2mm; width: 3.4mm; height: 3.4mm; border-radius: 50%;
                    background: #17171a; color: #d8b25a; font-family: "Cinzel", serif; font-weight: 700; font-size: 6.2pt;
                    line-height: 3.4mm; text-align: center; }
.v-qr { display: flex; gap: 2.6mm; align-items: center; margin-top: 2.6mm; padding-top: 2.6mm; border-top: 0.25mm solid #d9cfc2; }
.qr { flex: none; width: 20mm; text-align: center; }
.qr-svg { display: block; width: 20mm; height: 20mm; }
.v-exemplo { margin: 0.3mm 0 0; font-size: 4.8pt; color: #8a7f74; white-space: nowrap; }
.v-qr p { margin: 0; font-size: 7.2pt; line-height: 1.3; }
.v-seguranca { margin: 2.8mm 0 0; font-size: 6.6pt; line-height: 1.3; color: #5f5650; }
.v-ajuda { margin: 1mm 0 0; font-size: 6.6pt; color: #5f5650; }
/* tema claro: creme com azul, para lembrança de batizado e festa (no painel, o preto pareceu triste) */
body.claro .frente { background: #f8f2e4; color: #1f2a3a; }
body.claro .moldura { border-color: #2f63a8; }
body.claro .f-titulo, body.claro .f-evento { color: #2f63a8; }
body.claro .f-nome { color: #1f2a3a; }
body.claro .f-data, body.claro .f-linha { color: #46505e; }
body.claro .desenho .cel { fill: #ffffff; stroke: #2f63a8; }
body.claro .desenho .ch { fill: #ffffff; stroke: #2f63a8; }
body.claro .desenho .tr { stroke: #2f63a8; }
body.claro .desenho .arg { stroke: #8c939c; }
body.claro .verso h2 { color: #2f63a8; }
body.claro .verso li::before { background: #2f63a8; color: #ffffff; }
.so-previa { display: none; }
/* prévia: os dois lados e o chaveiro ao lado, como vão no saquinho */
body.previa { background: radial-gradient(ellipse at 50% 40%, #fcfaf6 0%, #efe8dd 60%, #e3dacd 100%);
              display: flex; gap: 10mm; justify-content: center; align-items: center; width: 200mm; height: 120mm; }
body.previa .lado { flex: none; box-shadow: 0 1.2mm 4mm rgba(40, 30, 20, 0.28); border-radius: 1.2mm; page-break-after: auto; }
body.previa .so-previa { display: block; }
body.previa .lado { width: 60mm; height: 90mm; }
body.previa .miolo { left: 0; top: 0; }
.chaveiro { flex: none; width: 93.5mm; margin: 0 -16mm 0 -24mm; }   /* 93,5 mm = tamanho real do recorte */
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lote", default="dia")
    ap.add_argument("--modo", default="dia", choices=["dia", "lembranca"])
    ap.add_argument("--dominio", default="")
    ap.add_argument("--evento", default="Lembrança")
    ap.add_argument("--nome", default="")
    ap.add_argument("--data", default="")
    ap.add_argument("--ajuda", default="")
    ap.add_argument("--tema", choices=["escuro", "claro"], default=None,
                    help="escuro (preto com dourado) ou claro (creme com azul); padrão: claro na lembrança, escuro no resto")
    ap.add_argument("--sangria", type=float, default=0.0,
                    help="mm de fundo além do corte, para gráfica (costuma ser 2 ou 3); 0 gera o cartão no tamanho final")
    a = ap.parse_args()
    css = (CSS.replace("__LARG__", f"{60 + 2 * a.sangria:g}").replace("__ALT__", f"{90 + 2 * a.sangria:g}")
           .replace("__S__", f"{a.sangria:g}"))

    tema = a.tema or ("claro" if a.modo == "lembranca" else "escuro")
    foto = "recorte_pendurado_branco.png" if tema == "claro" else "recorte_pendurado.png"
    exemplo = not a.dominio
    url = f"https://{a.dominio or 'example.com'}/t/{a.lote}"
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Cartão do chaveiro: {html.escape(a.lote)}</title>
<style>{css}</style>
<script>addEventListener('DOMContentLoaded', () => {{
  if (new URLSearchParams(location.search).has('previa')) document.body.classList.add('previa'); }});</script>
</head><body class="{tema}">
{frente(a)}
{verso(a, url, exemplo)}
<img class="so-previa chaveiro" src="../../prints/catalogo/{foto}" alt="">
</body></html>
"""
    os.makedirs(os.path.join(AQUI, "saida"), exist_ok=True)
    saida = os.path.join(AQUI, "saida", f"cartao_{a.lote}.html")
    with open(saida, "w", encoding="utf-8") as f:
        f.write(doc)
    print(saida, "| QR:", url, "(exemplo)" if exemplo else "",
          f"| página de {60 + 2 * a.sangria:g} x {90 + 2 * a.sangria:g} mm" + (f", com {a.sangria:g} mm de sangria" if a.sangria else ""))


if __name__ == "__main__":
    main()
