# Painel de clientes simulados: roteiro

Rodado em 09/12/2026. Sete agentes, cada um no papel de uma pessoa, sem ver a resposta dos outros. Seis fazem papel de cliente; o sétimo faz o papel do Ricardo lendo o guia de impressão sem contexto.

Isto não é pesquisa de mercado. Agente simulando cliente acha problema de entendimento, de uso e de oferta, mas não prova demanda nem preço: os números de preço daqui são hipótese para testar com gente de verdade (plano no fim de `docs/07-painel-de-clientes.md`).

## O que cada cliente viu

As 6 fotos de `prints/catalogo/` (frente, verso, de lado, cores, ao lado de um cartão de banco, com o celular) e as 3 páginas de `prints/pagina_nfc/` inteiras, cortadas em pedaços para caber na leitura. Foi dito que as fotos são render do modelo 3D, não foto da peça impressa.

## Ficha do produto (igual para todos)

- 31 x 42 x 8 mm, mais ou menos metade da altura de um cartão de banco. A peça pesa uns 5 g sem a argola. PLA impresso em 3D.
- Frente: BÍBLIA SAGRADA e cruz em dourado. Verso: símbolo de NFC e "Aproxime o celular". Argola de 25 mm no canto.
- Cores: preto com dourado (padrão), marrom, vinho, azul-marinho com prata, branco com dourado.
- Chip NFC sem bateria; encostando o celular, abre uma página, sem aplicativo. iPhone XS ou mais novo: aviso no alto da tela, com a tela desbloqueada. iPhone 7 a X: leitor de NFC na Central de Controle. Android: só com NFC, ligado; vários modelos baratos não têm.
- Página por versão: A) Palavra do dia, com WhatsApp, Ouvir, Outra palavra e contador de dias seguidos; B) Lembrança de evento, com nome, data, recado, versículo da família e fotos; C) Igreja, com cultos, culto ao vivo, oração, secretaria, Pix e mapa. O link do chip não muda; o vendedor troca o conteúdo a pedido. Não há painel para o cliente editar.
- Texto bíblico: Bíblia Livre (não é Almeida, NVI nem Ave-Maria). Sem embalagem por enquanto. Preço e prazo não definidos.

## Pessoas e cena de uso

| Pessoa | Perfil | Cena de uso |
|---|---|---|
| Kelly, 31 | Evangélica (Assembleia de Deus), Messejana, líder de célula de 12, atendente de farmácia, Galaxy A34. Dá lembrancinha de Natal todo ano (bombom com versículo, uns R$6). Compra na Shopee e compara preço. | Comprou 1 para testar antes do Natal; encosta, abre a página A e manda no WhatsApp. Pensa nas duas irmãs mais velhas da célula. |
| Dona Socorro, 58 | Católica, Maracanaú, iPhone 11, nunca ouviu falar em NFC. Cuida das 50 lembrancinhas do batizado do neto em fevereiro; orçamento de uns R$400. Conhece terço (R$2 a R$4) e acrílico com nome (R$9 a R$10). | Amostra emprestada; o aviso aparece no alto do iPhone e ela precisa tocar; abre a página B. Pensa no irmão de 70 anos e na madrinha de 25. |
| Pastor Daniel, 42 | Igreja batista de 300 membros em Caucaia, iPhone 13. Congresso de jovens em março (250) e batismo em abril (40). Tesouraria pede 3 orçamentos e nota. Quer logo e nome da igreja. | Amostra; abre a página C com os dados da igreja. Pensa no credenciamento do congresso e no que a igreja precisa controlar. |
| Luana, 24 | Evangélica de igreja jovem, Aldeota, estudante de Design, iPhone 13. Paga R$25 a R$45 em acessório de lojinha de Instagram. Posta stories do que acha bonito. | Comprou 1 para ela; abre a página A. Pensa em postar e em dar à melhor amiga. |
| Seu Raimundo, 52 | Loja de artigos religiosos em Canindé, vende a romeiros. Chaveiro de metal de São Francisco: compra a R$1,50–3 e vende a R$5–10, em caixas de 100 a 500. Galaxy A55. | Amostra do Matheus; abre a página A. Imagina na loja: exposição, balcão, romeiro sem NFC. |
| Seu Antônio, 67 | Católico, aposentado, Sobral, óculos para ler, Moto E sem NFC (ele não sabe). | Ganha da neta no Natal; encosta várias vezes e nada acontece; a neta mostra a página A no celular dela. |
| Ricardo (produção) | A1 Combo com AMS lite, Bambu Studio todo dia, já fez peça com NFC. | Lê `producao/GUIA_IMPRESSAO.md` frio, como se fosse imprimir amanhã, e confere os arquivos citados. |

## Perguntas aos clientes

1. Primeiros 10 segundos, só pelas fotos.
2. Entendeu o NFC? O que confundiu ou deu medo?
3. A cena de uso: o que faz em cada passo e onde trava.
4. Páginas A, B e C: qual faz sentido e o que falta ou sobra.
5. Uma semana depois: ainda encostaria o celular?
6. Preço por unidade na quantidade que compraria: barato a ponto de desconfiar, barato, caro mas compra, caro demais (as quatro perguntas de Van Westendorp).
7. Quantos, para quê e até quando.
8. Os 3 maiores motivos para não comprar.
9. O que mudaria na peça, na página e na entrega.
10. O que faria comprar mais ou indicar.
11. Veredito em uma linha.
12. A frase que mandaria a uma amiga no WhatsApp.

As respostas, sem edição, estão em `respostas/`.
