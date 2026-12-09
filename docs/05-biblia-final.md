# Bíblia NFC: versão final para vender

09/12/2026. Resposta ao seu pedido depois de imprimir a sua Bíblia: centralizar a moldura e o símbolo, reduzir margens e tamanho, fazer o furo pela lateral, imprimir de frente para a placa texturizada, pôr um símbolo de NFC e deixar pronto para colorir no AMS e imprimir no A1.

## Resposta curta

- Está pronto para imprimir: um 3MF com as cores já separadas (preto e dourado) e o guia para o Ricardo em `producao/GUIA_IMPRESSAO.md`. A pausa da tag é posta na mão, em 10 segundos, uma vez por projeto.
- Foi conferido sem imprimir: malhas, fatiamento, pausa, pontes e encaixe da argola. Falta imprimir a primeira peça e fazer os testes da lista do guia.
- Furo da argola no canto, como na sua peça azul: entra pela lombada e sai na cabeça do livro. Ajustado depois da sua foto; está na seção "Furo no canto".
- Premissas que eu assumi: argola de 25 mm, tag NTAG213 adesiva de 25 mm e as cores preto e dourado.

Imagens: `prints/biblia_final/antes_e_agora.png` e os renders na mesma pasta.

## O que mudou em relação à sua peça

| Seu pedido | Como ficou | Como foi conferido |
|---|---|---|
| Centralizar símbolo e caixinha | Moldura a 2,2 mm das 4 bordas da capa. Cruz no centro exato da moldura; título e "SAGRADA" centrados na largura. | Coordenadas das partes: moldura de 2,2 a 27,8 mm numa capa de 30 mm, e de 2,2 a 39,8 mm numa capa de 42 mm |
| Mais compacta | 31 × 42 × 8 mm por fora: capa de 30 × 42 mm, mais 1,15 mm de lombada e 0,4 mm de relevo no verso | Caixa envolvente das 7 partes |
| Furo pela lateral, no canto | Canal curto no canto de cima, do lado da lombada. A argola entra por uma boca na lombada, contorna o canto por dentro e sai por outra boca na cabeça do livro. Nada atravessa a capa. | Conta em `analise/canal_argola.md`, render de raio-x e render do canto (`final_cabeca.png`) |
| Acabamento sem passar ferro | Frente virada para a placa texturizada. O dourado fica embutido nas 3 primeiras camadas (0,6 mm), rente ao preto. | 1ª camada fatiada em `analise/fatiamento_1a_camada.png` |
| Símbolo de NFC | Celular com ondas, "NFC" e "Aproxime o celular", em relevo dourado de 0,4 mm no verso, dentro de uma moldura preta em relevo | Traços finos em `analise/tracos_finos.md` e topo fatiado em `analise/fatiamento_topo_*.png` |
| Pronto para colorir | 3MF com 7 partes, cada uma já ligada ao filamento 1 (preto) ou 2 (dourado) | 3MF relido pelo script e aberto no PrusaSlicer |
| Mais bonito | Lombada arredondada com 2 nervuras, cantos do lado das páginas arredondados, páginas com 8 frisos, capa passando 0,6 mm das páginas, título em fonte com serifa (Cinzel) | Renders |

Tirei a fitinha (marcador de página) da sua versão. É uma ponta fina que enrosca no bolso e nas chaves e entraria em mais camadas de troca de cor. Se você quiser de volta, ela pode voltar como relevo na capa, sem ponta solta.

## Como a peça é feita

- **Frente para baixo.** A capa da frente pega a textura da placa, por igual. O dourado da frente é cor embutida: nas 3 primeiras camadas, cada cor ocupa o seu lugar, e a superfície sai plana.
- **Trocas de cor por camada.** A versão padrão tem 6 trocas por placa: 4 nas camadas da frente e 2 no relevo do verso. Como a troca é por camada, 12 peças trocam tanto quanto 1, e a purga se divide pelas peças da placa. A versão com páginas douradas tem 30 trocas por placa: fica mais bonita na lateral, mas custa bem mais tempo e purga.
- **Tag perto da frente.** O bolso de 25,6 mm fica a 1 mm da frente, e a pausa vem na camada 8 (1,60 mm), com mais ou menos um terço do tempo da placa. Com a pausa cedo, o Ricardo põe as tags e deixa a placa terminar sozinha. O custo disso: a tag fica a uns 6,5 mm do verso, que é o lado do símbolo NFC. Pela distância, deve ler com o celular na capinha, mas isso é o primeiro teste da peça. Se não ler, o bolso vai para o meio da peça (um parâmetro) e a pausa vai para a metade da impressão.
- **Canal da argola.** A seção do canal é uma gota com a ponta para cima, para imprimir sem suporte. O canal é um arco curto (48°, uns 10 mm) com o raio da argola de 25 mm. A boca da lombada fica logo abaixo da nervura de cima; a da cabeça, a 6,3 mm da lombada. Pela conta, cabem argolas de 22 a 28 mm com fio de até 2 mm, e a de 20 mm só com fio fino (1,6 mm); as de 30 mm não cabem. Para colocar, as voltas da argola abrem uns 2,5 mm, como numa chave grossa. O guia manda passar pelo verso, onde um risco fica no preto.
- **Canto da argola.** Entre o canal e a quina do livro ficam 4,1 mm de material, presos nas duas capas. O puxão da argola trabalha no plano das camadas, a direção forte da peça impressa. Pela conta grosseira, a argola de aço abre antes de o canto quebrar.

## Furo no canto

Na primeira versão desta entrega, o canal era um U no meio da cabeça do livro. Você mandou a foto da peça azul com o furo no canto, entrando pela lateral, e eu mudei para o canto.

| | Canal em U no meio da cabeça (antes) | Canal no canto (agora) |
|---|---|---|
| Espaço que ocupa na peça | Arco de 103°, uns 21 mm, cruzando a cabeça | Arco de 48°, uns 10 mm, só no canto |
| Distância do arame até a borda da tag | 2,6 mm | 6,5 mm |
| Argolas que cabem | 22 a 28 mm | 22 a 28 mm, e a de 20 mm com fio fino |
| Material que segura a argola | Parede de 2,4 mm | Canto de 4,1 mm |
| Pendurada sozinha | Fica reta | Fica inclinada, uns 40° (como a sua peça azul) |

Metal longe da tag atrapalha menos a leitura, mas isso só o teste com o celular confirma. A peça inclinada é o preço do canto. Se preferir reta, a versão com o canal no meio está guardada no histórico do repositório e volta rápido.

## O que foi conferido e o resultado

| Conferência | Resultado | Arquivo |
|---|---|---|
| Malhas | As 7 partes saem fechadas (sem furo), prontas para o fatiador | `modelos/biblia_final/` |
| Traços finos | No fatiamento, as letras da frente e do verso saem inteiras, com as pontas de serifa do título arredondadas. O teste de traço fino, mais rigoroso que o fatiador, marca também o bico do A e as partes finas do "NFC" do verso; o fatiador imprime essas partes afinando a linha (paredes Arachne). Conferir na primeira peça. | `analise/tracos_finos.md`, `analise/fatiamento_1a_camada.png` e `analise/fatiamento_topo_*.png` |
| Fatiamento (PrusaSlicer, perfil parecido com o do A1) | Pausa na camada certa (1,60 mm). As 4 camadas com ponte estão explicadas, com a posição de cada uma na peça: teto do bolso, ponta do canal e duas pontes internas escondidas. As paredes em balanço ficam todas no canto da argola. | `analise/fatiamento.md` |
| Trocas de cor | 6 por placa na versão padrão; 30 com páginas douradas | `analise/fatiamento.md` |
| Filamento e tempo | 5,2 a 5,5 g por peça sem purga; placa de 12 em 2h06 só em preto, uns 11 min por peça | `analise/fatiamento.md` |
| Argola | Cabem de 22 a 28 mm com fio de até 2 mm; a de 20 mm só com fio fino. Canto de 4,1 mm entre o canal e a quina. | `analise/canal_argola.md` |
| 3MF | 7 partes com os filamentos certos nos dois arquivos | `producao/gerar_3mf_bambu.py` |

## O que não foi verificado

- Nada foi impresso.
- O 3MF não foi aberto no Bambu Studio, que não roda aqui. O formato foi montado a partir do código do próprio Bambu Studio. Se abrir errado, o guia tem o plano B com as STLs.
- A pausa não vai dentro do 3MF: o Bambu Studio só carrega a pausa de um 3MF que traz o perfil completo do projeto. Ela é posta na mão, e o projeto salvo depois já leva a pausa.
- Leitura do NFC pelo verso, com capinha e com chaves penduradas.
- Tempo e purga de cada troca de cor no A1. Saem do Bambu Studio.
- Como o dourado fica com a textura da placa.
- Encaixe com a argola que vocês usam. A conta assumiu argolas comuns de 22 a 28 mm, com fio de até 2 mm.

## Arquivos

- `modelos/biblia_final.py`: o modelo, com todas as medidas no topo. Rodar `python3 modelos/biblia_final.py` gera as STLs e o STEP.
- `modelos/tipografia.py` e `modelos/fontes/`: texto em 3D. A fonte Cinzel é livre para uso comercial (licença OFL, junto na pasta).
- `modelos/biblia_final/`: uma STL por cor, já de frente para a mesa, e o STEP. As duas STLs "so_para_render" não são para imprimir.
- `producao/`: os dois 3MF, o gerador (`gerar_3mf_bambu.py`) e o guia de impressão.
- `analise/`: traços finos, canal da argola e fatiamento, cada um com o script que gera o relatório.
- `prints/biblia_final/`: renders e a comparação antes e agora.

## Próximo passo

1. O Ricardo imprime 1 peça seguindo o guia e faz os testes da seção "Primeira peça".
2. Com a foto e os resultados, eu corrijo o que precisar.
3. Com os números da primeira placa de 12 e os custos do Ricardo, dá para fechar o preço.
