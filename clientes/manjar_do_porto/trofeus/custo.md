# Custo de filamento e tempo de impressão dos troféus (rodada 3)

Gerado por `clientes/manjar_do_porto/fatiar_trofeus.py` com o PrusaSlicer 2.7 (perfil próximo do 0,20 mm Standard do A1: 2 paredes, 15% de preenchimento). Gramas e tempo são ordem de grandeza; o número que vale é o do Bambu Studio.

Premissas, até o Ricardo passar os números dele:
- PLA de R$ 100 a R$ 150 o kg (a mesma de `analise/piso_custo.py`).
- Cada troca de cor no A1 com AMS lite: 0,2 a 0,7 g de purga e 0,75 a 1,50 min.
- Tag NTAG213: R$ 2,40.

| Peça | Parte | Gramas sem purga | Tempo sem trocas | Trocas de cor |
|---|---|---|---|---|
| louro e talheres | frente | 80 g | 3h00 | 8 |
| louro e talheres | base | 105 g | 2h00 | 3 |
| leme | frente | 90 g | 3h16 | 8 |
| leme | base | 105 g | 1h59 | 3 |

## Por conjunto (frente + base)

| Peça | Filamento com purga | Custo do filamento | + tag | Tempo de máquina |
|---|---|---|---|---|
| louro e talheres | 187 a 192 g | R$ 18,69 a R$ 28,86 | R$ 21,09 a R$ 31,26 | 5h08 a 5h16 |
| leme | 197 a 202 g | R$ 19,66 a R$ 30,32 | R$ 22,06 a R$ 32,72 | 5h23 a 5h31 |

Fora da conta: energia, peça perdida, mão de obra, embalagem, frete, imposto e margem. O custo aqui é o piso de material, não o preço.
