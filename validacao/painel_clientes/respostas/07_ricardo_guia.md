# Ricardo lendo o guia de impressão sem contexto (agente no papel do Ricardo)

Resposta do agente, sem edição. Painel de 09/12/2026. Algumas afirmações abaixo foram conferidas depois e estão erradas ou exageradas: a conferência está em `docs/07-painel-de-clientes.md`, seção "O teste do guia".

Ricardo aqui. Li o guia frio e conferi os arquivos. Não alterei nada em /home/user/teste_ggp.

**1. Onde eu travaria (WhatsApp pro Samuel)**
- Passo 2: "Qual perfil de filamento uso para o preto e para o dourado (Bambu PLA Basic, Generic PLA, Silk)? E o projeto abre só com 1 filamento. Eu clico em + para criar o 2? Com o AMS lite sincronizado vão aparecer 4 slots."
- Passo 3: "O aviso de 'só geometria' é esperado mesmo? Se as partes dourados abrirem todas no filamento 1, eu sigo ou paro?"
- Passo 4: "Onde fica 'sem borda'? O perfil A1 vem com brim automático. Posso confirmar no Bambu Studio e te mandar print?"
- Passo 6: "Se a pausa na camada 8 aparecer sem o 1,60 na régua, eu aceito qual valor?"
- Passo 9: "A pausa dura uns 10 a 15 min para 12 tags. O bico fica quente parado lá em cima. Pode ou desligo o bico?"
- Passo 11: "Manda uma foto ou vídeo curto da argola entrando. O texto 'volta por fora, encostada no verso' não me ajuda sem ver."
- Passo 12: "Qual é o link? E quem confere antes do lock?"

**2. O que está errado ou com nome diferente na tela**
- Menus certos, tenho certeza: "Add pause" no botão direito do "+", "Set number of instances", tecla A, Textured PEI Plate e o perfil "0.20mm Standard @BBL A1".
- Arachne e passar ferro ficam na aba Qualidade. Acho que está certo, mas confirmo na tela.
- Brim e suporte ficam em abas diferentes (Outros e Suporte), e o brim padrão é automático. O guia não diz isso (certeza).
- A pausa no A1 é M400 U1 e o bico continua quente (certeza). Se a pausa dura muito, o firmware pode esfriar o bico sozinho (não sei).
- O guia diz que a pausa vem "com um terço do tempo, 35 a 45 min". Esse número vem do PrusaSlicer em preto (2h06 ÷ 3). Acho que no Bambu sai diferente. Só vale como estimativa.
- O guia diz que "o fatiamento mostra a pausa certa". Foi no PrusaSlicer 2.7.2. O Bambu Studio nunca fatiou esse arquivo (consta no fatiamento.md). Isso está tratado como conferido e não foi.
- A "ordem no AMS não importa, o mapeamento é na hora de enviar". Acho que é por cor, não pelo número, então o guia fica vago.

**3. O que conferi nos arquivos**
- As partes batem com o guia: 7 no 3MF e 7 STLs. O 3MF diz "capa", o STL diz "corpo".
- Cores batem: capa, páginas e moldura do verso no filamento 1. Moldura, título e cruz da frente e símbolo NFC do verso no filamento 2.
- O 3MF das páginas douradas só muda a parte "páginas" para o filamento 2.
- Medidas: o corpo vai a 31,15 × 42 mm e a altura total é 8,0 mm. Passa na tolerância de 0,2 mm, mas o paquímetro vai ler 31,15.
- Os dourados da frente ficam em z 0 a 0,6 e o relevo do verso em 7,6 a 8,0. A tag de render fica em z 1,0 a 1,2.
- O bolso ocupa 1,0 a 1,4 mm, ou seja, 0,4 mm de altura. Tag de 0,4 mm entra com folga zero.
- O canal começa em z 1,45 e fica a uns 0,25 mm do bolso no plano. Parede fina entre a tag e o canal.
- O 3MF diz "BambuStudio-01.09.00.00" mas não traz perfil nenhum, só geometria. Não sei como o Studio atual lê isso.
- Não conferi se capa e partes douradas se sobrepõem no 3MF, nem quem ganha na sobreposição. O guia também não fala disso.
- O guia diz "argolas de 22 a 28 mm com fio até 2 mm cabem". A tabela do canal calculou 22 mm só com fio 1,6. A 28 × 2,5 está "apertado". A de 20 × 2,0 não cabe. O 22 × 2,0 é extrapolação.
- A imagem final_cores.png mostra cinco combinações (marrom, vinho, azul e prata, branco). O guia só fala de preto e dourado.
- O biblia.step (10 MB) está na pasta e o guia não o cita.

**4. Riscos de produção que o guia não cobre**
- **Tag:** tag de 0,4 mm em bolso de 0,4 mm. Se vier 0,45, o bico arrasta. Nem toda NTAG213 de 25 mm tem 0,4 mm. Falta teste de espessura com paquímetro. Cada tag arrastada é peça perdida.
- **Argola de aço:** fica a 0,25 mm do bolso da tag. Isso pode reduzir o alcance do NFC. O teste do molho de chaves cobre.
- **Pausa:** 12 tags com o bico quente e a mesa a ~55 °C. Risco de queimadura e de a cola soltar. Falta pinça e tempo máximo.
- **AMS lite:** não tem aviso do tempo de cada troca de cor (o A1 é lento) nem da ordem dos slots.
- **Purga:** torre de purga até 8 mm de altura mesmo com troca só no começo e no fim. Gasta filamento e tempo. Fica pior na versão de páginas douradas, com 30 trocas.
- **Placa:** peça com frente na textura e letra fina. A primeira camada em dourado é a mais difícil.
- **Argola:** falta recusar a argola fora da tabela e dizer o que fazer se trincar o canto.
- **Acabamento:** tag descolando depois da pausa, rebarba no bolso e fio na boca do canal.
- **Perda de peça:** falta dizer quantas peças a placa de 12 perde por falha. Depois do lock da tag não tem volta.

**5. O que falta para dizer o custo de uma peça**
- Tempo total da placa de 12 no Bambu Studio.
- Gramas de preto e de dourado.
- Gramas da torre de purga.
- Preço do rolo de cada cor.
- Preço da tag, da argola e da embalagem.
- Percentual de refugo.
- Tempo de mão de obra na pausa e no acabamento.
- Preço da energia.
- Valor do tempo da máquina.

Tudo isso eu só tenho depois da primeira placa. O guia só dá o peso por peça do PrusaSlicer, sem purga.

**6. Os 3 ajustes mais importantes**
1. Trocar o texto "foi conferido" por "foi simulado no PrusaSlicer; o Bambu Studio ainda não fatiou" e pôr tolerância na pausa (cabe só tag ≤ 0,4 mm, com medição).
2. Completar os passos 2 a 4 com o perfil de filamento, o botão + para o segundo filamento, onde fica o brim e o que fazer com o aviso do 3MF.
3. Escrever o tempo máximo da pausa, a segurança do bico quente e o que fazer se a tag estiver grossa ou arrastar.
