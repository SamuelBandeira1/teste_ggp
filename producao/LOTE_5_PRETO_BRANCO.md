# Lote de 5 Bíblias: capa preta, detalhes brancos, com tag

> **Desatualizado (13/12/2026).** Este arquivo usa o modelo anterior à v4, que existe só no PC do Samuel. A v3 foi impressa em 11/12 e as letras saíram quebradas; a v4 corrige as letras, tem orelhinha da argola, sai em 3 peças e não tem pausa (a tag entra na montagem). Não imprima este lote sem antes decidir entre ele e a v4.

Arquivo: `producao/biblia_nfc_A1_5x_preto_branco.3mf`. São 5 peças lado a lado, já com a frente virada para a mesa. Cada peça tem as mesmas 7 partes do arquivo de 1 peça. O passo a passo completo continua em `GUIA_IMPRESSAO.md`; aqui fica só o que muda neste lote.

## Antes de começar

- AMS lite com PLA preto e PLA branco.
- Placa texturizada lavada com detergente e seca.
- 5 tags NTAG213 de 25 mm. Meça uma no paquímetro, em cima do chip: até 0,4 mm.
- Pinça.

## No Bambu Studio

1. Selecione Bambu Lab A1, bico 0,4, "0.20mm Standard @BBL A1" e "Textured PEI Plate".
2. Abra o 3MF. A lista tem que mostrar 5 objetos (`biblia_nfc_1` a `biblia_nfc_5`), cada um com 7 partes:
   - filamento 1, preto: capa, páginas e moldura do verso;
   - filamento 2, branco: moldura da frente, BIBLIA SAGRADA, cruz e símbolo NFC do verso.

   O nome das partes diz "branco", mas a cor de verdade é a do rolo: deixe o filamento 2 do projeto como PLA branco. Não gire as peças.
3. Fatie. Suba a barra de camadas até a camada 8 (1,60 mm) e adicione a pausa. Confira que na camada 7 o bolso redondo está aberto nas 5 peças e que na 8 ele começa a ser coberto.
4. Salve o projeto, para a pausa ficar guardada.
5. Na tela de envio, ligue o filamento 1 ao slot do preto e o 2 ao slot do branco.

## Na pausa

- Pela conta do PrusaSlicer, a pausa chega uns 15 a 20 minutos depois do início, mais o tempo das trocas de cor. É estimativa: anote o tempo real.
- Antes da pausa, tire as 5 tags do papel e deixe em cima de uma folha lisa.
- Bico e mesa ficam quentes: use a pinça.
- Cole uma tag no fundo de cada bolso, centrada, com o adesivo bem apertado e sem borda levantada.
- Retome pela tela.

## Depois

- Espere esfriar e flexione a placa para soltar as peças.
- A argola segue o passo 11 do guia.
- **Não grave nem trave as tags ainda.** O domínio não existe, então não há link final. Por enquanto, só confira que cada tag lê: no NFC Tools, use "Ler" encostando o celular pela frente e pelo verso de cada peça.

## Números (PrusaSlicer, ordem de grandeza)

- 27 g de filamento sem a purga.
- 53 min sem as trocas de cor.
- 6 trocas de cor na placa inteira. Cada troca acrescenta de 0,75 a 1,5 min e de 0,2 a 0,7 g de purga (premissa até sair o número do Bambu Studio).

## O que olhar nesta primeira impressão

- **O branco pode sair acinzentado.** Os detalhes da frente têm 0,6 mm (3 camadas) de branco por cima do preto. O dourado esconde isso melhor que o branco. Se ficar cinza, tire uma foto com luz de lado: dá para aprofundar os detalhes no modelo (o bolso da tag começa em 1,0 mm).
- Letras inteiras, acento do Í e cruz sem fresta: a tabela "Primeira peça" do guia.
- A leitura da tag pela frente e pelo verso, com e sem capinha.
