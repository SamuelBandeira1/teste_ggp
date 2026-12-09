# Chaveiro NFC: ficha, leitura crítica e plano (rodada 1)

09/12/2026. Status: esperando o seu ok no plano e as fotos do modelo atual. Nada foi modelado ainda.

Segui a skill equipe-nfc-3d. A Biblioteca de domínio e as Armadilhas aprendidas do Projeto não estão nesta sessão, então usei só as regras da skill.

## Ficha do pedido

```
Pedido: produto com NFC para vender, partindo do chaveiro 3 em 1 (suporte de celular + apontador + NFC)
Cliente/leitor: Samuel (decide, imprime e vende). Comprador final ainda não definido
Tipo: criação
Objetivo do cliente: ter um produto bonito, que funcione de verdade e venda, impresso na A1 Combo
Formato de saída (proposto, confirmar): STEP editável + 3MF pronto para o Bambu Studio + cupom de
  teste do encaixe + guia de impressão e montagem + protótipo da página que o NFC abre + este documento
O que já existe: modelo próprio (não segurou o celular, visual sem apelo), fotos a caminho,
  A1 Combo com AMS lite (4 cores), duas ideias de conteúdo: mensagem diária religiosa e página de playlists
Ambiguidades reais:
  1. Quem compra: presente (casal/amigo), cristão no varejo, igreja/evento em lote, estudante
  2. Uso do suporte: vídeo em paisagem ou retrato com toque na tela
  3. Quem produz e mantém o conteúdo que o NFC abre
  4. Canal e preço-alvo
```

## Leitura crítica da ideia

Resumo: tem um produto bom dentro dessa ideia, mas não é o 3 em 1. O apontador atrapalha, o suporte falhou por geometria (tem conserto, com números) e o valor está no que o NFC abre e em para quem você vende.

### 1. O apontador piora o produto

O 3 em 1 já existe de graça. O "Keychain Multitool" do MakerWorld junta apontador (com a lâmina tirada de um apontador comum), suporte de celular e chaves de boca. Quem tem impressora baixa e imprime. Chaveiro impresso simples sai por R$ 4 a R$ 21 na Shopee e na Magalu. Vender utilidade é brigar por preço.

E o apontador cobra das outras funções. A lâmina de aço fica perto da tag, e metal perto da antena desafina o NFC e encurta a leitura. A saída é afastar a tag (as referências falam em espaçador de 2 mm ou mais, e uma tag maior precisou de 7 mm de folga de uma chapa) ou usar tag "para metal", a cerca de R$ 5,49 contra R$ 2,40 da comum. Sobra ainda lâmina afiada no bolso e na mão de criança, grafite sujando o bolso, parafuso e montagem. O adulto que compra um chaveiro bonito não vai apontar lápis.

Recomendação: tirar o apontador do produto principal. Se quiser o público escolar, ele vira outro produto, para a volta às aulas de fevereiro.

### 2. Por que o suporte não segurou o celular

Fiz a conta em `analise/estabilidade_suporte.md`. São três causas prováveis; as fotos vão dizer qual é a sua.

Pé do celular na mesa, chaveiro só como encosto. É o problema da escada: o encosto baixo empurra o pé do celular para a frente. Em retrato, com o encosto a 15 mm de altura, a mesa precisaria de coeficiente de atrito 2,8 para segurar. Nenhuma mesa tem isso. O celular escorrega e deita.

Fenda reta. Numa fenda de 13 mm (para caber capa de 12 mm) com parede de trás de 8 mm, um celular sem capa de 7,5 mm deita a 43°. Aí precisaria de 51 mm de base atrás para não tombar em retrato. O mesmo suporte deixa um celular com capa quase em pé, a 8°. Fenda reta não serve para todo celular.

Retrato com toque na tela. Um toque comum empurra a tela com cerca de 0,5 N. A 20° de inclinação, isso pede 49 mm de base atrás do encosto; arrastar o dedo (perto de 1,2 N) pede 80 mm. Não cabe num chaveiro.

O que funciona no tamanho de chaveiro: aba na frente, piso e encosto inclinado no mesmo corpo. O encosto inclinado fixa o ângulo para qualquer espessura de celular. Com piso a até 2 mm da mesa e base de pelo menos 10 mm de largura, a quina do celular encosta na mesa antes de o conjunto tombar de lado. E uns 27 mm de base atrás do encosto seguram paisagem com toque leve (21 mm pela conta, mais margem). A promessa honesta é: paisagem para vídeo e chamada; retrato só parado.

### 3. O NFC vende, mas o que vende é o que ele abre

A ideia religiosa já existe lá fora, e isso é bom sinal. A ZOX (EUA) vende um chaveiro de couro com versículo por NFC a US$ 15, e estava esgotado quando consultei: cada toque mostra um versículo novo, do tema que a pessoa escolheu. A Logos Tap vende no atacado uma linha inteira (chaveiro US$ 9,99, pulseira US$ 12,99 a 14,99, cartão US$ 2,99, display de balcão) e o toque abre uma página sem app com versículo, devocional e oração. No Brasil, nas buscas que fiz, achei uma pulseira devocional NFC no Mercado Livre e nenhum chaveiro de versículo com NFC. Demanda comprovada lá fora, pouca oferta aqui.

Quatro cuidados:

- Ninguém paga por versículo: há dezenas de apps gratuitos de versículo do dia. A pessoa paga pelo objeto como símbolo e como presente. O NFC é o detalhe que surpreende, não o motivo da compra.
- Chaveiro fica no bolso. Ninguém tira o chaveiro todo dia para encostar no celular, então "mensagem diária" é uma promessa que o próprio formato não ajuda a cumprir. Copiar a mecânica da ZOX resolve: versículo novo a cada toque, sem depender de dia. Hábito diário combina mais com objeto fixo, na cabeceira ou na mesa, onde o celular já fica.
- Conteúdo é operação contínua: banco de versículos, domínio, hospedagem. Se a página sair do ar, o produto que o cliente comprou para de funcionar. E as traduções mais usadas têm dono (a ARA, por exemplo, é © Sociedade Bíblica do Brasil, todos os direitos reservados). Para uso comercial, pedir autorização ou usar tradução livre.
- Nem todo celular lê. Pagamento por aproximação já é hábito (R$ 1 trilhão no 1º semestre de 2026, pela Abecs), mas isso inclui cartão, e não achei número oficial de celulares com NFC no Brasil. No iPhone XS em diante a leitura funciona sem app, mas aparece uma notificação que a pessoa precisa tocar. Solução barata: QR code no cartão da embalagem como reserva.

A ideia da playlist cai num mercado lotado e barato: chaveiro Spotify gravado em inox por R$ 18,81 e mini CD com NFC por R$ 15,88. Só entra com design muito acima disso ou personalização.

### 4. Para quem vender

Utilidade é o que todo mundo copia e ninguém paga caro. O que sustenta preço é significado: fé, presente, lembrança. E o canal que mais combina com o seu negócio é lote: igreja, retiro, congresso, batizado, primeira comunhão, crisma. Pedido de 50 a 300 peças, pago antes, com o NFC abrindo a página da igreja ou do evento, ou o seu banco de versículos. Lote também é o que barateia a impressão multicor (item 5).

Público tem: 56,7% católicos e 26,9% evangélicos no Censo 2022. Só que os dois grupos usam símbolos diferentes (crucifixo e santos de um lado, cruz vazia e versículo do outro). Ou o desenho é neutro (cruz vazia, pomba, peixe) ou sai uma versão para cada.

### 5. Produção na A1 Combo: o custo escondido é a troca de cor

Em peça pequena multicor, o filamento jogado fora na purga pode passar do peso da peça. O wiki da Bambu mostra um cubo que gastaria cerca de 70 g em purga cair para menos de 1 g com as técnicas certas. O que fazer: mesa cheia de cópias (a troca é por camada, não por peça), purga no preenchimento e cor concentrada em poucas camadas, como relevo colorido só no topo.

Duas restrições: o AMS lite não puxa TPU macio (95A ou 85A), então pé de borracha impresso junto não dá; e a tag entra com pausa na camada, colocada à mão, uma pausa por mesa.

### 6. Calendário

Natal é daqui a 16 dias. Não dá para desenvolver, validar e produzir um produto novo a tempo. As próximas janelas são volta às aulas (fevereiro), Páscoa (28/03/2027), Dia das Mães (09/05/2027) e Dia dos Namorados (12/06/2027). Para a linha de fé, a Páscoa é o alvo: são cerca de 15 semanas até lá. Tirando quatro para divulgar, sobram 11 para desenvolver e produzir.

## Direções possíveis

| | A. Presente com NFC | B. Linha de fé com NFC | C. Peça de mesa com NFC |
|---|---|---|---|
| Formato | chaveiro-suporte | chaveiro-suporte primeiro; depois cartão e peça de mesa | peça de cabeceira ou mesa, suporte de verdade |
| Quem compra | quem quer presentear | cristão no varejo e igreja/evento em lote | quem quer um ritual diário em casa |
| O que o NFC abre | playlist, foto ou recado de quem presenteou | versículo novo a cada toque, ou a página da igreja/evento | palavra do dia |
| Concorrência no Brasil | lotada e barata (R$ 15 a 19) | forte lá fora, fraca aqui | pouca |
| Maior risco | personalizar peça por peça come tempo | operar conteúdo e direito autoral | peça maior, menos compra por impulso, frete |
| Encaixe no seu negócio | médio | alto (lote, pago antes) | médio |

Minha escolha é B, começando pelo chaveiro. É onde há demanda comprovada (ZOX, Logos Tap) e pouca oferta aqui; o lote paga antes e reduz a purga de cor; e uma página de NFC serve para várias peças. O suporte fica só se couber na silhueta sem estragar o símbolo. O apontador sai. C fica como segundo produto, se o chaveiro vender.

## Plano

```
Plano: produto NFC vendável, rodada 2 (conceito e modelagem)  Modo: Completo
Métodos: trabalho a ser feito (para quem e para quê), Kano (básico, desempenho, encanta),
  matriz morfológica e matriz de decisão para conceitos, projeto para impressão 3D,
  modos de falha simplificados, teste de demanda antes de produzir

Tarefas:
1. Pesquisador — roteiro de teste de demanda: 3 conceitos renderizados para enquete no Instagram
   e para 10 conversas com líderes de igreja ou organizadores de evento — pronto quando houver
   roteiro e critério de decisão escrito (ex.: 30% escolhem o mesmo conceito; 3 pedem orçamento)
2. Comercial — frase de valor do comprador escolhido + objeção principal respondida — pronto
   quando a frase cabe em uma linha e o comprador repetiria
3. Designer de Peça 3D + NFC — 3 conceitos de silhueta com encaixe de celular e posição da tag,
   escolha por matriz de decisão, modelo paramétrico (STEP + 3MF por cor), cupom de teste do
   encaixe (~15 min de impressão), guia para A1 + AMS lite (cores por camada, pausa da tag, cópias
   por mesa) — pronto quando: (a) a conta mostra paisagem estável com toque de 0,5 N, celular de
   7,5 a 13 mm, com 25% de margem; (b) imprime sem suporte; (c) tag a 10 mm ou mais da argola e
   sem outro metal perto; (d) cor concentrada em poucas camadas. Evidência: renders, tabela de
   estabilidade, prévia do fatiador (tempo e gramas por peça com purga) e foto do seu teste impresso
4. Orçamento e Margem — custo por peça e por mesa cheia (filamento + purga, tag, argola,
   embalagem, tempo de máquina e de mão de obra) e preço em 3 cenários (varejo, lote 50, lote 200)
   contra o benchmark — pronto quando toda linha tem origem. Sem o seu custo real, entrego a
   estrutura e as perguntas
5. Desenvolvedor Web — protótipo da página que o NFC abre (versículo novo a cada toque, por tema,
   sem app, leve) — pronto quando abre sem erro no Android e no iPhone e não estoura a largura do
   celular. Pode ficar para a rodada 3
6. Redator — nome, frase da embalagem e instrução "encoste o celular aqui" — pronto quando passa
   no teste dos 30 segundos
7. Conselho crítico (4 conselheiros) e checagem de entrega antes de te devolver

Benchmark: tabela abaixo
Premissas: você imprime, não o Ricardo — da sua mensagem; tag NTAG213 adesiva de 25 mm — padrão
  de mercado, confirmar; suporte pensado para paisagem — da conta; sem apontador — da crítica,
  você decide
Fora do escopo: produção em série, anúncio em marketplace, embalagem final, banco de versículos
  completo, site completo
```

## Benchmark

Posição da direção B: acima dos concorrentes em forma (peça com símbolo, cor e encaixe de celular) e em personalização por lote; abaixo em escala e em preço de cartão; igual no conteúdo (versículo).

| Referência | O que é | Preço | O que copiar | O que evitar |
|---|---|---|---|---|
| [ZOX, chaveiro "Love Like Jesus"](https://checkout.zox.co/products/love-like-jesus-bible-verse-keychain) (EUA) | chaveiro de couro; NFC mostra versículo novo a cada toque, por tema | US$ 15, esgotado na consulta | versículo novo a cada toque; tema escolhido pela pessoa | depender de app próprio (eles falam em "nosso app"); aqui, página web simples |
| [Logos Tap](https://wholesale.logostradingpost.com/collections/logos-tap) (EUA, atacado) | linha devocional NFC: chaveiro, pulseira, cartão, enfeite de carro, display de balcão | chaveiro US$ 9,99; pulseira US$ 12,99 a 14,99; cartão US$ 2,99 (preço de tabela) | uma página para vários formatos; display para loja ou igreja; versículo + devocional + oração sem app | brigar com cartão de US$ 2,99 usando peça impressa |
| [Keychain Multitool, MakerWorld](https://www.makerworld.com/en/models/1708974) | arquivo grátis: apontador (lâmina de apontador comum) + suporte + chaves de boca | grátis | nada | vender função que qualquer um imprime de graça |
| [Chaveiro Spotify inox](https://www.magazineluiza.com.br/busca/chave+nfc) e mini CD NFC (Magalu) | presente com música | R$ 18,81 e R$ 15,88 | prova de que presente com música vende | entrar nessa faixa de preço sem diferencial |
| [Chaveiros 3D na Shopee](https://melhoraopreco.com.br/ofertas/shopee/6868095) e [na Magalu](https://www.magazineluiza.com.br/busca/chaveiro+3d+mini) | chaveiros impressos simples | R$ 4 a R$ 21 | nada | é o teto de preço de peça sem significado |

Os preços de marketplace vieram de páginas de busca e agregadores e mudam rápido; servem como faixa, não como número exato.

## O que preciso que você me traga

De você:

1. Fotos do modelo atual: de lado, de frente, de cima, com o celular apoiado e no momento em que falha. Se der, o arquivo (STL, 3MF ou STEP).
2. Modelo do seu celular e se usa capa; se puder, de 2 ou 3 pessoas do público que você quer atender.
3. A tag que você tem (NTAG213, 215 ou 216, e o diâmetro) e as cores de filamento que estão no AMS.
4. A direção (A, B ou C) e se o apontador sai mesmo.
5. Seus custos: filamento por kg, preço que paga na tag, quanto tempo de impressão por peça você aceita.
6. O programa de CAD que você usa, para eu entregar num formato que você edite.

Do Matheus e do Vitu, se for a direção B: duas ou três igrejas ou organizadores de evento que topariam ver um protótipo e dar preço.

## Fontes

- Keychain Multitool (MakerWorld): https://www.makerworld.com/en/models/1708974
- ZOX, chaveiro com versículo NFC: https://checkout.zox.co/products/love-like-jesus-bible-verse-keychain
- Logos Tap (atacado): https://wholesale.logostradingpost.com/collections/logos-tap
- Pulseira devocional NFC no Mercado Livre: https://www.mercadolivre.com.br/shorts/clips/bpYV4p/pulseira-devocional-digital-nfc
- Chaveiros NFC e Spotify na Magalu: https://www.magazineluiza.com.br/busca/chave+nfc
- Chaveiros 3D na Shopee (agregador): https://melhoraopreco.com.br/ofertas/shopee/6868095
- Chaveiros 3D na Magalu: https://www.magazineluiza.com.br/busca/chaveiro+3d+mini
- Tag NTAG213 25 mm, 100 unidades, R$ 239,90 (Kabum): https://www.kabum.com.br/produto/1018338/etiqueta-rfid-13-56-mhz-nfc-ntag213-100-unidades
- Tag NTAG213 para metal, 10 unidades por R$ 54,90 (Magalu, loja RFID): https://www.magazineluiza.com.br/marcas/loja-rfid
- Metal perto de tag NFC, espaçador e folga (patentes nos EUA): https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9755309 , https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9947988 e https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12400100
- Leitura de NFC em segundo plano no iPhone (Apple): https://developer.apple.com/documentation/corenfc/adding-support-for-background-tag-reading
- Pagamento por aproximação, 1º semestre de 2026 (Abecs via Mobile Time): https://www.mobiletime.com.br/noticias/19/08/2026/abecs-pgtos-nfc-1s26/
- Censo 2022, religião (Agência Gov): https://agenciagov.ebc.com.br/noticias/202506/censo-2022-catolicos-seguem-em-queda-evangelicos-e-sem-religiao-crescem-no-pais
- ARA, direitos da Sociedade Bíblica do Brasil: https://dailyverses.net/pt/traducao-biblia/ara
- AMS lite e TPU (wiki Bambu): https://wiki.bambulab.com/en/ams-lite/manual/faq
- Reduzir desperdício na troca de cor (wiki Bambu): https://wiki.bambulab.com/en/software/bambu-studio/reduce-wasting-during-filament-change
- Força de toque e de gestos na tela (PubMed 28314216): https://www.pubmed.gov/28314216/
