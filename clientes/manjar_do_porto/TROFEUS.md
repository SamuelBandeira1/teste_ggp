# Placa do Manjar do Porto, rodada 3: peça de pé com cara de troféu

O Samuel achou fracos os conceitos da rodada 2 (arco e medalhão): faltava identidade. A referência agora são quatro peças impressas pelo grupo dele: o troféu "Elmo de Aço", o troféu "Saqueadores", o troféu de futebol e as medalhas "Nossa Arena". O que elas têm em comum, e o que esta rodada copia:

- silhueta recortada no contorno do emblema, com coisas saindo da forma (louros, armas cruzadas, pontas, faixas);
- contorno fino em cor de contraste em volta da peça inteira;
- três ou quatro alturas de relevo;
- placa ou faixa de texto com letra grossa, sobreposta à base do emblema;
- pedestal separado, preto, em degraus chanfrados, com filete de cor;
- preto de base e duas cores fortes;
- de 20 a 35 cm de pé.

Elementos do restaurante, em vez de elementos de campeonato: a folha de louro é tempero de cozinha, garfo e colher vêm da própria logo, o chapéu é o do chef e o leme e as ondas são o "Porto".

## Os dois conceitos

| | Louro e talheres | Leme |
|---|---|---|
| Frente | 177 x 198 mm | 197 x 210 mm |
| De pé no pedestal | 212 mm | 225 mm |
| Saindo da forma | ramos de louro dos dois lados, colher e garfo cruzados atrás, chapéu do chef por cima do anel | leme com os 8 pinos para fora, pontas da faixa, ondas |
| Texto | placa com pontas chanfradas: ícone do NFC, "CARDÁPIO" alto e "APROXIME O CELULAR" | faixa curva com as pontas dobradas, mesmo texto |
| Cores | preto, amarelo (contorno, louro, talheres, filete) e branco (logo e texto) | preto, branco (contorno, filete, logo e texto) e amarelo (leme, faixa, ondas) |

Os dois usam o mesmo pedestal: 184 x 86 mm embaixo, dois degraus chanfrados e 29 mm de altura. O filete de cor é uma fatia inteira na base de cada degrau, então custa duas trocas de cor por filete. A frente entra 10 mm num rasgo inclinado 12° para trás.

## Como a frente é impressa

De costas para a mesa, com o relevo por cima. A troca de cor segue a altura:

| Altura | O quê | Cores |
|---|---|---|
| 0 a 2,0 mm | contorno: a silhueta com 2,5 mm a mais | uma só |
| 2,0 a 4,0 mm | corpo preto; bolso da tag de 3,4 a 3,8 mm | preto |
| 4,0 a 5,2 mm | louro, leme, anéis, molduras, texto pequeno, ícone | amarelo e branco |
| 5,2 a 6,4 mm | "Manjar", chapéu e "CARDÁPIO" | branco |

A tag fica presa dentro da peça, atrás do ícone do celular. A impressão pausa no começo da camada de 4,0 mm para pôr a tag. Na frente dela ficam 0,2 mm de preto mais 1,2 mm de ícone: no máximo 1,4 mm de plástico.

## Custo de material e tempo de máquina

| Conjunto (frente + pedestal) | Trocas de cor | Filamento com purga | Filamento + tag | Tempo de máquina |
|---|---|---|---|---|
| Louro e talheres | 11 | 187 a 192 g | R$ 21,09 a R$ 31,26 | 5h08 a 5h16 |
| Leme | 11 | 197 a 202 g | R$ 22,06 a R$ 32,72 | 5h23 a 5h31 |

A frente pesa de 80 a 90 g e leva cerca de 3h; o pedestal pesa 105 g e leva cerca de 2h. Para comparar: o medalhão da rodada 2 dava 116 a 125 g e 3h. Como cada cor fica numa faixa de altura, a frente troca de cor só 8 vezes, menos que o medalhão (16). O pedestal é mais da metade do material: se precisar baratear, dá para fazê-lo oco por baixo.

Detalhes em `trofeus/custo.md`. Fatiado no PrusaSlicer, com as mesmas premissas da rodada 2: PLA de R$ 100 a R$ 150 o kg, e de 0,2 a 0,7 g e de 0,75 a 1,5 min por troca de cor, até o Ricardo passar o número do Bambu Studio.

## O que foi conferido

- Todas as malhas saem fechadas (`trofeus/medidas.md`).
- Plástico na frente da tag: até 1,4 mm nos dois.
- Traços finos: nenhum detalhe perde mais que 0,7 mm² numa linha de 0,42 mm.
- Estabilidade (densidade igual nas duas peças, aproximação): os dois só tombam com a mesa inclinada mais de 45°.
- A frente cabe na mesa de 256 mm do A1, com sobra de 59 mm ou mais para a torre de purga.

## O que não foi conferido

- Nada foi impresso, e o fatiamento não foi feito no Bambu Studio.
- A leitura da tag num celular de verdade.
- A logo invertida e os elementos novos (louro, talheres, leme, ondas) mudam a cara da marca: precisam do ok do dono do restaurante.
- A logo veio de um JPG de 500 px; com relevo, o defeito do contorno aparece mais. Precisamos do vetor.

## Rodar

```
python3 clientes/manjar_do_porto/trofeus.py
python3 clientes/manjar_do_porto/fatiar_trofeus.py
node render/rodar.cjs render/cenas_manjar_trofeus.cjs clientes/manjar_do_porto/trofeus/prints
```
