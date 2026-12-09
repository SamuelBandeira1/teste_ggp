# Produto com NFC impresso em 3D

Trabalho em andamento sobre o chaveiro com NFC (suporte de celular, apontador, NFC) e alternativas, para imprimir numa Bambu Lab A1 Combo com AMS lite.

## Documentos

- `docs/01-ficha-critica-plano.md`: ficha do pedido, leitura crítica da ideia, direções possíveis, plano e benchmark (rodada 1).
- `docs/02-conceitos-rodada-2.md`: diagnóstico do seu modelo, os três conceitos, top 7 e veredito do conselho crítico, guia do teste impresso e o mínimo da página do NFC (rodada 2). Comece por aqui.
- `docs/03-conselho-rodada-2.md`: ata completa do conselho crítico da rodada 2, com os 31 achados.
- `docs/04-validacao-c2-e-aposta.md`: o C2 comparado com cada falha do seu modelo, o que ainda não está validado e a aposta de produto, com o teste que a confirma ou derruba.

## Modelos

- `modelos/c1_biblia_bolso.py`: conceito 1, Bíblia de bolso com NFC (chaveiro).
- `modelos/c2_chaveiro_suporte.py`: conceito 2, chaveiro que vira suporte de celular em paisagem.
- `modelos/c3_atril_mesa.py`: conceito 3, atril de mesa com NFC, celular em retrato. Gera também o cupom de teste do berço.
- `modelos/stl_limpo.py`: exporta e limpa os STLs para saírem fechados.
- Pastas `modelos/c1_biblia_bolso/`, `modelos/c2_chaveiro_suporte/` e `modelos/c3_atril_mesa/`: um STL por cor e um STEP por conceito. O `_tag.stl` só serve para o render.

Os modelos usam CadQuery. Rodar, por exemplo: `python3 modelos/c2_chaveiro_suporte.py`.

## Análises

- `analise/estabilidade_suporte.py` e `.md`: conta de estabilidade do suporte de celular (rodada 1). Rodar `python3 analise/estabilidade_suporte.py > analise/estabilidade_suporte.md`.
- `analise/estabilidade_conceitos.py` e `.md`: conta de estabilidade do C2 e do C3 com três celulares, incluindo o C2 de lado (rodada 2). Rodar `python3 analise/estabilidade_conceitos.py > analise/estabilidade_conceitos.md`.

## Prints

- `prints/proposta/`: a proposta em uma imagem e a comparação do seu suporte com o C2.
- `prints/conceitos/`: renders dos três conceitos e do cupom.
- `prints/benchmark/`: ZOX e Logos Tap, referências da rodada 1.
- `render/`: página em three.js e roteiro que gera os prints. Precisa de `npm install` dentro de `render/` e de um servidor local na raiz do repositório (`python3 -m http.server 8765 --bind 127.0.0.1`). Depois: `node render/rodar.cjs render/cenas_c1.cjs prints/conceitos`.
