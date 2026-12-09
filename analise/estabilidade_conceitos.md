# Estabilidade dos conceitos 2 e 3 (rodada 2)

Gerado por `analise/estabilidade_conceitos.py`. Modelo 2D de lado, corpo rígido, atrito do encosto desprezado. Inclinação de 20°; dedo a 75% da altura da tela; toque 0,5 N e arrasto 1,2 N (PubMed 28314216). A regra é ter pelo menos 20% de folga sobre o arrasto, para cobrir celular mais leve, dedo mais pesado e mesa torta.

## Conceito 2: chaveiro-suporte, celular deitado (paisagem)

Base atrás do canto do berço: 45,0 mm (cauda em 46 mm, filete de 1,5 mm). Chaveiro de ~5,5 g com centro de massa a 19,6 mm atrás do canto.

| Celular | Aguenta | Folga no arrasto de 1,2 N | Base para folga de 25% | Atrito p/ não deslizar no arrasto |
|---|---|---|---|---|
| 200 g, sem capa (8 mm) | 1,65 N | +37% | 42,5 mm (tem 45,0) | 0,46 |
| 235 g, com capa (12 mm) | 1,90 N | +59% | 38,6 mm (tem 45,0) | 0,41 |
| 171 g, sem capa (iPhone 15: 147,6 x 71,6 x 7,8 mm) | 1,52 N | +27% | 44,7 mm (tem 45,0) | 0,53 |

## Conceito 3: atril de mesa, celular em pé (retrato)

Base atrás do canto do berço: 82,0 mm (base de 132 mm, canto em y = 50). Atril de ~59 g com centro de massa a 15,2 mm atrás do canto.

| Celular | Aguenta | Folga no arrasto de 1,2 N | Base para folga de 25% | Atrito p/ não deslizar no arrasto |
|---|---|---|---|---|
| 200 g, sem capa (8 mm) | 1,54 N | +28% | 80,7 mm (tem 82,0) | 0,38 |
| 235 g, com capa (12 mm) | 1,73 N | +45% | 75,0 mm (tem 82,0) | 0,34 |
| 171 g, sem capa (iPhone 15: 147,6 x 71,6 x 7,8 mm) | 1,55 N | +29% | 80,3 mm (tem 82,0) | 0,42 |

Toque comum (0,5 N): todos os casos acima aguentam com folga de mais de 2 vezes.

O atrito não foi medido. Se escorregar na mesa, dois pezinhos de silicone resolvem.

## Conceito 2 de lado: a placa de 6 mm aguenta?

A base do chaveiro tem 6 mm de largura e o canto do berço fica a 3 mm da mesa. Se o celular pender para um lado, ele tomba quando o centro de massa passa da borda da base. Antes disso, a ponta do celular encosta na mesa e vira um segundo apoio.

| Celular | Tombaria de lado com | A ponta encosta na mesa com | Fica reto se o centro do celular estiver a até |
|---|---|---|---|
| 200 g, sem capa (8 mm) | 4,4° | 2,2° | 3 mm do meio do chaveiro |
| 235 g, com capa (12 mm) | 4,2° | 2,2° | 3 mm do meio do chaveiro |
| 171 g, sem capa (iPhone 15: 147,6 x 71,6 x 7,8 mm) | 4,6° | 2,4° | 3 mm do meio do chaveiro |

A ponta encosta antes de o conjunto tombar, então ele não cai de lado. Mas, com o celular fora do centro por mais de 3 mm, ele fica apoiado na ponta, uns 2° torto. Só o teste diz se isso incomoda.

