# Custo de filamento e tempo de impressão dos conceitos

Gerado por `clientes/manjar_do_porto/fatiar_conceitos.py` com o PrusaSlicer 2.7 (perfil próximo do 0,20 mm Standard do A1: 2 paredes, 15% de preenchimento). Gramas e tempo são ordem de grandeza; o número que vale é o do Bambu Studio.

Premissas, até o Ricardo passar os números dele:
- PLA de R$ 100 a R$ 150 o kg (a mesma de `analise/piso_custo.py`).
- Cada troca de cor no A1 com AMS lite: 0,2 a 0,7 g de purga e 0,75 a 1,50 min.
- Tag NTAG213: R$ 2,40.

| Peça | Parte | Gramas sem purga | Tempo sem trocas | Trocas de cor |
|---|---|---|---|---|
| placa atual (rodada 1) | frente | 42 g | 1h07 | 10 |
| placa atual (rodada 1) | base | 40 g | 0h52 | 0 |
| arco padrão | frente | 51 g | 1h21 | 4 |
| arco padrão | base | 47 g | 1h00 | 0 |
| arco premium | frente | 58 g | 1h41 | 3 |
| arco premium | base | 47 g | 1h00 | 3 |
| medalhão | frente | 57 g | 1h39 | 16 |
| medalhão | base | 56 g | 1h08 | 3 |

## Por conjunto (frente + base)

| Peça | Filamento com purga | Custo do filamento | + tag | Tempo de máquina |
|---|---|---|---|---|
| placa atual (rodada 1) | 84 a 89 g | R$ 8,40 a R$ 13,35 | R$ 10,80 a R$ 15,74 | 2h07 a 2h14 |
| arco padrão | 98 a 100 g | R$ 9,81 a R$ 15,02 | R$ 12,21 a R$ 17,41 | 2h24 a 2h27 |
| arco premium | 106 a 109 g | R$ 10,61 a R$ 16,36 | R$ 13,01 a R$ 18,76 | 2h46 a 2h50 |
| medalhão | 116 a 125 g | R$ 11,58 a R$ 18,80 | R$ 13,98 a R$ 21,20 | 3h01 a 3h16 |

Fora da conta: energia, peça perdida, mão de obra, embalagem, frete, imposto e margem. O custo aqui é o piso de material, não o preço.
