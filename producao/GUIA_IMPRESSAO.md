# Guia de impressão: chaveiro Bíblia NFC no A1 Combo

Para o Ricardo. A peça mede 31 × 42 × 8 mm por fora, é preta com detalhes dourados e imprime com a frente virada para a placa texturizada. Cada placa tem uma pausa para colocar as tags NFC. A argola vai no canto de cima, do lado da lombada: entra por uma boca na lombada e sai por outra na cabeça do livro.

O que já foi conferido sem imprimir: as malhas estão fechadas, o fatiamento no PrusaSlicer mostra as letras inteiras, a pausa na camada certa e as pontes, e a conta do canal diz quais argolas cabem. O que falta é imprimir a primeira peça e fazer os testes da seção "Primeira peça".

## Três coisas que não podem faltar em nenhuma placa

1. A pausa na camada 8 (1,60 mm). O 3MF não traz a pausa; o projeto salvo no passo 7 já traz.
2. Tag bem assentada no fundo do bolso, sem borda levantada.
3. Filamento 1 no preto e filamento 2 no dourado, conferidos na tela de envio.

## Arquivos

| Arquivo | Para quê |
|---|---|
| `producao/biblia_nfc_A1.3mf` | Versão padrão: capa e páginas pretas, detalhes dourados. 6 trocas de cor por placa. |
| `producao/biblia_nfc_A1_paginas_douradas.3mf` | Variação com as páginas douradas. 30 trocas de cor por placa. |
| `modelos/biblia_final/biblia_*.stl` (7 arquivos) | Plano B, se o 3MF abrir errado (fim deste guia). |
| `biblia_tag_so_para_render.stl` e `biblia_canal_so_para_render.stl` | Não imprimir. Servem só para as imagens. |

## Material para uma placa de 12

- PLA preto (filamento 1) e PLA dourado (filamento 2) no AMS lite.
- Placa texturizada (Textured PEI).
- 12 tags NFC adesivas NTAG213 de 25 mm de diâmetro, com no máximo 0,4 mm de espessura medida em cima do chip. O bolso tem 25,6 mm por 0,4 mm.
- 12 argolas partidas de 25 mm de diâmetro externo, que é a medida do desenho. Pela conta, as de 22 a 28 mm com fio de até 2 mm também cabem. As de 30 mm ou mais não cabem.
- Abridor de argola.

## Passo a passo no Bambu Studio

1. **Impressora e placa.** Escolha Bambu Lab A1, bico 0,4, processo "0.20mm Standard @BBL A1" e placa "Textured PEI Plate". Lave a placa com detergente e deixe secar: gordura de dedo marca a frente da peça.
2. **Filamentos.** Deixe a lista de filamentos do projeto com 1 = PLA preto e 2 = PLA dourado. A ordem dentro do AMS não importa, porque o mapeamento é feito na hora de enviar.
3. **Abrir o arquivo.** Arraste o `biblia_nfc_A1.3mf` para o Bambu Studio. Pode aparecer um aviso de que só a geometria foi carregada. É esperado: o arquivo não traz perfil e usa o que estiver selecionado. Confira na lista de objetos as 7 partes: capa, páginas e moldura do verso no filamento 1; moldura, título e cruz da frente e símbolo NFC do verso no filamento 2. A peça já vem de frente para a placa, então não gire.
4. **Configurações.** Em Qualidade, deixe o gerador de paredes em Arachne e o passar ferro desligado. Sem suporte e sem borda (brim). O resto fica no padrão do perfil, incluindo a linha de 0,5 mm na primeira camada.
5. **Cópias.** Clique com o botão direito na peça, escolha definir número de instâncias e coloque 12. Depois organize a mesa (tecla A). A torre de purga aparece sozinha; deixe num canto livre.
6. **Pausa da tag (não pode esquecer).** Fatie. Na pré-visualização, suba a barra de camadas até a camada 8, que mostra 1,60 mm. Clique com o botão direito no "+" e escolha "Adicionar pausa" ("Add pause"). Confira na tela: na camada 7 (1,40 mm) o bolso redondo aparece aberto em todas as peças, e na camada 8 ele começa a ser coberto. Se não bater, não imprima e avise o Samuel.
7. **Salvar o projeto.** Arquivo, salvar projeto como. A próxima placa já sai com pausa, cores e cópias.
8. **Enviar.** Na tela de envio, confira se o filamento 1 foi para o slot do preto e o 2 para o do dourado.
9. **Na pausa.** Ela chega com mais ou menos um terço do tempo da placa; numa placa de 12, uns 35 a 45 minutos depois do início. O bolso tem que estar aberto. Cole uma tag no fundo de cada bolso, centrada e com o adesivo bem apertado. Nenhuma borda pode ficar levantada, porque o bico passa menos de meio milímetro acima. Retome a impressão pela tela. Se algum bolso já estiver coberto, a pausa ficou numa camada acima: retome sem tag e corrija o projeto antes da próxima placa.
10. **Tirar da placa.** Espere esfriar e flexione a placa. Fria, a placa texturizada solta o PLA sozinha.
11. **Argola.** Com o abridor, abra a ponta da argola e encaixe na boca da lombada (o furo no alto da lombada, logo abaixo da nervura de cima), com a outra volta por fora, encostada no verso (o lado do símbolo NFC). Gire como quem coloca uma chave, até a ponta sair pela boca da cabeça do livro e a argola dar a volta inteira. As voltas abrem uns 2,5 mm, como numa chave grossa. Pelo verso, se riscar, o risco fica no preto e não no dourado da frente.
12. **Gravar e travar a tag.** Com o app NFC Tools (Android ou iPhone), grave o link que o Samuel passar, encoste o celular e confira se abre. O link é um endereço do Samuel que redireciona para o conteúdo: assim ele troca o destino sem mexer na peça. Depois de conferir, trave a tag (opção "lock"), senão qualquer pessoa com celular consegue regravar o link. Só trave com o link confirmado pelo Samuel: travar não tem volta.

## Primeira peça: testar antes de encher a placa

Imprima 1 peça com 1 tag, seguindo o passo a passo, e confira:

| O que olhar | Passa se |
|---|---|
| Frente | BÍBLIA e SAGRADA inteiras, acento do Í presente, moldura fechada, cruz sem fresta no meio, sem preto manchando o dourado. |
| Medida | 31 × 42 × 8 mm, com até 0,2 mm de diferença (paquímetro). |
| Peso sem argola | Entre 5,2 e 5,5 g, mais a tag (conta do fatiador). |
| Canal | Sem fio de plástico dentro. Passe um clipe aberto da boca da lombada até a da cabeça. |
| Argola | Entra em menos de 1 minuto. Um puxão forte com a mão não trinca o canto do livro. |
| NFC | Lê pela frente e pelo verso com o celular dentro da capinha, em pelo menos 2 celulares (1 iPhone e 1 Android, se tiver). Repita com um molho de chaves pendurado na argola. |

Mande para o Samuel uma foto da frente com luz de lado e o resultado de cada linha antes de produzir em quantidade.

## Números de referência

| Item | Valor | De onde vem |
|---|---|---|
| Tamanho por fora | 31 × 42 × 8 mm | modelo 3D |
| Filamento por peça | 5,2 a 5,5 g, sem contar a purga | PrusaSlicer |
| Tempo de impressão | uns 11 min por peça; placa de 12 em 2h06 só em preto | PrusaSlicer, sem as trocas |
| Trocas de cor por placa | 6 na versão padrão, 30 com páginas douradas. Não muda com o número de peças | contagem por camada |
| Pausa | camada 8 (1,60 mm) | fatiamento |
| Argola | 25 mm; cabem de 22 a 28 mm com fio de até 2 mm. Vai no canto da lombada com a cabeça | conta do canal (`analise/canal_argola.md`) |

O tempo de cada troca de cor e a purga saem do Bambu Studio. Anote os números da primeira placa de 12 (tempo total, gramas de cada cor e gramas da torre de purga): eles entram no preço.

## Se der errado

- **O 3MF abre sem as cores ou com peças soltas.** Use o plano B: importe de uma vez as 7 STLs de `modelos/biblia_final/` (sem as duas "so_para_render"). Quando o Bambu Studio perguntar se quer carregar como um objeto só com várias partes, responda sim. Depois ponha o filamento 2 nas 4 partes douradas: moldura, título e cruz da frente e símbolo NFC do verso.
- **Letra falhando na frente.** Limpe a placa e confira a primeira camada. Se continuar, mande foto para o Samuel.
- **Bico arrastou a tag.** A tag era grossa demais ou ficou com a borda levantada. Use tag mais fina e aperte bem o adesivo.
- **NFC não lê pelo verso.** A tag fica a 1 mm da frente e a uns 6,5 mm do verso, por causa da pausa cedo. Anote celular e capinha e avise o Samuel: dá para passar o bolso para o meio da peça, e aí a pausa vai para a metade da impressão.
- **Argola não entra ou fica folgada.** Meça a argola (diâmetro externo e espessura do fio) e mande para o Samuel. O canal é um parâmetro do modelo e muda rápido.
