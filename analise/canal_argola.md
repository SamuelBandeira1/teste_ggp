# Canal da argola: conta de encaixe

Gerado por `analise/canal_argola.py` a partir das medidas de `modelos/biblia_final.py`.

- Arco do canal: raio 11.5 mm na linha de centro, bocas a 18 mm uma da outra na cabeça do livro, arco de 103° dentro da peça.
- Seção: gota de 3.8 mm de largura e 4.2 mm de altura (ponta para cima na impressão), centro a 3.8 mm da mesa.

## Que argola cabe

A argola de chaveiro (argola partida) tem duas voltas empilhadas, e as duas passam pelo canal. A conta põe o centro da argola no melhor lugar e mede o pior ponto do arco.

| Argola (diâmetro externo x fio) | Desvio do arco | Altura livre no canal | Duas voltas precisam de | Cabe? |
|---|---|---|---|---|
| 22 mm x fio 1.6 mm, volta de 0.9 mm | 0.35 mm | 3.05 mm | 1.8 mm (+0,2 de folga) | sim |
| 25 mm x fio 2.0 mm, volta de 1.0 mm | 0.00 mm | 3.30 mm | 2.0 mm (+0,2 de folga) | sim |
| 25 mm x fio 2.0 mm, volta de 1.2 mm | 0.00 mm | 3.30 mm | 2.4 mm (+0,2 de folga) | sim |
| 25 mm x fio 2.5 mm, volta de 1.2 mm | 0.06 mm | 2.75 mm | 2.4 mm (+0,2 de folga) | sim |
| 28 mm x fio 2.0 mm, volta de 1.1 mm | 0.30 mm | 2.77 mm | 2.2 mm (+0,2 de folga) | sim |
| 30 mm x fio 2.0 mm, volta de 1.1 mm | 1.16 mm | 0.00 mm | 2.2 mm (+0,2 de folga) | não |
| 30 mm x fio 2.5 mm, volta de 1.3 mm | 0.91 mm | 0.00 mm | 2.6 mm (+0,2 de folga) | não |
| 32 mm x fio 2.2 mm, volta de 1.2 mm | 2.06 mm | 0.00 mm | 2.4 mm (+0,2 de folga) | não |
| 25 mm x fio 1.6 mm, volta de 1.6 mm | 0.05 mm | 3.54 mm | 3.2 mm (+0,2 de folga) | sim |

## Quanto a argola precisa abrir para entrar

Ao girar a argola para dentro do canal, a volta que ainda não entrou fica por fora da capa. As voltas se afastam a espessura de capa entre o canal e a face, como quem coloca uma chave grossa.

- Passando pela frente: 2.2 mm (do fundo do canal até a face da frente).
- Passando pelo verso: 2.1 mm até a face do verso, mais 0.4 mm onde a volta cruza a moldura em relevo.
- Recomendação: passar pelo verso, onde um risco fica no preto e não no dourado da frente. Com abridor de argola (ou unha/moeda), como uma chave de 2,5 mm de espessura.

## Parede e força

- Parede entre o canal e a cabeça do livro: 2.4 mm no meio, afinando até as bocas.
- Essa parede é presa às capas por cima (1.5 mm) e por baixo (1.9 mm) ao longo de 21 mm de arco: 70 mm² trabalhando no plano das camadas.
- Ordem de grandeza da força para arrancar: 70 mm² x 15 MPa = 1054 N (~107 kgf). Conta grosseira, só para saber que a parede não é o elo fraco: a argola de aço abre antes. Puxão de bolso fica na casa de dezenas de newtons.
- A força puxa no plano das camadas (a argola fica deitada como a capa), que é a direção forte da peça impressa. Furo de cima para baixo puxaria pela emenda entre camadas.

