# Fatiamento de conferência da Bíblia final

Gerado por `analise/fatiar_prusa.py` com o PrusaSlicer 2.7.2 (linha de comando), perfil próximo do 0,20 mm Standard do A1: bico 0,4, camada 0,2, paredes Arachne, 2 paredes, 15% de preenchimento, 1ª camada com linha de 0,5 mm.

O Bambu Studio não roda aqui. Tempo e gramas são ordem de grandeza; o número que vale é o que o Bambu Studio mostrar. As trocas de cor e a camada da pausa não dependem do fatiador.

| Cenário | Trocas de cor na placa com 1 peça | Trocas na placa com 12 peças |
|---|---|---|
| so_preto | 0 | 0 |
| preto_dourado | 6 | 6 |
| paginas_douradas | 30 | 30 |

Filamento por peça (sem purga): 5.2 a 5.5 g. A cor não muda o peso da peça; muda só a purga das trocas, que fica por conta da placa.

Tempo da placa de 12 só em preto (sem nenhuma troca): 2h06 no PrusaSlicer, uns 11 min por peça. O tempo e a purga de cada troca no A1 saem do Bambu Studio (o PrusaSlicer simula outro sistema de troca e erra feio nisso).

As trocas acontecem por camada, então valem para a placa inteira: 12 peças trocam de cor tantas vezes quanto 1 peça. Quanto mais peças na placa, menor a purga por peça.


## Pausa da tag

- Pausa (`M400 U1`) caiu no começo da camada de z = 1.6 mm (esperado 1.60 mm: primeira camada por cima do bolso, que vai de 1.0 a 1.4 mm).
- Camadas com ponte (Bridge infill): [1.2, 1.6, 6.4, 6.8]
  - z 1.2 (x 22.0 a 29.7, y 32.7 a 40.8 mm): ponte interna: a camada volta a ser maciça por cima do preenchimento esparso, embaixo do canal da argola, no canto da lombada com a cabeça. Fica escondida.
  - z 1.6 (x 1.5 a 28.4, y 7.6 a 34.4 mm): teto do bolso da tag: ponte de uns 26 mm por cima da tag, logo depois da pausa.
  - z 6.4 (x 24.2 a 29.6, y 34.2 a 40.6 mm): fecha a ponta de cima do canal e das bocas da argola (a ponta da gota), no canto.
  - z 6.8 (x 0.8 a 29.4, y 0.8 a 41.0 mm): ponte interna onde a capa do verso começa por cima do preenchimento das páginas.
- Camadas com parede em balanço (Overhang perimeter): [6.4, 6.8]
  - z 6.4 (x 24.6 a 29.6, y 34.9 a 40.6 mm)
  - z 6.8 (x 24.0 a 30.1, y 34.3 a 41.7 mm)
  - Ficam todas no canto da argola (x 24 a 30, y 34 a 42): é o teto de 45° do canal e das bocas, parede curta que imprime sem suporte.

## Trocas de cor por camada (preto + dourado, 1 peça)

z 0.2: 1, z 0.4: 1, z 0.6: 1, z 0.8: 1, z 7.8: 1, z 8.0: 1

## Trocas de cor por camada (páginas douradas, 1 peça)

z 0.2: 1, z 0.4: 1, z 0.6: 1, z 0.8: 1, z 1.6: 1, z 1.8: 1, z 2.0: 1, z 2.2: 1, z 2.4: 1, z 2.6: 1, z 2.8: 1, z 3.0: 1, z 3.2: 1, z 3.4: 1, z 3.6: 1, z 3.8: 1, z 4.0: 1, z 4.2: 1, z 4.4: 1, z 4.6: 1, z 4.8: 1, z 5.0: 1, z 5.2: 1, z 5.4: 1, z 5.6: 1, z 5.8: 1, z 6.0: 1, z 6.2: 1, z 7.8: 1, z 8.0: 1

## Imagens

- `analise/fatiamento_1a_camada.png`: caminhos da 1ª camada vistos de frente (como a capa fica depois de tirar da mesa). Preto e dourado como saem do bico.
- `analise/fatiamento_topo_*.png`: as camadas do relevo do verso (z [7.8, 8.0]).
