# Placa do Manjar do Porto, rodada 4: até onde dá para levar o leme

O Samuel gostou do leme da rodada 3 e pediu dois conceitos mais personalizados, "só para ver até onde a gente pode chegar". Os dois partem do leme e mantêm o que funcionou: logo invertida sobre preto, contorno de cor em volta de tudo, faixa "CARDÁPIO" com o ícone do NFC e pedestal em degraus.

- **Âncora e mar:** o leme ganha a cena do porto. Âncora pendurada numa corda que passa embaixo da faixa, mar em azul com crista de onda branca. É a primeira peça com quatro cores.
- **Leme que gira:** o leme vira uma peça separada, atrás do emblema. Gira na mão, preso num cubo colado no verso. O cliente do restaurante mexe na peça antes de encostar o celular.

Os dois ganham uma plaqueta "MANJAR DO PORTO" no pedestal, como a placa de nome dos troféus. Para caber, o degrau de cima subiu de 14 para 20 mm.

## Os dois conceitos

| | Âncora e mar | Leme que gira |
|---|---|---|
| Frente | 203 x 237 mm | 197 x 213 mm (com o leme) |
| De pé no pedestal | 256 mm | 233 mm |
| O que muda do leme da rodada 3 | âncora (no relevo mais alto), corda em gomos brancos com as pontas caindo, mar azul com duas cristas brancas; emblema um pouco menor (raio 58 em vez de 62) para a âncora caber | o leme sai da frente e vira peça própria, amarela, de 4 mm; a frente fica com o emblema, a faixa e as ondas |
| Cores | preto, branco, amarelo e azul (as 4 vagas do AMS lite) | preto, branco e amarelo |
| Peças | frente, pedestal, plaqueta | frente, leme, cubo, pedestal, plaqueta |

## Como o leme gira

- O leme tem um furo de 36 mm no meio.
- O cubo é uma peça preta pequena: eixo de 35,2 mm (0,4 mm de folga no raio), aba de 52 mm atrás do leme e um pino de 10 mm na ponta.
- O pino entra colado num furo de 10,4 mm no verso da frente. O leme fica solto entre a frente e a aba, com 0,3 mm de vão de cada lado.
- Girando o leme de 3 em 3 graus, nenhum pino encosta no pedestal: o ponto mais baixo passa a 5,9 mm do topo do degrau.

O leme e o cubo são impressos deitados, numa cor só, e podem ir na mesma mesa do pedestal.

## Custo de material e tempo de máquina

| Conjunto | Trocas de cor | Filamento com purga | Filamento + tag | Tempo de máquina |
|---|---|---|---|---|
| Leme da rodada 3, para comparar | 11 | 197 a 202 g | R$ 22,06 a R$ 32,72 | 5h23 a 5h31 |
| Âncora e mar | 24 | 223 a 235 g | R$ 24,65 a R$ 37,58 | 6h25 a 6h43 |
| Leme que gira | 12 | 228 a 234 g | R$ 25,20 a R$ 37,50 | 6h05 a 6h14 |

- A âncora troca de cor o dobro: na faixa do relevo cada camada tem branco, amarelo e azul. São 20 trocas só na frente.
- O pedestal mais alto passou de 105 para 117 g. Continua sendo metade do material.
- O leme que gira troca pouco de cor, mas tem duas peças a mais e um passo de montagem com cola.

Detalhes em `rodada4/custo.md`. Fatiado no PrusaSlicer, com as premissas de antes: PLA de R$ 100 a R$ 150 o kg, e de 0,2 a 0,7 g e de 0,75 a 1,5 min por troca de cor, até o Ricardo passar o número do Bambu Studio.

## O que foi conferido

- Todas as malhas saem fechadas (`rodada4/medidas.md`).
- Plástico na frente da tag: até 1,4 mm nos dois.
- Traços finos: nenhum detalhe perde mais que 1,1 mm² numa linha de 0,42 mm (o mar, nas pontas das ondas). As letras da plaqueta perdem 0,07 mm².
- Estabilidade (densidade igual em todas as peças, aproximação): os dois só tombam com a mesa inclinada mais de 42°.
- O leme não encosta no pedestal em nenhuma posição (volume de contato zero).
- A frente da âncora ocupa 203 x 237 mm da mesa de 256 mm: sobram 53 mm de lado para a torre de purga.

## O que não foi conferido

- Nada foi impresso, e o fatiamento não foi feito no Bambu Studio.
- A folga do leme (0,4 mm no raio, 0,3 mm de cada lado) é de projeto: precisa de um teste impresso só do miolo antes da peça inteira.
- Se a cola do pino aguenta cliente girando o leme todo dia.
- A leitura da tag num celular de verdade.
- O azul não está na logo. A âncora, a corda, o mar e a plaqueta mudam a cara da marca: precisam do ok do dono do restaurante.
- "Porto" foi lido como porto de barco. Se o nome vem de outra coisa (cidade, vinho, dono), a cena náutica perde o sentido.

## Rodar

```
python3 clientes/manjar_do_porto/rodada4.py
python3 clientes/manjar_do_porto/fatiar_rodada4.py
node render/rodar.cjs render/cenas_manjar_rodada4.cjs clientes/manjar_do_porto/rodada4/prints
```
