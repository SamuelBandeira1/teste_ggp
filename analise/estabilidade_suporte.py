"""
Estabilidade de suporte de celular em formato de chaveiro.

Modelo 2D de vista lateral. Eixo x positivo = para trás (longe de quem usa),
eixo z = para cima. Unidades: mm, kg, N, graus.

Quatro perguntas:
  1. Celular com a borda de baixo NA MESA, encostado num encosto baixo:
     que atrito a mesa precisa ter para o celular não escorregar? ("problema da escada")
  2. Fenda reta (paredes verticais): que inclinação o celular assume conforme a espessura?
  3. Celular preso no suporte (aba + piso + encosto inclinado): quanto de base
     atrás do encosto é preciso para não tombar, parado e com toque na tela?
  4. Estabilidade lateral com base estreita.

Rodar: python3 analise/estabilidade_suporte.py > analise/estabilidade_suporte.md
"""
import math

G = 9.81

# ----------------------------------------------------------------------------
# Premissas (todas ajustáveis)
# ----------------------------------------------------------------------------
CELULAR = {
    # nome: (altura no sentido do apoio H, espessura t, massa kg)
    "retrato sem capa": (160.0, 8.0, 0.200),
    "retrato com capa": (163.0, 12.0, 0.235),
    "paisagem sem capa": (75.0, 8.0, 0.200),
    "paisagem com capa": (78.0, 12.0, 0.235),
}
H0 = 2.0             # altura do piso do suporte em relação à mesa (mm)
M_SUPORTE = 0.010    # massa do chaveiro (kg)
FRAC_TOQUE = 0.75    # toque a 3/4 da altura da tela
CARGAS = {           # força do dedo perpendicular à tela (N)
    "parado (vídeo)": 0.0,
    "toque 0,5 N": 0.5,
    "arrasto 1,2 N": 1.2,
}
ANGULOS = [15, 20, 25]


def rad(g):
    return math.radians(g)


def br(x, nd=0):
    """Número no formato brasileiro (vírgula decimal)."""
    return f"{x:.{nd}f}".replace(".", ",")


def cg_celular(H, t, a, h0=H0):
    """Centro de massa com a quina traseira-inferior na origem (0, h0).
    Direção ao longo do celular: (sin a, cos a). Normal para a frente: (-cos a, sin a)."""
    x = (H / 2) * math.sin(a) - (t / 2) * math.cos(a)
    z = h0 + (H / 2) * math.cos(a) + (t / 2) * math.sin(a)
    return x, z


def ponto_toque(H, t, a, frac=FRAC_TOQUE, h0=H0):
    s = frac * H
    x = s * math.sin(a) - t * math.cos(a)
    z = h0 + s * math.cos(a) + t * math.sin(a)
    return x, z


# ----------------------------------------------------------------------------
# 1. Problema da escada: celular apoiado na mesa e encostado num encosto baixo
# ----------------------------------------------------------------------------
def atrito_necessario_escada(H, t, m, a, h_contato):
    """Celular com a quina de trás-de-baixo na mesa, encostado (sem atrito) num
    encosto à altura h_contato. Retorna o coeficiente de atrito que a mesa precisa
    oferecer no pé do celular para ele não escorregar para a frente."""
    W = m * G
    x_cg, _ = cg_celular(H, t, a, h0=0.0)
    s_c = h_contato / math.cos(a)          # distância ao longo do celular até o contato
    N = W * x_cg / s_c                     # momento em torno do pé
    horizontal = N * math.cos(a)           # empurra o pé para a frente
    vertical = W - N * math.sin(a)         # o que sobra apoiado na mesa
    if vertical <= 0:
        return float("inf"), N
    return horizontal / vertical, N


# ----------------------------------------------------------------------------
# 2. Fenda reta
# ----------------------------------------------------------------------------
def angulo_fenda_reta(w, t, hb):
    """Fenda de largura w com parede traseira vertical de altura hb.
    Quina traseira-inferior no piso, quina dianteira-inferior na parede da frente,
    costas do celular apoiadas na aresta de cima da parede de trás:
        w = t*cos(a) + hb*tan(a)
    Retorna o ângulo (graus) a partir da vertical, ou None se não entra."""
    if t > w:
        return None
    f = lambda a: t * math.cos(a) + hb * math.tan(a) - w
    lo, hi = 0.0, rad(89)
    if f(lo) >= 0:
        return 0.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            hi = mid
        else:
            lo = mid
    return math.degrees((lo + hi) / 2)


# ----------------------------------------------------------------------------
# 3. Base necessária atrás do encosto (celular preso no suporte)
# ----------------------------------------------------------------------------
def base_traseira_necessaria(H, t, m, a, F):
    """Menor distância d entre o pé do encosto e a borda traseira da base para o
    conjunto não tombar para trás. Momento em torno da borda traseira (d, 0):
      W(x_cg - d) - Ws*d/2 + F sin(a)(x_toque - d) + F cos(a) z_toque < 0
    (massa do chaveiro aproximada no meio da base)."""
    W = m * G
    Ws = M_SUPORTE * G
    x_cg, _ = cg_celular(H, t, a)
    xt, zt = ponto_toque(H, t, a)
    num = W * x_cg + F * math.sin(a) * xt + F * math.cos(a) * zt
    den = W + Ws / 2 + F * math.sin(a)
    return num / den


# ----------------------------------------------------------------------------
# 4. Lateral
# ----------------------------------------------------------------------------
def tolerancia_lateral(b, z_cg):
    return math.degrees(math.atan((b / 2) / z_cg))


def main():
    print("# Estabilidade do suporte de celular em formato de chaveiro\n")
    print("Gerado por `analise/estabilidade_suporte.py`. Modelo 2D de vista lateral, "
          "corpo rígido, atrito do encosto desprezado. Serve para dimensionar e comparar, "
          "não substitui o teste impresso com o celular real.\n")
    print("Premissas: celular de 200 g sem capa (8 mm) e 235 g com capa (12 mm); "
          f"piso do suporte a {H0:.0f} mm da mesa; chaveiro de {M_SUPORTE*1000:.0f} g; "
          f"toque a {FRAC_TOQUE*100:.0f}% da altura da tela, perpendicular a ela.\n")

    # 1
    print("## 1. Celular com o pé na mesa, encostado no chaveiro\n")
    print("Atrito mínimo que a mesa precisa ter no pé do celular para ele não escorregar "
          "para a frente. Inclinação de 20°.\n")
    print("| Posição | Encosto a 10 mm | 15 mm | 20 mm | 30 mm |")
    print("|---|---|---|---|---|")
    for nome in ["retrato sem capa", "paisagem sem capa"]:
        H, t, m = CELULAR[nome]
        cel = []
        for hc in [10, 15, 20, 30]:
            mu, _ = atrito_necessario_escada(H, t, m, rad(20), hc)
            cel.append("não para" if math.isinf(mu) else br(mu, 2))
        print(f"| {nome} | " + " | ".join(cel) + " |")
    print()

    # 2
    print("## 2. Fenda reta: inclinação que o celular assume\n")
    print("Fenda de 13 mm (para caber capa de 12 mm) com parede traseira vertical. "
          "A coluna 'quina sobe' é a altura da quina dianteira do celular: "
          "se a aba da frente for mais baixa que isso, o celular escapa por cima.\n")
    print("| Espessura do celular | Parede traseira 8 mm: ângulo | quina sobe | "
          "Parede traseira 12 mm: ângulo | quina sobe |")
    print("|---|---|---|---|---|")
    for t in [7.5, 8.5, 10.0, 12.0]:
        linha = [f"{br(t, 1)} mm"]
        for hb in [8.0, 12.0]:
            ang = angulo_fenda_reta(13.0, t, hb)
            if ang is None:
                linha += ["não entra", "-"]
            else:
                linha += [f"{ang:.0f}°", f"{br(t*math.sin(rad(ang)), 1)} mm"]
        print("| " + " | ".join(linha) + " |")
    print()
    print("Consequência em base traseira (parado, sem toque) para os ângulos acima, "
          "parede de 8 mm:\n")
    print("| Espessura | Ângulo | Base traseira mínima, retrato | paisagem |")
    print("|---|---|---|---|")
    for t in [7.5, 8.5, 10.0, 12.0]:
        ang = angulo_fenda_reta(13.0, t, 8.0)
        d_r = base_traseira_necessaria(160.0, t, 0.200, rad(ang), 0.0)
        d_p = base_traseira_necessaria(75.0, t, 0.200, rad(ang), 0.0)
        fmt = lambda d: f"{d:.0f} mm" if d > 0 else "0 (peso à frente do encosto)"
        print(f"| {br(t, 1)} mm | {ang:.0f}° | {fmt(d_r)} | {fmt(d_p)} |")
    print()

    # 3
    print("## 3. Encosto inclinado com aba: base mínima atrás do encosto\n")
    print("Distância mínima entre o pé do encosto e a borda traseira do chaveiro "
          "para não tombar para trás. Sem margem de segurança: somar 20 a 30%.\n")
    cab = "| Posição | Ângulo | " + " | ".join(CARGAS.keys()) + " |"
    print(cab)
    print("|---" * (2 + len(CARGAS)) + "|")
    for nome, (H, t, m) in CELULAR.items():
        for ang in ANGULOS:
            vals = [f"{base_traseira_necessaria(H, t, m, rad(ang), F):.0f} mm"
                    for F in CARGAS.values()]
            print(f"| {nome} | {ang}° | " + " | ".join(vals) + " |")
    print()

    # 4
    print("## 4. Estabilidade lateral\n")
    print("Inclinação lateral que o conjunto aguenta antes de tombar de lado, só com a "
          "largura do chaveiro como base (celular sem tocar a mesa), a 20°.\n")
    print("| Largura da base | Retrato | Paisagem |")
    print("|---|---|---|")
    _, z_r = cg_celular(160.0, 8.0, rad(20))
    _, z_p = cg_celular(75.0, 8.0, rad(20))
    for b in [6, 10, 25, 35]:
        print(f"| {b} mm | {tolerancia_lateral(b, z_r):.0f}° | {tolerancia_lateral(b, z_p):.0f}° |")
    print()
    canto_r = math.degrees(math.atan(H0 / (75.0 / 2)))
    canto_p = math.degrees(math.atan(H0 / (160.0 / 2)))
    print(f"Com o piso a {H0:.0f} mm da mesa, a quina do próprio celular encosta na mesa "
          f"depois de {br(canto_r, 1)}° (retrato) ou {br(canto_p, 1)}° (paisagem) de inclinação "
          "lateral e passa a servir de apoio. Por isso o piso tem que ser baixo.\n")


if __name__ == "__main__":
    main()
