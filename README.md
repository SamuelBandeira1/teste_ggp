# Produto com NFC impresso em 3D

Trabalho sobre o chaveiro com NFC (suporte de celular, apontador, NFC) e alternativas, para imprimir numa Bambu Lab A1 Combo com AMS lite. A versão final pronta para imprimir é a Bíblia NFC: comece por `docs/05-biblia-final.md` e `producao/GUIA_IMPRESSAO.md`. O que os clientes simulados acharam, a conta de preço contra custo e o que fazer a seguir estão em `docs/07-painel-de-clientes.md`. Para rodar no seu computador, veja a última seção. O `CLAUDE.md` resume para o Claude Code onde o trabalho parou.

## Documentos

- `docs/01-ficha-critica-plano.md`: ficha do pedido, leitura crítica da ideia, direções possíveis, plano e benchmark (rodada 1).
- `docs/02-conceitos-rodada-2.md`: diagnóstico do seu modelo, os três conceitos, top 7 e veredito do conselho crítico, guia do teste impresso e o mínimo da página do NFC (rodada 2).
- `docs/03-conselho-rodada-2.md`: ata completa do conselho crítico da rodada 2, com os 31 achados.
- `docs/04-validacao-c2-e-aposta.md`: o C2 comparado com cada falha do seu modelo, o que ainda não está validado e a aposta de produto, com o teste que a confirma ou derruba.
- `docs/05-biblia-final.md`: a Bíblia NFC final, o que mudou em relação à sua peça, como ela é feita, o que foi conferido e o que falta testar.
- `docs/06-conselho-biblia-final.md`: conselho crítico da versão final, com os achados e o que foi corrigido.
- `docs/07-painel-de-clientes.md`: painel com 6 clientes simulados e um impressor simulado lendo o guia, preço contra custo, o que mudou, o que criar e o teste com gente de verdade.

## Produção

- `producao/LOTE_5_PRETO_BRANCO.md`: lote de 5 com capa preta e detalhes brancos, com o 3MF `biblia_nfc_A1_5x_preto_branco.3mf` (gerado com `python3 producao/gerar_3mf_bambu.py --copias 5 --detalhe-branco`).
- `producao/GUIA_IMPRESSAO.md`: passo a passo no Bambu Studio, teste da primeira peça e plano B.
- `producao/biblia_nfc_A1.3mf`: Bíblia NFC com as 7 partes já ligadas ao filamento 1 (preto) ou 2 (dourado). `producao/biblia_nfc_A1_paginas_douradas.3mf`: variação com páginas douradas.
- `producao/gerar_3mf_bambu.py`: gera os dois 3MF a partir das STLs (`python3 producao/gerar_3mf_bambu.py` e `--paginas-douradas`).

## Página do NFC, cartão e painel

- `pagina_nfc/`: a página que a tag abre, sem app: Palavra de hoje, lembrança de evento e igreja, com opções por lote em `lotes.json`. Com o servidor local ligado, abra `http://127.0.0.1:8765/pagina_nfc/?l=dia`, `?l=batizado-miguel`, `?l=celula-natal` ou `?l=igreja-vida-nova`. `node pagina_nfc/fotografar.cjs` refaz os prints. Detalhes em `pagina_nfc/LEIA.md`.
- `embalagem/`: cartão de 60 × 90 mm que vai no saquinho com o chaveiro (onde encostar, 3 passos, QR para quem não tem NFC). Gera PDF e prévia; ver `embalagem/LEIA.md`.
- `validacao/painel_clientes/`: roteiro do painel e as respostas de cada cliente simulado e do impressor simulado, sem edição.

## Modelos

- `modelos/biblia_final.py`: Bíblia NFC final, impressa de frente para a placa, com canal escondido para a argola no canto (entra pela lombada e sai na cabeça do livro) e símbolo NFC no verso. Medidas no topo do arquivo. Gera `modelos/biblia_final/` (uma STL por cor, já na posição de impressão, e o STEP).
- `modelos/tipografia.py` e `modelos/fontes/`: texto em 3D com a fonte Cinzel (licença OFL, uso comercial livre).
- `modelos/c1_biblia_bolso.py`: conceito 1, Bíblia de bolso com NFC (chaveiro).
- `modelos/c2_chaveiro_suporte.py`: conceito 2, chaveiro que vira suporte de celular em paisagem.
- `modelos/c3_atril_mesa.py`: conceito 3, atril de mesa com NFC, celular em retrato. Gera também o cupom de teste do berço.
- `modelos/stl_limpo.py`: exporta e limpa os STLs para saírem fechados.
- Pastas `modelos/c1_biblia_bolso/`, `modelos/c2_chaveiro_suporte/` e `modelos/c3_atril_mesa/`: um STL por cor e um STEP por conceito. O `_tag.stl` só serve para o render.

Os modelos usam CadQuery. Rodar, por exemplo: `python3 modelos/c2_chaveiro_suporte.py`.

## Análises

- `analise/estabilidade_suporte.py` e `.md`: conta de estabilidade do suporte de celular (rodada 1). Rodar `python3 analise/estabilidade_suporte.py > analise/estabilidade_suporte.md`.
- `analise/estabilidade_conceitos.py` e `.md`: conta de estabilidade do C2 e do C3 com três celulares, incluindo o C2 de lado (rodada 2). Rodar `python3 analise/estabilidade_conceitos.py > analise/estabilidade_conceitos.md`.
- `analise/tracos_finos.py`: o que some da arte da Bíblia final com linha de 0,42 e 0,50 mm. Gera `.md` e `.png`.
- `analise/canal_argola.py`: que argolas cabem no canal do canto, quanto abrem para entrar e quanto material segura a argola. Gera `analise/canal_argola.md`.
- `analise/fatiar_prusa.py`: fatia a Bíblia final no PrusaSlicer (o Bambu Studio não roda aqui) e confere pausa, pontes, trocas de cor, gramas e tempo. Gera `analise/fatiamento.md` e as imagens das camadas.
- `analise/piso_custo.py`: piso de custo (tag e filamento) e quanto sobra em cada faixa de preço do painel. Gera `analise/piso_custo.md`.

## Prints

- `prints/biblia_final/`: renders da Bíblia NFC final e a comparação com a sua peça (`antes_e_agora.png`).
- `prints/catalogo/`: seis fotos quadradas de catálogo, sem texto técnico, e dois recortes com fundo transparente para montar post: `recorte_pendurado.png` (preto com dourado) e `recorte_pendurado_branco.png` (branco com azul).
- `prints/pagina_nfc/`: a primeira tela e a página inteira de cada lote da página do NFC.
- `prints/proposta/`: a proposta em uma imagem e a comparação do seu suporte com o C2.
- `prints/conceitos/`: renders dos três conceitos e do cupom.
- `prints/benchmark/`: ZOX e Logos Tap, referências da rodada 1.
- `render/`: página em three.js e roteiro que gera os prints. Precisa de `npm install` dentro de `render/` e de um servidor local na raiz do repositório (`python3 -m http.server 8765 --bind 127.0.0.1`). Depois: `node render/rodar.cjs render/cenas_c1.cjs prints/conceitos`. Para a Bíblia final: `node render/rodar.cjs render/cenas_final.cjs prints/biblia_final` (a placa da mesa vem de `render/placa_render.stl`). Para o catálogo: `node render/rodar.cjs render/cenas_catalogo.cjs prints/catalogo` (o cartão de banco da foto de escala vem de `render/cartao_render.stl` e `render/cartao_chip_render.stl`; a tela do celular usa `prints/pagina_nfc/tela_palavra_do_dia.png`).

## Clientes

- `clientes/manjar_do_porto/`: placa de bancada com NFC do restaurante Manjar do Porto (frente com a logo em 4 cores e base inclinada). Guia e 3MF na pasta; ver `clientes/manjar_do_porto/LEIA.md`. Render: `node render/rodar.cjs render/cenas_manjar.cjs clientes/manjar_do_porto/prints`. Rodada 2, três conceitos com relevo e fundo preto para escolher: `clientes/manjar_do_porto/CONCEITOS.md`. Rodada 3, peça de pé com cara de troféu (louro e talheres, leme): `clientes/manjar_do_porto/TROFEUS.md`. Rodada 4, o leme levado mais longe (âncora e mar; leme que gira): `clientes/manjar_do_porto/RODADA4.md`.

## Rodar no seu computador

Rodou com Python 3.13 e Node 22. Na raiz do repositório:

```
pip install -r requirements.txt
npm install
npm install --prefix render
npx playwright install chromium
```

No Windows, troque `python3` por `python` nos comandos deste arquivo. O PrusaSlicer só é preciso para `analise/fatiar_prusa.py`.
