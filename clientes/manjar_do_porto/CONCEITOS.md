# Placa do Manjar do Porto, rodada 2: três conceitos para escolher

O Samuel achou a placa da rodada 1 simples demais para o preço que quer cobrar: um retângulo branco de 110 x 150 mm com a logo rente. Pediu formato e tamanho diferentes, relevo, cores invertidas e uma base com cara de "Porto". Também pediu uma versão padrão e uma premium, com custo e tempo de cada. A tag continua com no máximo 3 mm de plástico na frente.

Os três conceitos usam fundo preto com a logo invertida. Ninguém remodela a peça final antes da escolha.

| | Arco padrão | Arco premium | Medalhão |
|---|---|---|---|
| Formato | 130 x 167 mm, topo em arco concêntrico ao anel da logo | igual | recortado na silhueta da logo: Ø 150 mm e a ponta do risco saindo à esquerda (160 x 160 mm) |
| Logo | amarela, rente à face | amarela, em relevo de 1,6 mm | relevo em duas alturas: anéis, "do Porto" e risco a 1,2 mm; chapéu e "Manjar" a 2,4 mm |
| Cores | preto e amarelo | preto e amarelo | preto, branco, amarelo e cinza |
| Borda | reta | chanfrada (1 mm) | chanfrada (1 mm) |
| Aviso do NFC | na frente, embaixo da logo | na frente, em relevo | ícone na frente; o texto vai no topo da base |
| Tag | colada num rebaixo atrás, 3,0 mm de plástico na frente, sem pausa | presa dentro da peça, 3,0 mm na frente, pausa na camada de 1,6 mm | igual ao arco premium |
| Base | preta lisa, 144 x 60 x 16 mm | com duas ondas amarelas no topo | 150 x 72 x 16 mm, com o aviso e uma onda em amarelo no topo |
| Impressão da frente | de face para a placa texturizada | de costas para a mesa, relevo por cima | igual ao arco premium |

Prints em `conceitos/prints/`. Medidas conferidas em `conceitos/medidas.md`; custo e tempo em `conceitos/custo.md`.

## Custo de material e tempo de máquina

Fatiado no PrusaSlicer (o Bambu Studio não roda aqui). Purga e tempo por troca de cor são premissa até o Ricardo passar o número do Bambu Studio: 0,2 a 0,7 g e 0,75 a 1,5 min por troca. PLA de R$ 100 a R$ 150 o kg.

| Conjunto (frente + base) | Trocas de cor | Filamento com purga | Filamento + tag | Tempo de máquina |
|---|---|---|---|---|
| Placa atual (rodada 1) | 10 | 84 a 89 g | R$ 10,80 a R$ 15,74 | 2h07 a 2h14 |
| Arco padrão | 4 | 98 a 100 g | R$ 12,21 a R$ 17,41 | 2h24 a 2h27 |
| Arco premium | 6 | 106 a 109 g | R$ 13,01 a R$ 18,76 | 2h46 a 2h50 |
| Medalhão | 19 | 116 a 125 g | R$ 13,98 a R$ 21,20 | 3h01 a 3h16 |

O material quase não muda entre padrão e premium: são R$ 1 a R$ 4 de diferença. O preço maior se justifica pelo tempo de máquina, pela pausa da tag e pelo valor percebido, não pelo filamento. A base pesa quase metade de cada conjunto (47 a 56 g); se o preço apertar, é nela que se economiza.

## O que foi conferido

- Todas as malhas saem fechadas.
- Tag: 3,0 mm de plástico na frente nos três (medido nos parâmetros do modelo). No medalhão, o centro da tag fica a 15 mm do relevo mais perto, e a tag tem 13 mm de raio: nenhum relevo fica por cima dela.
- Traços finos: no bico de 0,4 mm, a logo perde no máximo 0,9 mm² no arco e 0,4 mm² por cor no medalhão, sem nenhum pedaço inteiro sumindo.
- Estabilidade (densidade igual nas duas peças, aproximação): os três só tombam com a mesa inclinada 35° ou mais.

## O que não foi conferido

- Nada foi impresso, e o fatiamento não foi feito no Bambu Studio.
- Leitura da tag através de 3 mm de PLA num celular de verdade.
- A logo invertida (fundo preto) precisa do ok do dono do restaurante: muda a cara da marca dele.
- A logo veio de um JPG de 500 px. O relevo deixa qualquer defeito do contorno mais visível que a cor rente: para a versão final, precisamos do vetor.

## Rodar

```
python3 clientes/manjar_do_porto/conceitos.py
python3 clientes/manjar_do_porto/fatiar_conceitos.py
node render/rodar.cjs render/cenas_manjar_conceitos.cjs clientes/manjar_do_porto/conceitos/prints
```
