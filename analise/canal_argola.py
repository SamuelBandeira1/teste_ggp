"""
Conta do canal da argola da Bíblia final.

O canal fica no canto de cima, do lado da lombada, como na peça azul do Samuel: entra por uma boca
na lombada, faz um arco curto com o raio da argola e sai por uma boca na cabeça do livro. A argola
abraça o canto. A seção é uma gota com a ponta para cima (na impressão), para o teto subir em 45° e
imprimir sem suporte.

Perguntas que a conta responde:
1. Quais argolas cabem (diâmetro e fio), sabendo que a argola tem duas voltas empilhadas.
2. Quanto as voltas precisam abrir para passar a argola (igual a colocar uma chave grossa).
3. Quanto material sobra no canto que a argola abraça, e a ordem de grandeza da força para arrancar.

Rodar: python3 analise/canal_argola.py  ->  analise/canal_argola.md
"""
import math
import os
import sys

from shapely.geometry import Point, Polygon, box

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "modelos"))
import biblia_final as bf  # noqa: E402

R = bf.R_ARG                 # raio do arco do canal (linha de centro)
r = bf.CANAL_R               # raio da parte redonda da gota
PONTA = bf.CANAL_PONTA       # altura do teto acima do centro
ZC = bf.T / 2                # altura do centro do canal (impressão)
GEO = bf.geometria_canal()   # bocas, centro da argola (fora do canto) e arco
ALFA = GEO["meio_angulo"]    # meio ângulo do arco dentro do livro


def secao_canal():
    """Gota em coordenadas (u, z): u = desvio radial a partir do raio R; z = altura a partir do centro.
    Ponta para cima (+z), como sai na impressão."""
    a = math.radians(45)
    circ = Point(0, 0).buffer(r, quad_segs=64)
    d = PONTA - r * math.sin(a)
    topo = Polygon([(r * math.cos(a), r * math.sin(a)), (-r * math.cos(a), r * math.sin(a)),
                    (-(r * math.cos(a) - d), PONTA), (r * math.cos(a) - d, PONTA)])
    return circ.union(topo)


def faixa_livre(secao, u0, u1):
    """Altura livre (z de baixo, z de cima) para uma faixa radial [u0, u1] dentro da gota."""
    fatia = secao.intersection(box(u0, -10, u1, 10))
    if fatia.is_empty or abs(fatia.bounds[0] - u0) > 1e-6 or abs(fatia.bounds[2] - u1) > 1e-6:
        return None
    # pior caso ao longo da faixa: o fundo mais alto e o teto mais baixo
    baixo, cima = -10.0, 10.0
    for k in range(41):
        u = u0 + (u1 - u0) * k / 40
        col = secao.intersection(box(u - 1e-4, -10, u + 1e-4, 10))
        if col.is_empty:
            return None
        baixo = max(baixo, col.bounds[1])
        cima = min(cima, col.bounds[3])
    return baixo, cima


def desvio_radial(r_argola):
    """Maior desvio entre a argola e o arco do canal, com o centro da argola no melhor lugar."""
    melhor = None
    for i in range(-400, 401):
        e = i * 0.005                       # deslocamento do centro da argola ao longo do eixo de simetria
        desvios = []
        for k in range(61):
            t = -ALFA + 2 * ALFA * k / 60
            dist = math.sqrt(R ** 2 + 2 * R * e * math.cos(t) + e ** 2)
            desvios.append(r_argola - dist)
        pior = max(abs(min(desvios)), abs(max(desvios)))
        if melhor is None or pior < melhor[0]:
            melhor = (pior, e)
    return melhor


def main():
    sec = secao_canal()
    linhas = ["# Canal da argola: conta de encaixe", "",
              "Gerado por `analise/canal_argola.py` a partir das medidas de `modelos/biblia_final.py`.", "",
              f"- Arco do canal: raio {R:.1f} mm na linha de centro. Boca da lombada a {bf.H - GEO['boca_lombada'][1]:.1f} mm "
              f"do topo do livro; boca da cabeça a {GEO['boca_cabeca'][0] - GEO['boca_lombada'][0]:.1f} mm da lombada. "
              f"Corda de {GEO['corda']:.1f} mm e arco de {2 * math.degrees(ALFA):.0f}° ({2 * ALFA * R:.1f} mm) dentro da peça.",
              f"- Seção: gota de {2 * r:.1f} mm de largura e {r + PONTA:.1f} mm de altura (ponta para cima na impressão), "
              f"centro a {ZC:.1f} mm da mesa.", ""]

    # 1. tabela de argolas: diâmetro externo D, largura do fio w (radial), espessura de cada volta t
    linhas += ["## Que argola cabe", "",
               "A argola de chaveiro (argola partida) tem duas voltas empilhadas, e as duas passam pelo canal. "
               "A conta põe o centro da argola no melhor lugar e mede o pior ponto do arco. Como o arco no canto é "
               "curto, argola de outro diâmetro desvia pouco dele.", "",
               "| Argola (diâmetro externo x fio) | Desvio do arco | Altura livre no canal | Duas voltas precisam de | Cabe? |",
               "|---|---|---|---|---|"]
    casos = [(20, 1.6, 0.8), (20, 2.0, 1.0), (22, 1.6, 0.9), (22, 2.0, 1.0), (25, 2.0, 1.0), (25, 2.0, 1.2), (25, 2.5, 1.2),
             (28, 1.6, 0.9), (28, 2.0, 1.1), (28, 2.5, 1.3), (30, 2.0, 1.1), (30, 2.5, 1.3), (32, 2.2, 1.2), (35, 2.5, 1.3),
             (25, 1.6, 1.6)]
    for D, w, t in casos:
        r_arg = (D - w) / 2
        dev, _ = desvio_radial(r_arg)
        # a faixa da argola fica entre dev - w/2 e dev + w/2 (pior lado)
        livre = None
        for sinal in (1, -1):
            f = faixa_livre(sec, sinal * dev - w / 2, sinal * dev + w / 2)
            livre = f if livre is None or f is None else (max(livre[0], f[0]), min(livre[1], f[1]))
            if f is None:
                livre = None
                break
        alt = (livre[1] - livre[0]) if livre else 0.0
        precisa = 2 * t + 0.2                # duas voltas + 0,2 mm de folga
        cabe = "sim" if livre and alt >= precisa else ("apertado" if livre and alt >= 2 * t else "não")
        nome = f"{D} mm x fio {w:.1f} mm, volta de {t:.1f} mm"
        linhas.append(f"| {nome} | {dev:.2f} mm | {alt:.2f} mm | {2 * t:.1f} mm (+0,2 de folga) | {cabe} |")

    # 2. abertura das voltas para passar a argola
    w_ref = 2.0
    f = faixa_livre(sec, -w_ref / 2, w_ref / 2)
    fundo_abs = ZC + f[0]
    teto_abs = ZC + f[1]
    linhas += ["", "## Quanto a argola precisa abrir para entrar", "",
               "Ao girar a argola para dentro do canal, a volta que ainda não entrou fica por fora da capa. "
               "As voltas se afastam a espessura de capa entre o canal e a face, como quem coloca uma chave grossa.", "",
               f"- Passando pela frente: {fundo_abs:.1f} mm (do fundo do canal até a face da frente).",
               f"- Passando pelo verso: {bf.T - teto_abs:.1f} mm até a face do verso, mais {bf.RELEVO:.1f} mm onde "
               "a volta cruza a moldura em relevo.",
               "- Recomendação: passar pelo verso, onde um risco fica no preto e não no dourado da frente. "
               "Com abridor de argola (ou unha/moeda), como uma chave de 2,5 mm de espessura.", ""]

    # 3. canto que a argola abraça e força (ordem de grandeza)
    ponte = GEO["ponte_no_canto"]
    comp_arco = 2 * ALFA * R
    chapa_baixo = ZC - r                    # capa por baixo do canal
    chapa_cima = bf.T - (ZC + PONTA)        # capa por cima do canal
    area_cis = comp_arco * (chapa_baixo + chapa_cima)
    tau = 15.0                              # MPa, cisalhamento no plano da camada, PLA impresso (conservador)
    linhas += ["## Parede e força", "",
               f"- Canto que a argola abraça: {ponte:.1f} mm de material entre o canal e a quina (lombada com cabeça), "
               "afinando até as bocas.",
               f"- Esse canto é preso às capas por cima ({chapa_cima:.1f} mm) e por baixo ({chapa_baixo:.1f} mm) ao longo de "
               f"{comp_arco:.0f} mm de arco: {area_cis:.0f} mm² trabalhando no plano das camadas.",
               f"- Ordem de grandeza da força para arrancar: {area_cis:.0f} mm² x {tau:.0f} MPa = {area_cis * tau:.0f} N "
               f"(~{area_cis * tau / 9.81:.0f} kgf). Conta grosseira, só para saber que o canto não é o elo fraco: "
               "a argola de aço abre antes. Puxão de bolso fica na casa de dezenas de newtons.",
               "- A força puxa no plano das camadas (a argola fica deitada como a capa), que é a direção forte da peça "
               "impressa. Furo de cima para baixo puxaria pela emenda entre camadas.", ""]
    with open(os.path.join(AQUI, "canal_argola.md"), "w") as fh:
        fh.write("\n".join(linhas) + "\n")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
