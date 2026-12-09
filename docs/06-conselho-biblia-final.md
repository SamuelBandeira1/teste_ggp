# Conselho crítico da Bíblia NFC final

09/12/2026. Modo completo, com os 4 conselheiros, sobre a entrega montada: modelo, STLs, os dois 3MF, guia do Ricardo, `docs/05`, análises e as 10 imagens enviadas.

Critério de sucesso: o Ricardo imprime a Bíblia no A1 a partir do 3MF e do guia sem perguntar nada, e a peça sai centrada, com a frente texturizada, a argola pela cabeça do livro e o NFC lendo.

Veredito: **COM RESSALVAS.** Dois achados eram bloqueantes e já foram corrigidos (legenda com medida errada e tag sem trava). Não ficou nenhum bloqueante aberto.

## Os 7 achados mais graves

| # | Onde | Problema | Evidência | Correção | Bloqueante | Situação |
|---|---|---|---|---|---|---|
| 1 | Renders e prancha (Cético e Lente do Cliente) | Legenda dizia 30 × 42 × 7,6 mm e "sai liso da placa texturizada" | Caixa das 7 partes: 31,15 × 42 × 8,0 mm. Placa texturizada deixa textura, não liso. | Legenda "31 × 42 × 8 mm por fora" e "pega a textura da placa"; render da frente e prancha refeitos e reenviados | sim | corrigido |
| 2 | Guia, passo 12 (Advogado) | Guia mandava não travar a tag e não dizia quando travar. Tag destravada em peça vendida pode ser regravada por qualquer celular. | Texto anterior do passo 12 | Gravar um link de redirecionamento do Samuel e travar depois de conferir | sim | corrigido |
| 3 | Posição da tag (Advogado e Lente do Cliente) | O símbolo NFC está no verso, mas a tag fica a 1 mm da frente e a uns 6,5 mm do verso | Bolso de 1,0 a 1,4 mm (a tag de 0,2 mm do render fica de 1,0 a 1,2; corrigido em 09/12/2026, antes dizia que o bolso ia até 1,2); verso em 7,6 mm, 8,0 com relevo | Teste na 1ª peça com capinha, 2 celulares e chaves penduradas. Se falhar, bolso no meio da peça e pausa na metade da impressão. | não | ressalva |
| 4 | 3MF (Cético) | Nunca foi aberto no Bambu Studio, que não roda aqui | Formato montado a partir do código do Bambu Studio (`bbs_3mf.cpp`); relido pelo script e aberto no PrusaSlicer | Passo 3 do guia confere as 7 partes; plano B com as STLs | não | ressalva |
| 5 | Pausa (Advogado) | Placa sem pausa sai com 12 peças sem NFC, e o 3MF não leva a pausa | Bambu Studio só carrega pausa de 3MF com perfil completo (`Plater.cpp`) | Quadro "três coisas que não podem faltar" no topo do guia; projeto salvo leva a pausa | não | corrigido |
| 6 | Modelo (Visão de Fora e Lente do Cliente) | Não tem campo para nome de igreja, evento ou data, que é onde a aposta de venda põe o dinheiro (`docs/04`) | Texto do verso é fixo | Próxima rodada: linha de texto personalizável no verso | não | falta |
| 7 | Conteúdo do NFC (Visão de Fora) | A página que a tag abre ainda não existe, e é o conteúdo que as referências vendem: versículo novo a cada toque na ZOX, página com versículo, devocional e oração na Logos Tap (`docs/01`) | `docs/02` lista o mínimo da página; nada construído | Link de redirecionamento do Samuel (achado 2) e a página como próxima entrega | não | falta |

## Os outros achados

- Cético: `docs/05` dizia que o título perde só pontas de serifa; o teste de traço fino marca também o bico do A e partes do "NFC" do verso. Frase corrigida para o que o fatiador e o teste mostram.
- Cético: "pausa em 35 a 45 min" é conta minha sobre o G-code do PrusaSlicer (pausa com 26,5% do tempo, numa placa de 2h17). O guia diz "mais ou menos um terço do tempo da placa". Se errar, a impressora só espera.
- Advogado: colar a tag, passar a argola, gravar e travar a tag são trabalho manual por peça que ainda não está no custo. Medir na primeira placa de 12.
- Advogado: a versão com páginas douradas tem 30 trocas por placa, contra 6. Precisa de preço próprio ou ser só sob encomenda.
- Visão de Fora: alternativa 10 vezes mais simples para produzir: peça numa cor só e, no verso, um adesivo NFC já impresso com o símbolo, num rebaixo raso. Sem pausa, sem troca de cor e com a tag do lado do símbolo. Teste barato: 10 adesivos impressos e as duas versões mostradas a 10 pessoas.
- Lente do Cliente: o Ricardo vai perguntar qual dourado usar e onde comprar tag de até 0,4 mm. O guia dá a medida, não o fornecedor. Vai na lista do que o Samuel precisa trazer.
- Lente do Cliente: quem ganha a peça de presente não sabe o que acontece ao encostar o celular. Falta definir cartão ou embalagem que explique.
- Lente do Cliente: a fitinha da peça do Samuel saiu sem aviso. Explicado em `docs/05`.

Achados sobre o que falta: 6 de 16 (personalização, página do NFC, custo do trabalho manual, fornecedor da tag e do dourado, cartão ou embalagem, aviso da fitinha).

## Até onde o conselho procurou

Conferido: caixa envolvente e malhas das 7 partes, os dois 3MF relidos (partes e filamentos), o G-code do PrusaSlicer (pausa, pontes e tempo até a pausa), a imagem de traços finos, a conta do canal da argola, o guia, `docs/05` e as imagens enviadas.

Sem verificar: comportamento do Bambu Studio, impressão de verdade, leitura do NFC, argola real e a cor do dourado com a textura da placa. Tudo isso cai no teste da primeira peça.

## Mudança depois do conselho

09/12/2026, a pedido do Samuel, com a foto da peça azul dele: o furo da argola saiu do meio da cabeça do livro (canal em U) e foi para o canto de cima, do lado da lombada. Refeitos a conta do canal, o fatiamento, os dois 3MF, os renders, o guia e o `docs/05`. Números que mudaram: além das argolas de 22 a 28 mm, agora cabe também a de 20 mm com fio fino; canto de 4,1 mm segurando a argola (antes parede de 2,4 mm), 5,2 a 5,5 g por peça, placa de 12 em 2h06 só em preto, pausa com uns 28% do tempo da placa. Os achados acima continuam valendo; o da pausa "em 35 a 45 min" segue de pé com os números novos.
