# Cartão da embalagem

Cartão de 60 × 90 mm que vai solto no saquinho com o chaveiro. A frente diz o que o chaveiro faz e mostra onde encostar o celular. O verso traz os 3 passos, um QR para quem não tem NFC, o aviso de que não mexe no banco e, se você quiser, o WhatsApp de ajuda.

Por que existe: no painel de clientes (`docs/07-painel-de-clientes.md`), os seis travaram no mesmo ponto. O chaveiro não se explica sozinho, ninguém sabe se o próprio celular lê, e quem não tem NFC fica com uma peça muda.

## Gerar

Com o servidor local ligado na raiz do repositório (`python3 -m http.server 8765 --bind 127.0.0.1`):

```
python3 embalagem/gerar_cartao.py --lote dia
python3 embalagem/gerar_cartao.py --lote batizado-miguel --modo lembranca \
    --evento "Lembrança do Batizado" --nome Miguel --data "14 de dezembro de 2025"
node embalagem/imprimir_cartao.cjs dia batizado-miguel
```

A lembrança sai em creme com azul e a Palavra de hoje em preto com dourado; `--tema claro` ou `--tema escuro` troca. A prévia do tema claro mostra o chaveiro branco com azul.

Sai em `embalagem/saida/`: `cartao_<lote>.pdf` para imprimir, `previa_<lote>.png` com os dois lados e o chaveiro em tamanho real, e o `.html` que gera os dois. O script avisa se algum texto passar da borda.

## Antes de imprimir

1. Gere com `--dominio seudominio.com.br`. Sem ele, o QR aponta para example.com e o verso diz "código de exemplo". O lote do cartão tem que ser o mesmo gravado na tag.
2. Ponha a ajuda: `--ajuda "WhatsApp (85) 9xxxx-xxxx"`. A avó do batizado e o Seu Antônio pediram um número para quem não conseguir abrir.
3. Imprima um e leia o QR com a câmera de dois celulares, um iPhone e um Android.
4. Para a gráfica, gere com `--sangria 2` (ou a sangria que ela pedir): o fundo passa 2 mm do corte e a página fica com 64 × 94 mm. Papel couché de 250 a 300 g, 4 cores frente e verso, corte em 60 × 90 mm. A moldura da frente fica a 3 mm do corte: pergunte a tolerância de corte da gráfica.
5. O Chrome arredonda o tamanho do PDF em até 0,2 mm para menos. Para a gráfica não muda nada.

## Saquinho

Organza de 10 × 15 cm. No de 9 × 12 cm o cartão, que tem 9 cm de altura, fica justo embaixo do cordão.

## O que o cartão promete

- "Não mexe no seu banco nem nas suas senhas": vale enquanto a página não pedir login, pagamento nem dado pessoal. Se um dia pedir, o texto muda.
- "No Android, a página abre sozinha, com o NFC ligado": só em celular com NFC. Quem não tem usa o QR, e o cartão diz que precisa de internet.
- "Tente perto da câmera ou no meio": a antena muda de lugar em cada celular. Confira na primeira peça impressa com os celulares que tiver à mão.
