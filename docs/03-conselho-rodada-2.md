# Conselho crítico da rodada 2 (ata bruta)

09/12/2026. Modo Completo: quatro conselheiros, e cada um escreveu a crítica inteira antes de ler a do próximo. Esta é a rodada bruta, com todos os achados. O resumo, o top 7 e o veredito estão em `docs/02-conceitos-rodada-2.md`.

Critério de sucesso, em uma linha: três conceitos que você consiga imprimir na A1 Combo sem suporte, que segurem o celular com folga calculada, com o NFC lendo, e com um caminho claro até virar produto vendável.

O que foi avaliado: o diagnóstico do seu modelo, os três conceitos (C1 Bíblia de bolso, C2 chaveiro-suporte, C3 atril de mesa), os STLs e STEPs em `modelos/`, a conta em `analise/estabilidade_conceitos.md` e os 10 prints em `prints/conceitos/`.

Os achados têm código por conselheiro (CE, AD, VF, LC) para não confundir com o nome dos conceitos (C1, C2, C3). Na coluna Status, "corrigido" quer dizer que mudei o modelo ou o texto e conferi de novo. "Aberto" quer dizer que depende de teste impresso ou de decisão sua.

## 1. Cético: cadê a prova?

Três números refeitos:

- Peso do C1. Eu tinha dito "em torno de 10 g". O STL tem 13,4 cm³. Com parede de 0,84 mm, 15% de preenchimento e PLA a 1,24 g/cm³, dá 12 a 13 g.
- Folga no arrasto do dedo. A primeira versão do C2 aguentava 5% acima do arrasto (1,2 N), e a do C3, 8%. A regra que eu mesmo escrevi pede pelo menos 20%.
- Distância da tag à argola no C2. O plano pedia 10 mm ou mais. O modelo tem 6,07 mm, de borda a borda.

Uma legenda também estava errada: o print do C3 dizia escoras a 28°, e a geometria tem cerca de 20°.

Três afirmações rastreadas até a origem:

- Toque de 0,5 N e arrasto de 1,2 N: estudo no PubMed 28314216. Confere.
- Tag a R$ 2,40: Kabum, 100 unidades por R$ 239,90. Confere.
- Bíblia Livre com licença aberta e trava da NTAG213: vieram de resumo de busca da página do ebible.org e da ficha técnica da NXP. Não li nenhuma das duas inteira. Confere em parte.

"Se estivesse errado, alguma conferência pegaria?":

- Estabilidade: é conta 2D, de corpo rígido, sem atrito medido. Só o teste impresso pega erro aqui.
- Imprime sem suporte: a conferência de faces com balanço acima de 45° pega a geometria, e pegou a janela do C3. Não pega ponte ruim nem canto levantando da mesa.
- NFC lendo através do plástico e perto da argola: nenhuma conferência minha pega. Só o teste.
- STL fechado: a conferência do trimesh pega, e pegou.
- Moldura e texto legíveis: a medição de traço fino pega a geometria, e pegou a moldura do C1. Não diz como o dourado sai na prática.

| # | Onde | Problema | Evidência | Consequência se sair assim | Correção | Esforço | Bloqueante? | Status |
|---|---|---|---|---|---|---|---|---|
| CE1 | C2 e C3, base atrás do berço | Folga no arrasto abaixo da regra de 20 a 30% | 1ª versão: C2 com 5%, C3 com 8%, celular de 200 g | o celular tomba quando a pessoa arrasta o dedo no alto da tela | C2: cauda de 42,5 para 46,5 mm. C3: base de 124 para 132 mm. Agora o C2 tem folga de 27 a 59% e o C3, de 28 a 45%, com três celulares de 171 a 235 g | baixo | sim | corrigido |
| CE2 | C3, janela da cruz no encosto | O teto da janela imprimia com balanço de 70° | conferência das faces viradas para baixo, fora da mesa | teto da cruz cai ou sai com fios; peça de 60 g perdida | chanfro de 3 mm na frente da janela. O teto ficou com 39°, e nenhuma face passa de 45° | baixo | sim | corrigido |
| CE3 | C1, peso | Eu disse "em torno de 10 g" | STL de 13,4 cm³; conta de parede e preenchimento | custo de filamento e frete subestimados em cerca de 25% | número corrigido para 12 a 13 g. O peso real sai do fatiador | baixo | não | corrigido |
| CE4 | STLs dos três conceitos | Malhas abertas: triângulos de área zero nas junções arredondadas | trimesh acusava malha não fechada | o fatiador pode consertar errado ou reclamar | `modelos/stl_limpo.py` limpa na exportação. Todos os STLs fecham agora | baixo | não | corrigido |
| CE5 | C2 pendurado | Pendurada, a peça gira 9,4°, porque o centro de massa não fica embaixo do furo | conta pelo perfil, `inclinacao_pendurado()` | a cruz fica torta no chaveiro, que é o uso principal | o símbolo sai girado 9,4° no modelo para ficar reto pendurado. Efeito colateral em LC3 | baixo | não | corrigido |
| CE6 | C2, tag e argola | Tag a 6,07 mm do furo da argola; o plano pedia 10 mm | medida de borda a borda no modelo | argola e chaves podem encurtar ou impedir a leitura | testar a leitura com argola e chaves penduradas. Se falhar, tag de 20 mm ou furo mais alto | baixo | não | aberto |
| CE7 | C1, troca de cor | 37 trocas de filamento por mesa | contagem por camada: fita e capa nas 5 primeiras, páginas e capa em 30, ouro no topo | tempo de máquina e purga altos; o custo real é desconhecido | mesa cheia, com cerca de 20 peças, divide as trocas. Medir no fatiador. Se pesar, versão com capa e páginas da mesma cor, sem fitinha e com ouro no topo (1 troca) | médio | não | aberto |
| CE8 | Todos | Nada foi impresso | nenhuma foto de teste, nenhum número do fatiador | estabilidade, encaixe, leitura do NFC, peso e tempo são só conta e render | imprimir C2, C1 e o cupom e rodar a lista de testes do docs/02 | médio | sim para produzir; não para esta rodada | aberto |
| CE9 | C1, capa de cima | A capa passa 1 mm além do bloco de páginas, e a parte de baixo dela fica no ar | recuo de 1,0 mm no modelo | a borda de baixo da capa de cima pode cair um pouco | 1 mm costuma imprimir bem. Olhar no teste; se cair, recuo de 0,6 mm | baixo | não | aberto |
| CE10 | C3, pé do encosto | O encosto inclinado nascia rente à base e deixava um sulco em cunha na junção | geometria do encosto | ponto fraco e lugar de acumular sujeira | o encosto agora entra 3 mm na base | baixo | não | corrigido |
| CE11 | Plano da rodada 1 | O cupom de teste do encaixe foi prometido e não estava feito | plano, tarefa 3 | você imprimiria 60 g do C3 só para testar o berço | `c3_cupom_berco.stl`: fatia de 12 mm do berço do C3, cerca de 4 g | baixo | não | corrigido |
| CE12 | Plano da rodada 1 | O 3MF por cor foi prometido e não estava feito | plano, tarefa 3 | você monta as cores à mão no Bambu Studio | guia de montagem no docs/02. O 3MF de produção sai depois que você escolher o conceito | baixo | não | aberto |
| CE13 | C1, dourado | Moldura de 0,8 mm, abaixo de 2 linhas de bico (0,84 mm) | medição do traço: 51% do dourado da versão Bíblia ficava mais fino que 2 linhas | moldura sai com uma linha só, falhada | moldura de 0,9 mm. Agora só 5% do dourado fica abaixo de 2 linhas, quase tudo nas serifas da palavra BÍBLIA | baixo | não | corrigido |
| CE14 | Print do C3 | A legenda dizia escoras a 28° | geometria das escoras: cerca de 20° | número errado no material que você vai mostrar | legenda corrigida | baixo | não | corrigido |
| CE15 | Prints do C1 e do cupom | Legendas com número velho e afirmação sem prova | o C1 dizia "cerca de 10 g", "pausa na camada de 6,8 mm", "o metal fica a 19 mm da tag" (é 17,5 mm do furo) e "aguenta o puxão do chaveiro" (nunca testado); o cupom dizia "uns 20 minutos" sem número do fatiador | você repetiria no anúncio uma promessa que pode não se cumprir | legendas reescritas e os três prints refeitos | baixo | não | corrigido |

## 2. Advogado do Diabo: por que isso vai dar errado?

Pre-mortem. Daqui a um mês, as peças voltaram ou ninguém comprou. As causas mais prováveis:

1. A pessoa encostou o celular e nada aconteceu: NFC desligado no Android, notificação ignorada no iPhone, antena do celular em outro ponto.
2. A página saiu do ar ou mudou de endereço, e todas as peças vendidas pararam juntas.
3. Alguém regravou a tag (brincadeira no grupo de jovens) e a peça passou a abrir outra coisa.
4. O C2 andou para trás na mesa de vidro e o cliente concluiu que "não segura".
5. O preço não fechou, porque purga e tempo de máquina comeram a margem.
6. A igreja não quis uma tradução que ela não usa, ou a página usou a ARA sem autorização.

O melhor argumento contra: um cartão NFC de PVC faz o mesmo trabalho. A Logos Tap vende por US$ 2,99. Cabe na carteira, não escorrega, não tem troca de cor nem pausa na impressão. Se o valor está no que o NFC abre, o cartão ganha em preço e em escala. A peça impressa só ganha se valer por si, como símbolo, presente ou lembrança do evento. Então o desenho tem de vender sem o NFC, e o NFC entra como bônus.

Efeitos de segunda ordem:

- O conteúdo vira obrigação permanente. Cada lote vendido aumenta o tempo que a página precisa ficar no ar.
- Venda em lote concentra o risco. Um lote com tag que não lê são 200 reclamações de uma vez, na mesma igreja.
- A promessa de "só paisagem" do C2 bate de frente com o vídeo vertical (Reels, TikTok, chamada de vídeo).

| # | Onde | Problema | Evidência | Consequência se sair assim | Correção | Esforço | Bloqueante? | Status |
|---|---|---|---|---|---|---|---|---|
| AD1 | Uso pelo comprador | A pessoa encosta e nada acontece | no iPhone aparece uma notificação que precisa de toque (Apple); no Android o NFC pode estar desligado; a antena muda de lugar em cada celular | "não funciona" na primeira tentativa, devolução ou avaliação ruim | cartão "como usar" com QR de reserva e ícone de NFC na peça (LC1) | baixo | não | aberto |
| AD2 | Tag | Tag sem trava | a NTAG213 tem trava permanente e senha de 32 bits (ficha da NXP); nada no plano manda usar | qualquer pessoa com o app NFC Tools regrava a tag | gravar o link e travar, ou pôr senha, antes de vender | baixo | não nesta rodada; sim antes de vender | aberto |
| AD3 | Link gravado na tag | Link direto para site de terceiro | a Palavra do Dia do Vatican News tem um endereço por data | se o site mudar o endereço, todas as peças vendidas quebram, e tag travada não se regrava | gravar sempre um link do seu domínio que redireciona. O destino muda num lugar só | baixo | não nesta rodada; sim antes de vender | aberto |
| AD4 | Conteúdo | A página do NFC não existe, e a tradução mais usada tem dono | ARA é © Sociedade Bíblica do Brasil; a Bíblia Livre está em Creative Commons Atribuição 3.0 Brasil, segundo a página dela no ebible.org (corrigido em 09/12/2026; antes dizia 4.0) | sem página, a peça não faz nada; com ARA, risco de notificação | Bíblia Livre com crédito, ou redirecionar para a Palavra do Dia do Vatican News (link não é cópia) | médio | não nesta rodada; sim antes de vender | aberto |
| AD5 | C2 na mesa | No arrasto, o C2 pode escorregar antes de tombar | para não deslizar, precisa de atrito de 0,41 a 0,53 (conta). O atrito do PLA na sua mesa não foi medido | o suporte anda para trás e o cliente acha que não segura | testar em vidro e em madeira. Se deslizar, 2 pezinhos de silicone adesivos embaixo da cauda | baixo | não | aberto |
| AD6 | C2, resistência | A aba da frente (2,4 x 3 mm) e a parede em volta do furo (2,75 mm) nunca foram testadas | medidas do modelo. A peça imprime deitada, então o esforço fica no plano das camadas, o que ajuda | aba ou alça quebra no bolso ou numa queda | queda de 1 m, 10 vezes, e uma semana no bolso com chaves. Se trincar, parede de 3,5 mm | baixo | não | aberto |
| AD7 | Pausa da tag | O texto da pausa era ambíguo ("pausa em z = 6,8") | o fatiador nomeia a camada pela altura do topo; pausa na camada errada fecha o bolso antes de a tag entrar | tag fora do lugar ou peça perdida | escrito agora como "pausa antes da camada de X mm", e conferir no preview que o bolso ainda está aberto na camada de baixo | baixo | não | corrigido |
| AD8 | Custo | Custos fora da conta | nenhum número de purga, tempo de máquina, argola, cartão, embalagem, domínio ou taxa de marketplace | preço abaixo do custo real | planilha de custo com os seus números, incluindo purga e tempo do fatiador | médio | não nesta rodada; sim antes de definir preço | aberto |
| AD9 | Promessa do C2 | Só segura em paisagem | conta da rodada 1: retrato com arrasto pede 80 mm de base | quem compra para vídeo vertical se frustra | escrever "paisagem, para vídeo e chamada" no cartão. Retrato fica com o C3 | baixo | não | aberto |

## 3. Visão de Fora: por que estamos fazendo assim?

Objetivo em uma frase: vender, com margem, um objeto com NFC que as pessoas queiram dar ou usar, feito na A1 Combo.

É o caminho mais curto? Em parte. Os conceitos resolvem o que falhou no seu modelo (o suporte e a cara de livro). Só que o caminho mais curto até vender passa por saber se alguém compra, e isso ninguém testou.

Três referências de mercado:

- ZOX: chaveiro de couro, versículo novo a cada toque, US$ 15. Copiar: conteúdo por toque, não por dia.
- Logos Tap: linha inteira, cartão a US$ 2,99, display de balcão. Copiar: um conteúdo para vários formatos e um display para loja ou igreja.
- Keychain Multitool (MakerWorld): o 3 em 1, de graça. Lição: função se copia de graça.

Duas alternativas radicais:

1. Dez vezes mais simples: medalha plana de 2 cores, tag na pausa e link do seu domínio que redireciona para a Palavra do Dia do Vatican News ou para um versículo da Bíblia Livre. Sem suporte, 1 troca de cor por mesa, conteúdo pronto. Teste barato: imprimir 10, dar a 10 pessoas do público e contar quantas ainda tocam depois de 7 dias (o redirecionamento conta os acessos).
2. Vender para a igreja, não para a pessoa: o C3 vira display de balcão, como o da Logos Tap, e o C1 ou a medalha vai em lote com a página da paróquia. Teste barato: mostrar os prints e um preço a 3 líderes de igreja e contar quantos pedem orçamento.

| # | Onde | Problema | Evidência | Consequência se sair assim | Correção | Esforço | Bloqueante? | Status |
|---|---|---|---|---|---|---|---|---|
| VF1 | Plano | Nenhum comprador viu os conceitos | a tarefa 1 do plano (enquete e 10 conversas) não foi feita | otimizar uma peça que ninguém quer | mostrar os prints a 10 pessoas do público e a 3 líderes de igreja antes de produzir. Critério: 30% escolhem o mesmo conceito, ou 3 pedem orçamento | baixo | não | aberto |
| VF2 | Seu modelo | A capa trocável do seu modelo ficou de fora dos conceitos | seu modelo tinha capa trocável; os três conceitos têm capa fixa | perde a personalização barata por lote (igreja, evento) | no C1, nome da igreja ou do evento em baixo-relevo no verso, sem troca de cor; ou voltar com a placa trocável | médio | não | aberto |
| VF3 | Linha de produto | Não existe item de entrada barato | o mais leve dos três é o C2 (cerca de 6 g); o cartão de PVC da Logos Tap custa US$ 2,99 | lote grande de igreja fica caro | medalha plana de 2 cores (alternativa 1) como item de lote | médio | não | aberto |

## 4. Lente do Cliente: quem recebe entende e age?

Trinta segundos olhando a foto do produto, como quem rola o Instagram:

- C1: entende em 2 segundos que é um chaveiro de Bíblia. Não percebe que tem NFC nem o que ele faz.
- C2: entende "chaveiro com cruz". Só percebe que vira suporte se vir a foto de uso. Não vê o NFC.
- C3: entende "suporte de celular com cruz". "PALAVRA DE HOJE" sugere conteúdo, mas não diz como chegar nele.

As três perguntas que essa pessoa faria:

1. O que acontece quando encosto o celular? Hoje, nada: a página não existe.
2. Funciona no meu iPhone? Sim, do XS em diante, com uma notificação para tocar. Isso não está escrito em lugar nenhum.
3. Dá para fazer com o nome da minha igreja ou do evento? Os conceitos não preveem.

O próximo passo não é óbvio. Nenhuma peça diz "encoste o celular aqui", e não há cartão nem QR. As peças também não têm marca. Os prints têm legendas internas, como preço da tag e medidas, o que serve para você e não serve para anúncio.

| # | Onde | Problema | Evidência | Consequência se sair assim | Correção | Esforço | Bloqueante? | Status |
|---|---|---|---|---|---|---|---|---|
| LC1 | As três peças | Nada indica o NFC | nenhum ícone ou texto nas peças | o comprador não descobre a função que diferencia o produto | ícone de NFC em baixo-relevo no verso, sem troca de cor, e cartão "como usar" | baixo | não | aberto |
| LC2 | As três peças | Sem marca | nenhuma marca em peça, cartão ou render | quem ganha de presente não sabe de onde veio | marca em baixo-relevo no verso e no cartão | baixo | não | aberto, depende do nome |
| LC3 | C2 em pé | No suporte, a cruz aparece 9° torta | efeito do CE5: o símbolo foi girado para ficar reto pendurado | na foto de uso e na mesa, a peça parece mal feita | escolher entre reto pendurado (atual) e reto em pé. A correção de verdade é levar o furo para a linha do centro de massa, na próxima rodada | médio | não | aberto |
| LC4 | C1, texto | BÍBLIA tem 4,2 mm de altura (3,4 mm na versão São Bento), abaixo dos 5 mm que eu te passei no diagnóstico | tamanho no código; medição: 5% do dourado fica abaixo de 2 linhas de bico, quase tudo nas serifas dessa palavra | serifas somem e a palavra borra. A crítica que fiz ao seu modelo vale para o meu | conferir no preview e no teste. Se borrar, fonte sem serifa ou tirar a palavra, porque o formato já diz que é Bíblia | baixo | não | aberto |

No C3, "PALAVRA DE HOJE" tem 5 mm e só 1% do relevo fica abaixo de 2 linhas. Passa.

## Convergências

Achado apontado por dois conselheiros é sinal mais forte:

- CE8 + VF1: nada foi testado no mundo real, nem a peça nem o comprador.
- CE1 + AD5: arrasto no C2. O tombamento foi corrigido; o deslizamento continua aberto.
- AD1 + LC1: o comprador não sabe que tem NFC nem como usar.
- AD3 + AD4: a página do NFC, de onde vem o conteúdo e quem controla o link.
- AD8 + CE7: custo, com as 37 trocas do C1 no centro.
- CE5 + LC3: a inclinação do C2 pendurado contra a cruz torta em pé.
- VF2 + LC2: o verso das peças é o lugar da marca e da personalização por lote.
- CE6 + AD1: leitura do NFC, com a tag perto da argola e o comprador sem instrução.

## Contagem

31 achados com evidência: 15 do Cético, 9 do Advogado, 3 da Visão de Fora e 4 da Lente do Cliente. Treze são sobre o que falta (CE8, CE11, CE12, AD1, AD2, AD3, AD4, AD8, VF1, VF2, VF3, LC1, LC2), mais de um terço. Onze estão corrigidos e vinte, abertos.
