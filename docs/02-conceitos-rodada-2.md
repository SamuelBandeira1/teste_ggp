# Conceitos e conselho crítico (rodada 2)

09/12/2026. Status: três conceitos modelados, conferidos por conta e passados pelo conselho crítico. Nada foi impresso. O próximo passo é seu: imprimir o teste.

## Resumo

- Veredito do conselho: com ressalvas. Os arquivos estão prontos para um teste impresso. Para vender, ainda não.
- Ressalva 1: nada foi impresso. Estabilidade, encaixe, leitura do NFC e peso são conta e render.
- Ressalva 2: a página que o NFC abre não existe. Sem ela, a peça não faz nada.
- Ressalva 3: custo e preço dependem dos seus números (purga e tempo do fatiador, tag, argola).
- Minha sugestão: imprimir primeiro o C2, o C1 e o cupom do berço, rodar a lista de testes deste documento e mostrar os prints a 10 pessoas do público antes de produzir.

A ata completa do conselho, com os 31 achados, está em `docs/03-conselho-rodada-2.md`.

## Diagnóstico do seu modelo

O que está bom:

- O formato de Bíblia. Católico e evangélico reconhecem na hora.
- A fitinha, a textura de couro e a capa trocável. A capa trocável é ótima para lote (igreja, evento).

O que falha:

1. Tudo preto: o relevo some. E o traço do texto é mais fino do que o bico de 0,4 mm consegue desenhar. A regra é traço de pelo menos 2 linhas de bico (0,8 a 0,9 mm) e letra de 5 mm ou mais. Abaixo disso, só com cor de contraste no AMS e conferindo no fatiador. O meu C1 também passa perto desse limite (achado LC4).
2. Parece placa, não livro. Falta lombada, falta bloco de páginas, e a capa não passa das páginas.
3. O suporte não tem batente de ângulo, e a fenda é muito mais larga que o celular. O celular deita uns 40° e a quina passa por cima da borda baixa.

Ainda preciso confirmar com você como ele falha (um vídeo resolve), se os pontos brilhantes são cola e se o metal é a lâmina do apontador.

## Os três conceitos

C1, Bíblia de bolso. Livro em miniatura com capa, bloco de páginas, fitinha e detalhes dourados. Duas versões: cruz com "BÍBLIA", ou medalha de São Bento. Não tem suporte. É o que mais aproveita o seu modelo e o que mais fala com o público de fé. A cor muda por camada, e as páginas aparecem dos lados. O preço disso são 37 trocas de filamento por mesa.

C2, chaveiro-suporte. Placa de 6 mm com perfil em "L" inclinado 20°. O celular deitado (paisagem) senta no canto, e o ângulo não muda com a espessura do celular, nem com capa de até cerca de 13 mm. Não tem peça móvel. O símbolo muda por versão: cruz (fé) ou play (playlist). Uma troca de cor por mesa.

C3, atril de mesa. Segura o celular em pé (retrato), com toque e arrasto na tela. O círculo da tag fica na frente, "PALAVRA DE HOJE" em dourado, e o encosto tem a cruz vazada. É a peça do hábito diário: fica na mesa, onde o celular já está.

Cupom do berço. Fatia de 12 mm do berço do C3, com cerca de 4 g, para testar o encaixe do seu celular antes de gastar 60 g.

| | C1 Bíblia de bolso | C2 chaveiro-suporte | C3 atril de mesa | Cupom do berço |
|---|---|---|---|---|
| Medidas | 36 x 59 x 9,4 mm (com a fitinha) | 63 x 39 x 6,6 mm | 94 x 132 x 94 mm | fatia de 12 mm do C3 |
| Peso estimado | 12 a 13 g | cerca de 6 g | cerca de 60 g | cerca de 4 g |
| Trocas de cor por mesa | 37 | 1 | 4 | 0 |
| Peças por mesa | cerca de 20 | cerca de 14 | 2 | não se aplica |
| Pausa da tag | antes da camada de 7,0 mm | antes da camada de 4,6 mm | antes da camada de 3,2 mm | sem tag |
| Suporte de celular | não tem | paisagem | retrato | só teste |
| Aguenta no arrasto do dedo (1,2 N) | não se aplica | 1,52 a 1,90 N | 1,54 a 1,73 N | não se aplica |

O peso é estimativa pela área e pelo volume do modelo. O número que vale é o do fatiador. A conta de estabilidade usa três celulares: 171 g (iPhone 15), 200 g e 235 g com capa. Detalhes em `analise/estabilidade_conceitos.md`.

Prints em `prints/conceitos/`:

- C1: `c1_01_bibliadebolso.png`, `c1_02_raio_x_tag.png`, `c1_03_cores_e_versoes.png`
- C2: `c2_01_chaveiro_suporte.png`, `c2_02_em_uso.png`, `c2_03_perfil.png`, `c2_04_versoes.png`
- C3: `c3_01_atril_em_uso.png`, `c3_02_atril_costas.png`, `c3_03_cupom_berco.png`

## O que mudou depois do conselho

- C2: a cauda passou de 42,5 para 46,5 mm. A folga no arrasto subiu de 5% para 27 a 59%. O canto do berço ganhou arredondamento de 1 mm, para não concentrar esforço. O símbolo saiu girado 9,4° para ficar reto pendurado.
- C3: a base passou de 124 para 132 mm, e a folga subiu de 8% para 28 a 45%. A janela da cruz ganhou um chanfro na frente: o teto, que imprimia com balanço de 70°, ficou com 39°. O encosto agora entra 3 mm na base. E saiu o cupom do berço.
- C1: a moldura dourada passou de 0,8 para 0,9 mm (2 linhas de bico). O peso foi corrigido de "cerca de 10 g" para 12 a 13 g.
- Todos: os STLs saem fechados, e a pausa está escrita como "antes da camada de X mm".
- Prints: refiz o C1 (peso, pausa e distância da argola) e o cupom. Tirei duas frases sem prova: que a alça "aguenta o puxão" e que o cupom leva "uns 20 minutos".

## Top 7 do conselho

| # | Onde | Problema | Evidência | Consequência se sair assim | Correção | Esforço | Bloqueante? | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | Todos (CE8 + VF1) | Nada foi impresso, e nenhum comprador viu os conceitos | nenhuma foto de teste, nenhum número do fatiador; a enquete e as conversas do plano não foram feitas | estabilidade, NFC e peso são só conta, e dá para otimizar uma peça que ninguém quer | imprimir C2, C1 e o cupom e rodar a lista de testes; mostrar os prints a 10 pessoas do público e a 3 líderes de igreja | médio | sim para produzir; não para esta rodada | aberto |
| 2 | C2 e C3 no arrasto (CE1 + AD5) | A folga contra tombar estava abaixo da regra, e o C2 ainda pode escorregar | 1ª versão com 5% (C2) e 8% (C3); o C2 precisa de atrito de 0,41 a 0,53 para não deslizar, e isso não foi medido | o celular tomba, ou o suporte anda para trás na mesa | cauda de 46,5 mm no C2 e base de 132 mm no C3; testar em vidro e madeira; pezinhos de silicone se deslizar | baixo | sim | tombamento corrigido; deslizamento aberto |
| 3 | Página do NFC (AD4) | Não existe, e a tradução mais usada tem dono | ARA é © Sociedade Bíblica do Brasil; a Bíblia Livre está em Creative Commons Atribuição 3.0 Brasil, segundo a página dela no ebible.org (corrigido em 09/12/2026; antes dizia 4.0) | sem página, a peça não faz nada; com ARA, risco de notificação | Bíblia Livre com crédito, ou redirecionar para a Palavra do Dia do Vatican News | médio | sim antes de vender | aberto |
| 4 | Tag e link (AD2 + AD3) | Link direto para site de terceiro e tag sem trava | a Palavra do Dia tem um endereço por data; a NTAG213 tem trava permanente e senha (ficha da NXP) | se o site mudar o endereço, todas as peças vendidas quebram; qualquer pessoa regrava a tag | gravar um link do seu domínio que redireciona; travar ou pôr senha antes de vender | baixo | sim antes de vender | aberto |
| 5 | Comprador (AD1 + LC1) | Não sabe que tem NFC nem como usar | nenhum ícone nas peças; o iPhone pede toque numa notificação; no Android o NFC pode estar desligado | "não funciona" na primeira tentativa | ícone de NFC no verso e cartão "como usar" com QR de reserva | baixo | não | aberto |
| 6 | Custo (AD8 + CE7) | Preço sem número, e o C1 tem 37 trocas por mesa | nenhum dado de purga, tempo de máquina, argola ou embalagem | preço abaixo do custo real | números do fatiador e seus custos numa planilha | médio | sim antes de definir preço | aberto |
| 7 | Tag do C2 (CE6) | A tag fica a 6 mm da argola; o plano pedia 10 mm | medida de borda a borda no modelo | leitura curta, ou nenhuma, com as chaves penduradas | testar com argola e chaves; se falhar, tag de 20 mm ou furo mais alto | baixo | não | aberto |

## Veredito

Com ressalvas. Pronto para imprimir o teste, não para vender.

1. Nada foi impresso: estabilidade, encaixe, leitura do NFC e peso ainda são conta.
2. A página que o NFC abre não existe.
3. Custo e preço dependem dos seus números.

## Anexo: os outros achados

- CE2, C3: o teto da janela da cruz imprimia com balanço de 70°. Corrigido com chanfro, agora 39°.
- CE3, C1: o peso era "cerca de 10 g"; são 12 a 13 g. Corrigido.
- CE4, STLs: malhas abertas. Corrigido com `modelos/stl_limpo.py`.
- CE5, C2: pendurado, gira 9,4°. Corrigido girando o símbolo.
- CE9, C1: a capa de cima fica 1 mm no ar sobre as páginas. Conferir no teste.
- CE10, C3: sulco na junção do encosto com a base. Corrigido.
- CE11, plano: faltava o cupom de teste. Corrigido.
- CE12, plano: falta o 3MF por cor. Sai depois que você escolher o conceito.
- CE13, C1: moldura de 0,8 mm. Corrigido para 0,9 mm.
- CE14, print do C3: a legenda dizia escoras a 28°; são cerca de 20°. Corrigido.
- CE15, prints do C1 e do cupom: número velho e afirmação sem prova nas legendas. Corrigido e refeito.
- AD6, C2: aba e alça não foram testadas no bolso nem em queda. Entra na lista de testes.
- AD7, pausa: texto ambíguo. Corrigido para "antes da camada de X mm".
- AD9, C2: só segura em paisagem. Escrever isso no cartão.
- VF2, linha: a capa trocável do seu modelo ficou de fora. Usar o verso para nome da igreja ou do evento.
- VF3, linha: falta item de entrada barato. Medalha plana de 2 cores.
- LC2, peças: sem marca. Marca em baixo-relevo no verso.
- LC3, C2: em pé, a cruz fica 9° torta. Decidir entre reta pendurada e reta em pé.
- LC4, C1: "BÍBLIA" com 4,2 mm (3,4 mm no São Bento), abaixo da regra de 5 mm. Conferir no teste; se borrar, fonte sem serifa.

## Até onde o conselho procurou

Procurou: os três scripts e os STLs (medidas, volume, malha fechada, faces com balanço acima de 45°), a estabilidade com três celulares, a espessura do traço no dourado e nos relevos, as trocas de cor camada a camada, a camada de cada pausa, os 10 prints e as fontes da rodada 1, mais as novas (NXP, ebible.org, Vatican News).

Ficou sem verificar: tudo o que é físico. Impressão real, números do fatiador (tempo, gramas, purga), leitura do NFC através do plástico e perto da argola, atrito em mesa de verdade, resistência no bolso e na queda, reação de comprador, preço de argola e embalagem. A ficha da NXP e a página de licença do ebible.org foram lidas por resumo de busca, não por inteiro.

## Como imprimir o teste

1. No Bambu Studio, importe de uma vez todos os STLs de um conceito, menos o `_tag.stl`, que só serve para o render, e o cupom, que é peça separada. Quando ele perguntar se quer carregar como um objeto só com várias partes, diga sim. As partes já vêm no lugar certo.
2. Escolha o filamento de cada parte. C1: capa preta, páginas creme, ouro (dourado seda, se tiver) e fitinha vermelha. C2 e C3: corpo e ouro.
3. PLA, camada de 0,2 mm, 2 paredes, 15% de preenchimento, sem suporte. Em Qualidade, deixe o gerador de paredes em Arachne, que desenha melhor o traço fino do dourado.
4. Para gastar menos na troca de cor, use a opção de purgar no preenchimento.
5. Pausa: no preview, vá até a camada da tabela (C1 7,0 mm, C2 4,6 mm, C3 3,2 mm), clique com o botão direito no + da barra de camadas e adicione a pausa. Na camada de baixo, o bolso da tag ainda tem de aparecer aberto.
6. Teste a tag com o celular, na mão, antes de colar. Com a peça em cima da chapa de aço da mesa, a leitura falha mesmo com a tag boa.
7. Na pausa, cole a tag no fundo do bolso, aperte bem e continue.
8. Comece pelo cupom do berço (cerca de 4 g). Se o seu celular encaixa nele, o C3 também encaixa.

## Lista de testes

| Teste | Como fazer | Passa se |
|---|---|---|
| Encaixe | C2 e cupom, com o celular com e sem capa | o celular senta no canto, a cerca de 20°, sem forçar |
| Toque e arrasto | tocar e arrastar o dedo no alto da tela, 10 vezes | não tomba e não anda |
| Mesa | repetir o teste de arrasto em vidro e em madeira | não anda em nenhuma das duas |
| NFC | grave um link qualquer com o NFC Tools e teste em Android e iPhone, com argola e chaves penduradas | abre o link encostando no lugar da tag |
| Bolso | uma semana no bolso, com as chaves | não trinca e o dourado não descasca |
| Queda | 10 quedas de 1 m em piso duro | aba e alça não trincam |
| Pendurado | C2 na argola | a cruz fica reta |
| Acabamento do C1 | olhar a borda de baixo da capa de cima e as letras de "BÍBLIA" | a borda não caiu e as letras estão inteiras |

Me mande fotos ou vídeo dos testes e, por mesa, o que o Bambu Studio mostra: gramas de peça, gramas de purga, tempo e número de trocas.

## O mínimo da página do NFC

1. Domínio próprio. Grave na tag sempre um link seu, como seudominio.com.br/t/lote01.
2. Esse link redireciona para o conteúdo. Se o conteúdo mudar, você troca o destino num lugar só e as peças vendidas continuam funcionando.
3. Conteúdo, duas opções. Para o público católico, a Palavra do Dia do Vatican News: o redirecionamento monta o endereço da data de hoje, e você não produz nada. Para os dois públicos, um banco de versículos da Bíblia Livre, com crédito, um versículo por toque, como faz a ZOX. A ARA só com autorização da SBB.
4. Grave com o NFC Tools (app grátis), num registro do tipo URL.
5. Teste num Android e num iPhone.
6. Trave a tag ou ponha senha. Com o link no seu domínio, a trava permanente não te prende, porque o destino muda no servidor.
7. Use um link por lote (t/lote01, t/lote02). Assim você vê quantos toques cada lote teve, e esse número é o teste de demanda.
8. Ponha um QR code no cartão, como reserva para quem não tem NFC.

Posso montar o redirecionamento e a página na rodada 3.

## O que preciso que você me traga

1. Um vídeo do seu modelo falhando com o celular. E duas respostas: os pontos brilhantes são cola? O metal é a lâmina do apontador?
2. O modelo do seu celular, e se usa capa.
3. O modelo e o diâmetro da tag que você tem.
4. As cores do AMS, e se tem dourado seda.
5. Qual conceito imprimir primeiro. Sugiro C2, C1 e o cupom. E se o apontador sai mesmo.
6. Seus custos: filamento por kg, tag, argola. E o preço que você quer cobrar.
7. O público: católico, evangélico ou os dois. Isso decide entre a Palavra do Dia e o versículo por toque.
8. Se já tem domínio, e qual nome quer usar.
9. O programa de CAD que você usa.
10. No C2, se a cruz fica reta pendurada (como está) ou reta em pé.

Do Matheus e do Vitu: os 3 líderes de igreja para ver os prints e dizer se pediriam orçamento.

## Arquivos

- `modelos/c1_biblia_bolso.py`, `modelos/c2_chaveiro_suporte.py`, `modelos/c3_atril_mesa.py`: modelos paramétricos em CadQuery. As medidas ficam no topo de cada arquivo. Rodar com `python3 modelos/c2_chaveiro_suporte.py`.
- `modelos/stl_limpo.py`: exporta e limpa os STLs.
- `modelos/c1_biblia_bolso/`, `modelos/c2_chaveiro_suporte/`, `modelos/c3_atril_mesa/`: um STL por cor e um STEP por conceito. O `c3_cupom_berco.stl` fica na pasta do C3.
- `analise/estabilidade_conceitos.py` e `.md`: conta de estabilidade do C2 e do C3.
- `render/`: página em three.js e roteiro que gera os prints. Precisa de `npm install` dentro de `render/` e de um servidor local na porta 8765, na raiz do repositório.
- `prints/conceitos/`: os 10 prints. `prints/benchmark/`: ZOX e Logos Tap.

## Fontes

- Bíblia Livre, direitos (ebible.org): https://ebible.org/porbr2018/copyright.htm
- NTAG213/215/216, ficha técnica (NXP): https://www.nxp.com/docs/en/data-sheet/NTAG213_215_216.pdf
- Palavra do Dia (Vatican News), exemplo de uma data: https://www.vaticannews.va/pt/palavra-do-dia/2025/11/22.html
- Logos Tap, cartão a US$ 2,99 (atacado): https://wholesale.logostradingpost.com/collections/logos-tap
- ZOX, chaveiro com versículo NFC: https://checkout.zox.co/products/love-like-jesus-bible-verse-keychain
- Força de toque e de gestos na tela (PubMed 28314216): https://www.pubmed.gov/28314216/
- Tag NTAG213 25 mm, 100 unidades (Kabum): https://www.kabum.com.br/produto/1018338/etiqueta-rfid-13-56-mhz-nfc-ntag213-100-unidades
- Leitura de NFC em segundo plano no iPhone (Apple): https://developer.apple.com/documentation/corenfc/adding-support-for-background-tag-reading
- ARA, direitos da Sociedade Bíblica do Brasil: https://dailyverses.net/pt/traducao-biblia/ara
- Reduzir desperdício na troca de cor (wiki Bambu): https://wiki.bambulab.com/en/software/bambu-studio/reduce-wasting-during-filament-change
- As demais fontes estão em `docs/01-ficha-critica-plano.md`.
