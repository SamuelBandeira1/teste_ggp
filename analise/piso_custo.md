# Piso de custo e o que sobra em cada faixa de preço

Gerado por `analise/piso_custo.py`.

| Item | Valor por peça | De onde vem |
|---|---|---|
| Tag NFC | R$ 2,40 | NTAG213 de 25 mm, 100 por R$ 239,90 na Kabum (consulta de 09/12/2026) |
| Filamento | R$ 0,52 a R$ 0,82 | 5,2 a 5,5 g (PrusaSlicer, sem purga) a R$ 100 a R$ 150 o kg (premissa) |
| **Piso** | **R$ 2,92 a R$ 3,22** | tag + filamento |

Fora do piso: argola, cartão, saquinho, purga, peça perdida, energia, mão de obra, imposto, frete e comissão. A coluna "sobra" tem que pagar tudo isso e ainda deixar lucro.

| Quem | "Bom negócio" | Sobra | "Caro, mas compra" | Sobra |
|---|---|---|---|---|
| Seu Raimundo, loja em Canindé (caixa de 100) | R$ 2,50 a R$ 4,00 | R$ -0,72 a R$ 1,08 | R$ 5,00 a R$ 6,00 | R$ 1,78 a R$ 3,08 |
| Dona Socorro, batizado (50) | R$ 4,00 a R$ 5,00 | R$ 0,78 a R$ 2,08 | R$ 7,00 a R$ 8,00 | R$ 3,78 a R$ 5,08 |
| Kelly, célula (12) | R$ 7,00 a R$ 9,00 | R$ 3,78 a R$ 6,08 | R$ 12,00 a R$ 15,00 | R$ 8,78 a R$ 12,08 |
| Pastor Daniel, igreja (250, com logo) | R$ 6,00 a R$ 10,00 | R$ 2,78 a R$ 7,08 | R$ 11,00 a R$ 15,00 | R$ 7,78 a R$ 12,08 |
| Luana, presente embalado (1 a 3) | R$ 18,00 a R$ 25,00 | R$ 14,78 a R$ 22,08 | R$ 30,00 a R$ 40,00 | R$ 26,78 a R$ 37,08 |

A sobra vai do pior caso (preço mais baixo da faixa com o piso mais alto) ao melhor (preço mais alto com o piso mais baixo).
