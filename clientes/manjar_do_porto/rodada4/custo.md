# Custo de filamento e tempo de impressão da rodada 4

Gerado por `clientes/manjar_do_porto/fatiar_rodada4.py` com o PrusaSlicer 2.7 (perfil próximo do 0,20 mm Standard do A1: 2 paredes, 15% de preenchimento). Gramas e tempo são ordem de grandeza; o número que vale é o do Bambu Studio.

Premissas, até o Ricardo passar os números dele:
- PLA de R$ 100 a R$ 150 o kg (a mesma de `analise/piso_custo.py`).
- Cada troca de cor no A1 com AMS lite: 0,2 a 0,7 g de purga e 0,75 a 1,50 min.
- Tag NTAG213: R$ 2,40.

| Peça | Parte | Gramas sem purga | Tempo sem trocas | Trocas de cor |
|---|---|---|---|---|
| âncora e mar | frente | 98 g | 3h49 | 20 |
| âncora e mar | base | 117 g | 2h08 | 3 |
| âncora e mar | plaqueta | 3 g | 0h09 | 1 |
| leme que gira | frente | 71 g | 2h30 | 8 |
| leme que gira | leme | 28 g | 0h57 | 0 |
| leme que gira | cubo | 6 g | 0h12 | 0 |
| leme que gira | base | 117 g | 2h08 | 3 |
| leme que gira | plaqueta | 3 g | 0h09 | 1 |

## Por conjunto (todas as partes)

| Peça | Filamento com purga | Custo do filamento | + tag | Tempo de máquina |
|---|---|---|---|---|
| âncora e mar | 223 a 235 g | R$ 22,25 a R$ 35,18 | R$ 24,65 a R$ 37,58 | 6h25 a 6h43 |
| leme que gira | 228 a 234 g | R$ 22,80 a R$ 35,10 | R$ 25,20 a R$ 37,50 | 6h05 a 6h14 |

Fora da conta: energia, peça perdida, mão de obra, embalagem, frete, imposto e margem. O custo aqui é o piso de material, não o preço.
