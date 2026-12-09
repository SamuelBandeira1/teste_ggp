# Canal da argola: conta de encaixe

Gerado por `analise/canal_argola.py` a partir das medidas de `modelos/biblia_final.py`.

- Arco do canal: raio 11.5 mm na linha de centro. Boca da lombada a 7.5 mm do topo do livro; boca da cabeça a 6.3 mm da lombada. Corda de 9.3 mm e arco de 48° (9.6 mm) dentro da peça.
- Seção: gota de 3.8 mm de largura e 4.2 mm de altura (ponta para cima na impressão), centro a 3.8 mm da mesa.

## Que argola cabe

A argola de chaveiro (argola partida) tem duas voltas empilhadas, e as duas passam pelo canal. A conta põe o centro da argola no melhor lugar e mede o pior ponto do arco. Como o arco no canto é curto, argola de outro diâmetro desvia pouco dele.

| Argola (diâmetro externo x fio) | Desvio do arco | Altura livre no canal | Duas voltas precisam de | Cabe? |
|---|---|---|---|---|
| 20 mm x fio 1.6 mm, volta de 0.8 mm | 0.51 mm | 2.76 mm | 1.6 mm (+0,2 de folga) | sim |
| 20 mm x fio 2.0 mm, volta de 1.0 mm | 0.71 mm | 1.67 mm | 2.0 mm (+0,2 de folga) | não |
| 22 mm x fio 1.6 mm, volta de 0.9 mm | 0.07 mm | 3.51 mm | 1.8 mm (+0,2 de folga) | sim |
| 22 mm x fio 2.0 mm, volta de 1.0 mm | 0.08 mm | 3.17 mm | 2.0 mm (+0,2 de folga) | sim |
| 25 mm x fio 2.0 mm, volta de 1.0 mm | 0.00 mm | 3.30 mm | 2.0 mm (+0,2 de folga) | sim |
| 25 mm x fio 2.0 mm, volta de 1.2 mm | 0.00 mm | 3.30 mm | 2.4 mm (+0,2 de folga) | sim |
| 25 mm x fio 2.5 mm, volta de 1.2 mm | 0.01 mm | 2.84 mm | 2.4 mm (+0,2 de folga) | sim |
| 28 mm x fio 1.6 mm, volta de 0.9 mm | 0.07 mm | 3.51 mm | 1.8 mm (+0,2 de folga) | sim |
| 28 mm x fio 2.0 mm, volta de 1.1 mm | 0.06 mm | 3.20 mm | 2.2 mm (+0,2 de folga) | sim |
| 28 mm x fio 2.5 mm, volta de 1.3 mm | 0.05 mm | 2.77 mm | 2.6 mm (+0,2 de folga) | apertado |
| 30 mm x fio 2.0 mm, volta de 1.1 mm | 0.65 mm | 1.89 mm | 2.2 mm (+0,2 de folga) | não |
| 30 mm x fio 2.5 mm, volta de 1.3 mm | 0.40 mm | 1.89 mm | 2.6 mm (+0,2 de folga) | não |
| 32 mm x fio 2.2 mm, volta de 1.2 mm | 1.55 mm | 0.00 mm | 2.4 mm (+0,2 de folga) | não |
| 35 mm x fio 2.5 mm, volta de 1.3 mm | 2.90 mm | 0.00 mm | 2.6 mm (+0,2 de folga) | não |
| 25 mm x fio 1.6 mm, volta de 1.6 mm | 0.01 mm | 3.60 mm | 3.2 mm (+0,2 de folga) | sim |

## Quanto a argola precisa abrir para entrar

Ao girar a argola para dentro do canal, a volta que ainda não entrou fica por fora da capa. As voltas se afastam a espessura de capa entre o canal e a face, como quem coloca uma chave grossa.

- Passando pela frente: 2.2 mm (do fundo do canal até a face da frente).
- Passando pelo verso: 2.1 mm até a face do verso, mais 0.4 mm onde a volta cruza a moldura em relevo.
- Recomendação: passar pelo verso, onde um risco fica no preto e não no dourado da frente. Com abridor de argola (ou unha/moeda), como uma chave de 2,5 mm de espessura.

## Parede e força

- Canto que a argola abraça: 4.1 mm de material entre o canal e a quina (lombada com cabeça), afinando até as bocas.
- Esse canto é preso às capas por cima (1.5 mm) e por baixo (1.9 mm) ao longo de 10 mm de arco: 33 mm² trabalhando no plano das camadas.
- Ordem de grandeza da força para arrancar: 33 mm² x 15 MPa = 491 N (~50 kgf). Conta grosseira, só para saber que o canto não é o elo fraco: a argola de aço abre antes. Puxão de bolso fica na casa de dezenas de newtons.
- A força puxa no plano das camadas (a argola fica deitada como a capa), que é a direção forte da peça impressa. Furo de cima para baixo puxaria pela emenda entre camadas.

