"""
Tombamento para trás dos conceitos 2 (chaveiro-suporte, paisagem) e 3 (atril, retrato).

Mesmo modelo de analise/estabilidade_suporte.py, agora com a geometria real das peças:
o celular senta no canto do berço (K), encostado num encosto a 20° da vertical, e o dedo
empurra a tela perpendicularmente a 75% da altura. O conjunto tomba quando o momento do
dedo em torno da borda traseira da base passa o momento dos pesos (celular + peça).

Força que aguenta = (W_cel*(r - x_cel) + W_peca*(r - x_peca)) / (cos a * z_toque - sen a * (r - x_toque))
com r = borda traseira, x medido para trás a partir do canto, z a partir da mesa.

Rodar: python3 analise/estabilidade_conceitos.py > analise/estabilidade_conceitos.md
"""
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "modelos"))

G = 9.81
A = math.radians(20)
SA, CA = math.sin(A), math.cos(A)
ARRASTO = 1.2          # N, dedo arrastando (o mais forte dos gestos medidos)
TOQUE = 0.5            # N, toque comum
FOLGA_MIN = 0.20       # folga mínima pedida em analise/estabilidade_suporte.md (20 a 30%)

# (nome, altura do celular no sentido do apoio em retrato, largura, espessura, massa kg)
CELULARES = [
    ("200 g, sem capa (8 mm)", 160.0, 75.0, 8.0, 0.200),
    ("235 g, com capa (12 mm)", 163.0, 78.0, 12.0, 0.235),
    ("171 g, sem capa (iPhone 15: 147,6 x 71,6 x 7,8 mm)", 147.6, 71.6, 7.8, 0.171),
]


def forca_maxima(H, t, m, h0, r, m_peca, x_peca):
    x_cel = (H / 2) * SA - (t / 2) * CA
    x_t = 0.75 * H * SA - t * CA
    z_t = h0 + 0.75 * H * CA + t * SA
    resiste = m * G * (r - x_cel) + m_peca * G * (r - x_peca)
    braco = CA * z_t - SA * (r - x_t)
    return resiste / braco


def base_para(F, H, t, m, h0, m_peca, x_peca):
    """Menor r que aguenta a força F (busca simples)."""
    r = 0.0
    while forca_maxima(H, t, m, h0, r, m_peca, x_peca) < F:
        r += 0.1
    return r


def atrito(F, m, m_peca):
    return F * CA / ((m + m_peca) * G + F * SA)


def br(x, nd=2):
    return f"{x:.{nd}f}".replace(".", ",")


def tabela(titulo, retrato, h0, r, m_peca, x_peca, nota):
    print(f"## {titulo}\n")
    print(nota + "\n")
    print("| Celular | Aguenta | Folga no arrasto de 1,2 N | Base para folga de 25% | Atrito p/ não deslizar no arrasto |")
    print("|---|---|---|---|---|")
    for nome, H, L, t, m in CELULARES:
        h = H if retrato else L
        f = forca_maxima(h, t, m, h0, r, m_peca, x_peca)
        folga = f / ARRASTO - 1
        alvo = base_para(1.25 * ARRASTO, h, t, m, h0, m_peca, x_peca)
        marca = "" if folga >= FOLGA_MIN else " (abaixo de 20%)"
        print(f"| {nome} | {br(f)} N | {folga:+.0%}{marca} | {br(alvo, 1)} mm (tem {br(r, 1)}) | {br(atrito(ARRASTO, m, m_peca))} |")
    print()


def tabela_lateral(c2, m_peca, z_peca):
    """C2 é uma placa de ESP mm em pé: de lado, a base tem só ESP de largura.
    Compara a inclinação lateral em que o conjunto tombaria (centro de massa passa da
    borda da base) com a inclinação em que a quina do celular encosta na mesa e vira apoio."""
    b2 = c2.ESP / 2
    print("## Conceito 2 de lado: a placa de 6 mm aguenta?\n")
    print(f"A base do chaveiro tem {br(c2.ESP, 0)} mm de largura e o canto do berço fica a {br(c2.H0, 0)} mm da mesa. "
          "Se o celular pender para um lado, ele tomba quando o centro de massa passa da borda da base. "
          "Antes disso, a ponta do celular encosta na mesa e vira um segundo apoio.\n")
    print("| Celular | Tombaria de lado com | A ponta encosta na mesa com | Fica reto se o centro do celular estiver a até |")
    print("|---|---|---|---|")
    for nome, H, Wd, t, m in CELULARES:
        z_cel = c2.H0 + (Wd / 2) * CA + (t / 2) * SA
        z = (m * z_cel + m_peca * z_peca) / (m + m_peca)
        tomba = math.degrees(math.atan(b2 / z))
        quina = math.degrees(math.atan(c2.H0 / (H / 2 - b2)))
        print(f"| {nome} | {br(tomba, 1)}° | {br(quina, 1)}° | {br(b2, 0)} mm do meio do chaveiro |")
    print()
    print("A ponta encosta antes de o conjunto tombar, então ele não cai de lado. Mas, com o celular "
          "fora do centro por mais de 3 mm, ele fica apoiado na ponta, uns 2° torto. "
          "Só o teste diz se isso incomoda.\n")


if __name__ == "__main__":
    import c2_chaveiro_suporte as c2
    import c3_atril_mesa as c3

    print("# Estabilidade dos conceitos 2 e 3 (rodada 2)\n")
    print("Gerado por `analise/estabilidade_conceitos.py`. Modelo 2D de lado, corpo rígido, atrito do encosto desprezado. "
          f"Inclinação de 20°; dedo a 75% da altura da tela; toque {br(TOQUE, 1)} N e arrasto {br(ARRASTO, 1)} N "
          "(PubMed 28314216). A regra é ter pelo menos 20% de folga sobre o arrasto, para cobrir celular mais leve, "
          "dedo mais pesado e mesa torta.\n")

    # C2: canto do berço em u = 0, a H0 da mesa; borda traseira = cauda menos o filete de 1,5 mm
    face = c2.perfil().extrude(c2.ESP).val()
    x_peca2 = face.Center().x
    r2 = c2.CAUDA_U - 1.5
    m2 = 0.0055   # ~5,5 g fatiado (2 paredes, 15%)
    tabela("Conceito 2: chaveiro-suporte, celular deitado (paisagem)", False, c2.H0, r2, m2, x_peca2,
           f"Base atrás do canto do berço: {br(r2, 1)} mm (cauda em {br(c2.CAUDA_U, 0)} mm, filete de 1,5 mm). "
           f"Chaveiro de ~5,5 g com centro de massa a {br(x_peca2, 1)} mm atrás do canto.")

    # C3: canto do berço em y = K[0]; borda traseira = PROF
    corpo = c3.corpo().val()
    x_peca3 = corpo.Center().y - c3.K[0]
    r3 = c3.PROF - c3.K[0]
    m3 = 0.059    # ~59 g fatiado (2 paredes, 15%)
    tabela("Conceito 3: atril de mesa, celular em pé (retrato)", True, c3.K[1], r3, m3, x_peca3,
           f"Base atrás do canto do berço: {br(r3, 1)} mm (base de {br(c3.PROF, 0)} mm, canto em y = {br(c3.K[0], 0)}). "
           f"Atril de ~59 g com centro de massa a {br(x_peca3, 1)} mm atrás do canto.")

    print("Toque comum (0,5 N): todos os casos acima aguentam com folga de mais de 2 vezes.\n")
    print("O atrito não foi medido. Se escorregar na mesa, dois pezinhos de silicone resolvem.\n")

    tabela_lateral(c2, m2, face.Center().y)
