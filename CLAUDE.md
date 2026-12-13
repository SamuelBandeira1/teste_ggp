# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## O projeto

Chaveiro Bíblia NFC impresso em 3D, do Samuel: ao encostar o celular, a tag dentro da peça abre uma página com um versículo. O Samuel imprime numa Bambu Lab A1 Combo com AMS lite que fica com ele, o Matheus cuida dos leads e o Vitu, do Instagram. O repositório inteiro está em português. O `README.md` descreve cada pasta, e `docs/01` a `docs/07` contam as rodadas em ordem.

## Onde o trabalho parou (09/12/2026)

Atualize esta seção ao fechar cada rodada.

- A peça final está pronta para fatiar: STLs por cor e STEP em `modelos/biblia_final/`, os dois 3MF em `producao/` e o passo a passo de impressão em `producao/GUIA_IMPRESSAO.md`.
- O repositório está atrás do PC do Samuel: lá a v3 foi impressa em 11/12 (letras quebradas) e existe uma v4 aprovada em 12/12 (letras mais grossas, orelhinha da argola, 3 peças, sem pausa). A v4 não está no repositório.
- O lote de 5 em preto e branco do repositório (`producao/biblia_nfc_A1_5x_preto_branco.3mf`, 13/12/2026) usa o modelo anterior à v4: está desatualizado. As tags não devem ser gravadas antes de existir domínio. O Bambu Studio nunca abriu os 3MF; o fatiamento foi conferido no PrusaSlicer (`analise/fatiamento.md`).
- Ainda não existe domínio. Sem `--dominio`, o QR do cartão aponta para `example.com`.
- A última rodada foi um painel com 6 clientes simulados e um agente no papel de quem imprime (`docs/07-painel-de-clientes.md`). Ninguém comprou de primeira; todos travaram em "onde encosta" e "meu celular tem NFC?". Os caminhos mais fortes são o kit de igreja com logo e o presente embalado. Os clientes eram agentes, não pessoas: as faixas de preço não valem como pesquisa de mercado.
- Os próximos passos estão no `docs/07`, nas seções "O que criar agora, em ordem" e "O que falta de cada pessoa". O primeiro depende do domínio, que o Samuel ainda não escolheu.

## Como as partes se ligam

- A tag guarda `<domínio>/t/<lote>`. A hospedagem redireciona para a página com `?l=<lote>` (a regra está em `pagina_nfc/LEIA.md`). O `pagina_nfc/app.js` busca o lote em `pagina_nfc/lotes.json` e monta a página: modo `dia` ou `lembranca`, e opções como `sequencia`, `marca`, `palavraDoDia`, `logo` e `versiculoTitulo`.
- O cartão da embalagem (`embalagem/gerar_cartao.py`) põe no QR o mesmo `<domínio>/t/<lote>`. O lote do cartão tem de ser o mesmo da tag.
- As medidas da peça ficam no topo de `modelos/biblia_final.py`. `analise/canal_argola.py`, `analise/tracos_finos.py` e `analise/fatiar_prusa.py` importam esse arquivo. Quando uma medida muda, gere de novo a peça, as análises, os 3MF e os renders, e confira o guia.
- Os renders são uma página three.js (`render/render.html`) aberta pelo Playwright. O `render/rodar.cjs` recebe um arquivo de cenas (`render/cenas_*.cjs`) e a pasta de saída. A foto de catálogo com o celular usa `prints/pagina_nfc/tela_palavra_do_dia.png` como tela.

## Instalar e rodar

Rodou com Python 3.13 e Node 22. Instalação, uma vez, na raiz:

```
pip install -r requirements.txt
npm install
npm install --prefix render
npx playwright install chromium
```

Render, cartão e prints da página precisam do servidor local ligado na raiz: `python3 -m http.server 8765 --bind 127.0.0.1`. No Windows, troque `python3` por `python`.

| O quê | Comando |
|---|---|
| Peça (STLs e STEP) | `python3 modelos/biblia_final.py` |
| 3MF do Bambu | `python3 producao/gerar_3mf_bambu.py` (e `--paginas-douradas`) |
| Renders | `node render/rodar.cjs render/cenas_final.cjs prints/biblia_final` |
| Cartão | `python3 embalagem/gerar_cartao.py --lote dia` e depois `node embalagem/imprimir_cartao.cjs dia` |
| Prints da página | `node pagina_nfc/fotografar.cjs` |
| Argolas que cabem no canal | `python3 analise/canal_argola.py` |
| Custo mínimo | `python3 analise/piso_custo.py` |
| Fatiamento | `python3 analise/fatiar_prusa.py` (chama `prusa-slicer` pela linha de comando) |

Para gerar uma cena só: `SO=<parte do nome> node render/rodar.cjs ...`. No PowerShell, rode `$env:SO="<parte do nome>"` antes do comando.

Não há teste automatizado. A conferência é rodar o script e ler a saída: cada análise grava um `.md` em `analise/`, o `fotografar.cjs` avisa erro no console e página mais larga que 390 px, e o `imprimir_cartao.cjs` avisa texto passando da borda.

## Regras aprendidas

- Medida de geometria sai do modelo (parâmetro ou medição no CadQuery), nunca do render. A tag do render tem 0,2 mm; o bolso real vai de 1,0 a 1,4 mm de altura na impressão.
- Tag de no máximo 0,4 mm de espessura. A pausa para pôr a tag é na camada 8 (1,60 mm).
- Toda faixa afirmada num documento, como a das argolas que cabem no canal, precisa das pontas calculadas. Para argolas, em `analise/canal_argola.py`.
- Número dado por agente (cliente simulado, impressor simulado) se confere no modelo antes de mudar a peça.
- Contagem ou citação de cliente do painel sai de busca em `validacao/painel_clientes/respostas/`, não de memória.
- A Bíblia Livre tem licença CC BY 3.0 Brasil. Licença se confere na página da fonte.
- A cor da peça e do cartão segue a ocasião: batizado e lembrança em claro (creme com azul), não em preto.
- Texto para leigo não usa a palavra "dados": diz o que a página faz e o que não faz.
- Nada vai para cliente sem o ok do Samuel.

## Como o Samuel trabalha

- Quer crítica direta, sem elogio.
- Quer print de cada peça, página ou ideia nova.
- Usa as skills equipe-nfc-3d, conselho-critico, checagem-de-entrega e escrita-direta-pt-br quando estão instaladas.
