# Validação do C2 e aposta de produto

09/12/2026. Resposta a duas perguntas suas: "você validou se funciona de verdade?" e "qual produto vai ser o sucesso de vendas?".

## Resposta curta

- Validação: na conta e no modelo 3D, sim. Na mão, não, porque nada foi impresso. O teste que fecha é imprimir o C2 numa cor só (cerca de 6 g), sem pausa e sem tag, e usar com o seu celular.
- Aposta: a Bíblia de bolso com NFC (C1). O suporte de celular não é o que vende.
- Risco da aposta: preço. Lembrancinha religiosa em lote custa de R$ 1 a R$ 10 por peça.

Imagens: `prints/proposta/proposta_rodada2.png` e `prints/proposta/seu_suporte_x_c2.png`.

## O que você contou do seu modelo

- O suporte ficou pequeno, não segura o celular, o eixo ficou rente à mesa e a aba não fica no ângulo certo.
- O apontador derreteu por dentro e ficou pequeno demais.

Isso confirma o diagnóstico da rodada 2: aba sem trava e janela bem mais larga que o celular, que deita uns 40° e passa por cima da borda baixa. Também confirma a decisão de tirar o apontador.

## O C2 contra cada falha do seu modelo

| Ponto | No seu | No C2 | Como foi conferido |
|---|---|---|---|
| Ângulo | a aba gira num eixo rente à mesa e não trava | não tem eixo; os 20° fazem parte da peça e não mudam com a espessura do celular | geometria do modelo |
| Borda de baixo do celular | a janela é mais larga que o celular, que escorrega e deita | berço com piso perpendicular ao encosto e aba na frente; cabe celular com capa de até 13 mm | geometria do modelo |
| Altura do apoio | eixo rente à mesa | o encosto sobe até 36 mm, quase metade da altura do celular deitado | medida no modelo |
| Tombar para trás | com o celular deitado demais, o peso passa para trás da base | 45 mm de base atrás do canto; aguenta 1,52 a 1,90 N, e arrastar o dedo faz até 1,2 N | conta 2D com três celulares de 171 a 235 g |
| Tombar de lado | cartão largo, sem esse problema | placa de 6 mm; a ponta do celular encosta na mesa com 2,2 a 2,4° de inclinação, antes de o conjunto tombar (4,2 a 4,6°) | conta nova em `analise/estabilidade_conceitos.md` |
| Apontador | derreteu por dentro | não tem apontador nem detalhe fino interno; cada camada é a placa inteira | geometria do modelo |

## O que ainda não está validado

- Nada foi impresso.
- Atrito: em mesa lisa, o C2 pode escorregar no arrasto. Ele precisa de atrito de 0,41 a 0,53, e isso não foi medido.
- Celular fora do centro: com mais de 3 mm para um lado, ele fica apoiado na ponta, uns 2° torto.
- Toque na ponta da tela: a conta é de lado. Um toque perto da ponta pode girar o celular no suporte, e só o teste mostra.
- O C2 só segura o celular deitado. Para ele em pé, o C3.

## A aposta de produto

Ninguém garante sucesso de vendas antes de ouvir comprador, e eu também não. A minha aposta é a Bíblia de bolso com NFC (C1), por quatro motivos:

1. O que vende é o símbolo e o presente. Suporte de celular se baixa de graça (MakerWorld), e o apontador não imprime bem nesse tamanho, como o seu teste mostrou.
2. Lá fora há demanda: a ZOX vende chaveiro com versículo por NFC a US$ 15, e a Logos Tap tem uma linha inteira. Aqui, nas buscas que fiz, quase não há oferta com NFC.
3. A Bíblia é reconhecida por católico e evangélico, 56,7% e 26,9% da população no Censo 2022.
4. Lote para igreja e evento é pago antes e divide as 37 trocas de cor por 20 peças por mesa.

O ponto fraco é o preço. Nos resultados de busca da Magalu e do Mercado Livre, a lembrancinha religiosa em lote sai barata: chaveiro de MDF com versículo a cerca de R$ 0,80 cada (kit de 20 por R$ 16,20), mini terço a R$ 1,90 (10 por R$ 18,99) e chaveiro de acrílico personalizado a R$ 9,50 (10 por R$ 95). Só a tag NFC custa R$ 2,40. Chaveiro impresso em 3D aparece entre R$ 11 e R$ 38. Então o C1 precisa ser vendido acima da lembrancinha comum: como presente no varejo (Páscoa) ou como lembrancinha especial de batizado, crisma e casamento, onde o concorrente é o acrílico de R$ 9,50.

Se as 37 trocas de cor pesarem no custo, a saída é a sua ideia da capa trocável: bandeja e capa impressas separadas, numa cor cada, com a tag colada embaixo da capa. Assim não precisa de pausa, e a capa vira o lugar da personalização por lote.

## O teste que confirma ou derruba a aposta

Uma semana, sem produzir nada:

1. Mostrar a imagem da proposta a 3 igrejas ou organizadores de evento. Perguntar quanto pagam hoje por lembrancinha e se pagariam o seu preço por esta.
2. Mostrar a 10 pessoas do público. Perguntar qual das três peças comprariam de presente, e por quanto.
3. Critério: se nenhuma igreja pedir orçamento e menos de 3 em 10 pessoas escolherem o C1, a aposta está errada e a gente revê.

Para dizer o preço, preciso do seu custo: filamento por kg, tag, argola e o tempo e a purga que o Bambu Studio mostrar.

## Fontes

- Preços de lembrancinha: resultados de busca de 09/12/2026, que mudam rápido e servem como faixa. Magalu, kit crisma: https://www.magazineluiza.com.br/busca/kit%2Bcrisma ; Magalu, chaveiro kit: https://www.magazineluiza.com.br/busca/chaveiro+kit ; Magalu, chaveiro Deus: https://www.magazineluiza.com.br/busca/chaveiro+deus
- ZOX, chaveiro com versículo NFC: https://checkout.zox.co/products/love-like-jesus-bible-verse-keychain
- Logos Tap (atacado): https://wholesale.logostradingpost.com/collections/logos-tap
- Keychain Multitool (MakerWorld): https://www.makerworld.com/en/models/1708974
- Censo 2022, religião: https://agenciagov.ebc.com.br/noticias/202506/censo-2022-catolicos-seguem-em-queda-evangelicos-e-sem-religiao-crescem-no-pais
- Tag NTAG213, 100 unidades (Kabum): https://www.kabum.com.br/produto/1018338/etiqueta-rfid-13-56-mhz-nfc-ntag213-100-unidades
