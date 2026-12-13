# Placa de bancada Manjar do Porto

Placa de bancada com a logo do restaurante e NFC. São duas peças: a frente branca de 110 × 150 × 4 mm, com a logo e o aviso "Aproxime o celular" em cor embutida, e a base preta de 124 × 60 × 16 mm, que segura a frente inclinada 12° para trás. Prints em `prints/`.

## Arquivos

- `placa_manjar_frente.3mf`: frente, já de face para a mesa. Filamento 1 preto, 2 branco, 3 amarelo, 4 cinza.
- `placa_manjar_base.3mf`: base, só preto. Fica separada porque, na mesma mesa, o AMS trocaria de cor em toda camada da base.
- `stl/`: uma STL por cor. `stl/montada_so_para_render/` só serve para o render.
- `placa_manjar.py` gera as STLs a partir de `logo_original.jpg`; `gerar_3mf.py` monta os 3MF. Medidas e textos ficam no topo do `placa_manjar.py`.

## Como imprimir (Ricardo)

1. **Frente:** abra o 3MF no Bambu Studio e confira os 4 filamentos na ordem acima. Use a placa texturizada, camada de 0,2 mm e nenhum suporte. A cor fica só nas 3 primeiras camadas (0,6 mm); depois disso a frente é só branco, então quase toda a purga acontece no começo.
2. **Base:** preto, sem suporte. O rasgo fica para cima.
3. **Encaixe:** a frente entra 11 mm no rasgo, com 0,35 mm de folga. Se ficar frouxa ou apertada, mude `RASGO_FOLGA` no `placa_manjar.py` e gere de novo.
4. **Tag:** grave a NTAG213 de 25 mm e cole no rebaixo redondo atrás do símbolo do celular. Entre a tag e o celular ficam 3,2 mm de plástico. Teste com um iPhone e um Android antes de entregar.

## Conferido aqui

- Todas as STLs saem fechadas e os 3MF trazem cada parte ligada ao filamento certo.
- Traço fino: no amarelo e no cinza, menos de 0,2 mm² somem numa linha de 0,42 mm. No preto somem 14 mm², espalhados em pontas e cantos que saem arredondados. Nenhum pedaço isolado passa de 0,13 mm².
- Estabilidade: o conjunto só tomba com a mesa inclinada 36° para trás ou 43° para a frente (conta pelo centro de massa, com as duas peças no mesmo preenchimento).

## Não conferido

- Nada foi fatiado nem impresso: tempo, gramas e purga saem da primeira placa.
- A leitura da tag através de 3,2 mm de plástico ainda não foi testada num celular de verdade.
- A logo veio de um JPG de 500 px, e as curvas foram suavizadas. Com o arquivo vetorial (SVG, PDF ou AI), o contorno sai exato.
