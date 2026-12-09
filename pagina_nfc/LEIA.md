# Página do chaveiro Bíblia NFC

O que abre quando a pessoa encosta o celular no chaveiro. Não precisa de app. A página toda pesa uns 120 KB.

## Os 3 modos

| Endereço de teste | Modo | Para quem |
|---|---|---|
| `?l=dia` | Palavra de hoje: um versículo por dia, igual para todo mundo, com Enviar no WhatsApp, Ouvir e Outra palavra | venda avulsa e presente |
| `?l=batizado-miguel` | Lembrança de evento: nome, data, recado da família, versículo escolhido e, embaixo, a Palavra de hoje | lembrancinha de batizado, comunhão, crisma, casamento |
| `?l=celula-natal` | O mesmo modo lembrança, para célula ou grupo: nome do grupo, recado da líder e versículo de Natal | lembrancinha de célula, ministério, retiro |
| `?l=igreja-vida-nova` | Igreja: Palavra de hoje, horários dos cultos e botões (ao vivo, oração, secretaria, Pix, mapa) | brinde de igreja, congresso, retiro |

Os de lembrança e o de igreja estão marcados como demonstração (`"demo": true` em `lotes.json`): os botões só explicam o que fariam.

## Opções por lote

Vieram do painel de clientes (`docs/07-painel-de-clientes.md`). Todas ficam em `lotes.json`, no lote.

| Opção | O que faz | Quem pediu |
|---|---|---|
| `"sequencia": false` | Esconde o contador de dias seguidos | pastor (parece jogo) e lojista |
| `"marca": false` | Tira "Chaveiro Bíblia NFC" do rodapé | pastor (a página tem que ser da igreja) |
| `"palavraDoDia": false` | No modo lembrança, mostra só a lembrança | avó do batizado |
| `"logo": "logo.png"` | No modo igreja, põe a logo no lugar da cruz (até 64 px de altura) | pastor |
| `"versiculoTitulo": "..."` | No modo lembrança, troca o título "Versículo escolhido pela família" | líder de célula |

No modo lembrança, data, recado e assinatura são opcionais: o que ficar de fora não aparece.

O texto do "Enviar no WhatsApp" leva só o versículo, a referência e o link, sem a marca: no painel, a líder de célula disse que a marca fazia a mensagem parecer propaganda no grupo.

## Prints

Com o servidor local ligado na raiz do repositório (`python3 -m http.server 8765 --bind 127.0.0.1`), `node pagina_nfc/fotografar.cjs` gera a primeira tela e a página inteira de cada lote em `prints/pagina_nfc/`, como num celular de 390 px de largura, e avisa se houver erro no console ou se a página passar da largura.

## Como a tag aponta para cá

1. A tag guarda um endereço fixo do domínio do Samuel, por lote: `seudominio.com.br/t/batizado-miguel`.
2. O servidor manda esse endereço para a página com `?l=batizado-miguel`. A página também entende `/t/<lote>` direto.
3. Para mudar o que um lote mostra, edite `lotes.json`. As peças já vendidas continuam funcionando, porque a tag não muda.

Num serviço de hospedagem estática (Cloudflare Pages, Netlify ou Vercel), a regra de redirecionamento é uma linha: `/t/:lote  /?l=:lote  302`.

## Versículos

- `versiculos.json` tem 61 versículos conhecidos da Bíblia Livre, que pode ser usada para vender, com crédito (licença CC BY 3.0 Brasil). O crédito já está no rodapé.
- Para trocar ou aumentar o banco: edite a lista `REFS` em `gerar_versiculos.py`, baixe o `porbr2018_vpl.zip` em https://ebible.org/find/details.php?id=porbr2018 e rode `python3 -I pagina_nfc/gerar_versiculos.py caminho/porbr2018_vpl.txt`.
- ARA, ARC, NVI e as Bíblias católicas têm dono. Não copie o texto delas sem licença.

## O que falta para ir ao ar

- Domínio e hospedagem.
- Contagem de toques por lote (no redirecionamento), para saber se o pessoal volta a encostar.
- Áudio do recado no modo lembrança (a família grava no WhatsApp e manda o arquivo).
- Testar a leitura e a abertura em iPhone e Android de verdade, com a peça impressa.
