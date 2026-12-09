# Estabilidade do suporte de celular em formato de chaveiro

Gerado por `analise/estabilidade_suporte.py`. Modelo 2D de vista lateral, corpo rígido, atrito do encosto desprezado. Serve para dimensionar e comparar, não substitui o teste impresso com o celular real.

Premissas: celular de 200 g sem capa (8 mm) e 235 g com capa (12 mm); piso do suporte a 2 mm da mesa; chaveiro de 10 g; toque a 75% da altura da tela, perpendicular a ela.

## 1. Celular com o pé na mesa, encostado no chaveiro

Atrito mínimo que a mesa precisa ter no pé do celular para ele não escorregar para a frente. Inclinação de 20°.

| Posição | Encosto a 10 mm | 15 mm | 20 mm | 30 mm |
|---|---|---|---|---|
| retrato sem capa | 8,63 | 2,81 | 1,68 | 0,93 |
| paisagem sem capa | 1,13 | 0,66 | 0,47 | 0,30 |

## 2. Fenda reta: inclinação que o celular assume

Fenda de 13 mm (para caber capa de 12 mm) com parede traseira vertical. A coluna 'quina sobe' é a altura da quina dianteira do celular: se a aba da frente for mais baixa que isso, o celular escapa por cima.

| Espessura do celular | Parede traseira 8 mm: ângulo | quina sobe | Parede traseira 12 mm: ângulo | quina sobe |
|---|---|---|---|---|
| 7,5 mm | 43° | 5,1 mm | 28° | 3,5 mm |
| 8,5 mm | 38° | 5,3 mm | 23° | 3,4 mm |
| 10,0 mm | 27° | 4,6 mm | 16° | 2,7 mm |
| 12,0 mm | 8° | 1,7 mm | 5° | 1,0 mm |

Consequência em base traseira (parado, sem toque) para os ângulos acima, parede de 8 mm:

| Espessura | Ângulo | Base traseira mínima, retrato | paisagem |
|---|---|---|---|
| 7,5 mm | 43° | 51 mm | 22 mm |
| 8,5 mm | 38° | 45 mm | 19 mm |
| 10,0 mm | 27° | 31 mm | 12 mm |
| 12,0 mm | 8° | 5 mm | 0 (peso à frente do encosto) |

## 3. Encosto inclinado com aba: base mínima atrás do encosto

Distância mínima entre o pé do encosto e a borda traseira do chaveiro para não tombar para trás. Sem margem de segurança: somar 20 a 30%.

| Posição | Ângulo | parado (vídeo) | toque 0,5 N | arrasto 1,2 N |
|---|---|---|---|---|
| retrato sem capa | 15° | 16 mm | 44 mm | 77 mm |
| retrato sem capa | 20° | 23 mm | 49 mm | 80 mm |
| retrato sem capa | 25° | 29 mm | 54 mm | 82 mm |
| retrato com capa | 15° | 15 mm | 39 mm | 69 mm |
| retrato com capa | 20° | 22 mm | 45 mm | 72 mm |
| retrato com capa | 25° | 28 mm | 50 mm | 75 mm |
| paisagem sem capa | 15° | 6 mm | 19 mm | 35 mm |
| paisagem sem capa | 20° | 9 mm | 21 mm | 36 mm |
| paisagem sem capa | 25° | 12 mm | 24 mm | 37 mm |
| paisagem com capa | 15° | 4 mm | 16 mm | 31 mm |
| paisagem com capa | 20° | 8 mm | 19 mm | 33 mm |
| paisagem com capa | 25° | 11 mm | 22 mm | 34 mm |

## 4. Estabilidade lateral

Inclinação lateral que o conjunto aguenta antes de tombar de lado, só com a largura do chaveiro como base (celular sem tocar a mesa), a 20°.

| Largura da base | Retrato | Paisagem |
|---|---|---|
| 6 mm | 2° | 4° |
| 10 mm | 4° | 7° |
| 25 mm | 9° | 18° |
| 35 mm | 13° | 24° |

Com o piso a 2 mm da mesa, a quina do próprio celular encosta na mesa depois de 3,1° (retrato) ou 1,4° (paisagem) de inclinação lateral e passa a servir de apoio. Por isso o piso tem que ser baixo.

