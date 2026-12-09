"""
Piso de custo da Bíblia NFC e quanto sobra em cada faixa de preço do painel de clientes.

O piso só tem a tag e o filamento da peça. Ficam de fora a argola, o cartão e o saquinho, a purga,
a peça perdida, a energia, a mão de obra, o imposto, o frete e a comissão, que dependem dos números
do Ricardo e do Matheus. Por isso a "sobra" desta conta ainda tem que pagar tudo isso.

Rodar: python3 analise/piso_custo.py  ->  analise/piso_custo.md
"""
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

TAG = 239.90 / 100            # R$ por tag: NTAG213 de 25 mm, pacote de 100 na Kabum (consulta de 09/12/2026)
GRAMAS = (5.2, 5.5)           # g por peça, PrusaSlicer, sem purga (analise/fatiamento.md)
KG = (100.0, 150.0)           # R$ por kg de PLA: premissa, até o Ricardo passar o preço do rolo

# faixas de preço por unidade que cada pessoa simulada deu (validacao/painel_clientes/respostas/)
FAIXAS = [
    ("Seu Raimundo, loja em Canindé (caixa de 100)", (2.50, 4.00), (5.00, 6.00)),
    ("Dona Socorro, batizado (50)", (4.00, 5.00), (7.00, 8.00)),
    ("Kelly, célula (12)", (7.00, 9.00), (12.00, 15.00)),
    ("Pastor Daniel, igreja (250, com logo)", (6.00, 10.00), (11.00, 15.00)),
    ("Luana, presente embalado (1 a 3)", (18.00, 25.00), (30.00, 40.00)),
]


def real(v):
    return f"R$ {v:.2f}".replace(".", ",")


def main():
    fil = (GRAMAS[0] * KG[0] / 1000, GRAMAS[1] * KG[1] / 1000)
    piso = (TAG + fil[0], TAG + fil[1])
    gramas = f"{GRAMAS[0]:.1f} a {GRAMAS[1]:.1f}".replace(".", ",")
    linhas = ["# Piso de custo e o que sobra em cada faixa de preço", "",
              "Gerado por `analise/piso_custo.py`.", "",
              "| Item | Valor por peça | De onde vem |",
              "|---|---|---|",
              f"| Tag NFC | {real(TAG)} | NTAG213 de 25 mm, 100 por R$ 239,90 na Kabum (consulta de 09/12/2026) |",
              f"| Filamento | {real(fil[0])} a {real(fil[1])} | {gramas} g (PrusaSlicer, sem purga) "
              f"a R$ {KG[0]:.0f} a R$ {KG[1]:.0f} o kg (premissa) |",
              f"| **Piso** | **{real(piso[0])} a {real(piso[1])}** | tag + filamento |", "",
              "Fora do piso: argola, cartão, saquinho, purga, peça perdida, energia, mão de obra, imposto, frete e "
              "comissão. A coluna \"sobra\" tem que pagar tudo isso e ainda deixar lucro.", "",
              "| Quem | \"Bom negócio\" | Sobra | \"Caro, mas compra\" | Sobra |",
              "|---|---|---|---|---|"]
    for nome, bom, caro in FAIXAS:
        s_bom = (bom[0] - piso[1], bom[1] - piso[0])
        s_caro = (caro[0] - piso[1], caro[1] - piso[0])
        linhas.append(f"| {nome} | {real(bom[0])} a {real(bom[1])} | {real(s_bom[0])} a {real(s_bom[1])} | "
                      f"{real(caro[0])} a {real(caro[1])} | {real(s_caro[0])} a {real(s_caro[1])} |")
    linhas += ["", "A sobra vai do pior caso (preço mais baixo da faixa com o piso mais alto) ao melhor "
               "(preço mais alto com o piso mais baixo).", ""]
    with open(os.path.join(AQUI, "piso_custo.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(linhas))
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
