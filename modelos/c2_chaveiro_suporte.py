"""
Conceito 2: chaveiro que vira suporte de celular (paisagem), sem peça móvel.

Placa de 6 mm impressa deitada. De lado, o perfil é um berço em "L" inclinado 20°:
o piso é perpendicular ao encosto, então o celular senta no canto e o ângulo
não muda com a espessura do celular nem depende de atrito. O piso fica a 3 mm
da mesa: se o celular inclinar de lado, a quina dele encosta na mesa e vira apoio.
A tag NFC entra numa pausa, no meio do corpo traseiro, embaixo do símbolo.
O furo da argola fica no alto. Pendurada, a peça gira uns 9° porque a cauda é
longa (46,5 mm, para não tombar com o arrasto do dedo); o símbolo já sai girado
esses 9° no modelo para ficar de pé no chaveiro.

Gera um STL por cor e um STEP. Rodar: python3 modelos/c2_chaveiro_suporte.py
"""
import math
import os
import cadquery as cq
from stl_limpo import exportar_stl

AQUI = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# Medidas (mm). u = para trás (longe de quem usa), v = para cima. Mesa em v = 0.
# ---------------------------------------------------------------------------
ESP = 6.0                 # espessura da placa (30 camadas de 0,2)
ANG = 20.0                # encosto: graus a partir da vertical
H0 = 3.0                  # altura do canto do berço em relação à mesa
PISO = 14.0               # comprimento do piso (cabe capa de até ~13 mm)
ABA_H, ABA_E = 3.0, 2.4   # aba da frente: altura (perpendicular ao piso) e espessura
NARIZ_U = -17.5           # ponta da frente, na mesa
CAUDA_U = 46.5            # ponta de trás, na mesa: folga de 25% no arrasto até com celular de 171 g (rodada 2)
FURO = (16.2, 34.2)       # centro do furo da argola
FURO_R = 1.8              # furo de 3,6 mm
TAG_C = (21.0, 14.4)      # centro da tag
TAG_D, TAG_H = 25.0, 0.3
BOLSO_D, BOLSO_H = 25.8, 0.6
Z_BOLSO = 3.8             # bolso de 3,8 a 4,4: pausa antes da camada de 4,6 mm (a primeira que cobre o bolso)
RELEVO = 0.6              # relevo do símbolo (3 camadas)

sa, ca = math.sin(math.radians(ANG)), math.cos(math.radians(ANG))
K = (0.0, H0)                       # canto do berço
W_DIR = (sa, ca)                    # direção do encosto (sobe e vai para trás)
F_DIR = (-ca, sa)                   # direção do piso (vem para a frente e sobe)
N_DIR = (ca, -sa)                   # normal do encosto, para dentro do corpo


def soma(p, d, s):
    return (p[0] + d[0] * s, p[1] + d[1] * s)


def pontos_berco():
    E = soma(K, F_DIR, PISO)
    L1 = soma(E, W_DIR, ABA_H)
    L2 = soma(L1, F_DIR, ABA_E)
    # topo do encosto: ponto de tangência do arco em volta do furo
    rel = (FURO[0] - K[0], FURO[1] - K[1])
    s1 = rel[0] * W_DIR[0] + rel[1] * W_DIR[1]
    r_alca = rel[0] * N_DIR[0] + rel[1] * N_DIR[1]
    T1 = soma(K, W_DIR, s1)
    return E, L1, L2, T1, r_alca


def perfil():
    """Contorno de lado: base reta, cauda, costas em curva até a alça do furo,
    arco por cima do furo, encosto reto, piso, aba e frente."""
    E, L1, L2, T1, r_alca = pontos_berco()
    hc = FURO

    def no_arco(graus):
        a = math.radians(graus)
        return (hc[0] + r_alca * math.cos(a), hc[1] + r_alca * math.sin(a))

    j = no_arco(44.5)                              # junção costas -> alça
    tang_j = (-math.sin(math.radians(44.5)), math.cos(math.radians(44.5)))
    costas = [(43.2, 10.0), (39.9, 20.0), (30.0, 28.6), j]
    return (cq.Workplane("XY")
            .moveTo(NARIZ_U, 0.0)
            .lineTo(CAUDA_U, 0.0)
            .spline(costas, tangents=[(-0.40, 0.917), tang_j], includeCurrent=True)
            .threePointArc(no_arco(100), T1)
            .lineTo(*K)
            .lineTo(*E)
            .lineTo(*L1)
            .lineTo(*L2)
            .close())


def aresta_vertical_perto(solido, x, y):
    melhor = None
    for e in solido.Edges():
        a, b = e.startPoint(), e.endPoint()
        if abs(a.x - b.x) < 1e-6 and abs(a.y - b.y) < 1e-6 and abs(a.z - b.z) > 1.0:
            d = math.hypot(a.x - x, a.y - y)
            if melhor is None or d < melhor[0]:
                melhor = (d, e)
    return melhor[1]


def corpo():
    E, L1, L2, T1, r_alca = pontos_berco()
    s = perfil().extrude(ESP).val()
    # quinas arredondadas; no canto do berço (K) só 1 mm, para aliviar a tensão no pescoço
    # de 3 mm sem tirar o apoio da quina do celular (que tem raio maior que isso)
    for (x, y), r in [((NARIZ_U, 0.0), 1.5), (L2, 1.2), (L1, 0.8), ((CAUDA_U, 0.0), 1.5), (E, 0.4), (K, 1.0)]:
        s = s.fillet(r, [aresta_vertical_perto(s, x, y)])
    placa = cq.Workplane("XY").add(s)
    try:
        placa = placa.faces(">Z").edges().fillet(0.8)
    except Exception as e:  # noqa: BLE001
        print("  aviso: sem filete no topo:", e)
    furo = cq.Workplane("XY").center(*FURO).circle(FURO_R).extrude(ESP)
    bolso = (cq.Workplane("XY").workplane(offset=Z_BOLSO)
             .center(*TAG_C).circle(BOLSO_D / 2).extrude(BOLSO_H))
    return placa.cut(furo).cut(bolso)


def caixa(x0, x1, y0, y1, z0, z1):
    return (cq.Workplane("XY").workplane(offset=z0)
            .center((x0 + x1) / 2, (y0 + y1) / 2)
            .rect(x1 - x0, y1 - y0).extrude(z1 - z0))


def inclinacao_pendurado():
    """Quanto a peça gira quando pendurada pelo furo (graus, positivo = anti-horário visto de cima)."""
    cg = perfil().extrude(ESP).val().Center()
    return math.degrees(math.atan2(cg.x - FURO[0], FURO[1] - cg.y))


def simbolo(variante):
    """Símbolo em relevo, já girado para ficar de pé quando o chaveiro está pendurado."""
    forma = _simbolo(variante)
    return forma.rotate((TAG_C[0], TAG_C[1], 0), (TAG_C[0], TAG_C[1], 1), inclinacao_pendurado())


def _simbolo(variante):
    z0, h = ESP, RELEVO
    cx, cy = TAG_C
    anel = (cq.Workplane("XY").workplane(offset=z0).center(cx, cy).circle(11.6).extrude(h)
            .cut(cq.Workplane("XY").workplane(offset=z0 - 0.1).center(cx, cy).circle(10.6).extrude(h + 0.2)))
    if variante == "fe":
        b = 2.4
        vert = caixa(cx - b / 2, cx + b / 2, cy - 7.2, cy + 7.8, z0, z0 + h)
        horiz = caixa(cx - 5.0, cx + 5.0, cy + 3.0 - b / 2, cy + 3.0 + b / 2, z0, z0 + h)
        return anel.union(vert).union(horiz)
    if variante == "playlist":
        lado = 11.0
        alt = lado * math.sqrt(3) / 2
        x0 = cx - alt / 3          # centro do triângulo no centro do anel
        tri = (cq.Workplane("XY").workplane(offset=z0)
               .polyline([(x0, cy - lado / 2), (x0 + alt, cy), (x0, cy + lado / 2)]).close()
               .extrude(h))
        try:
            tri = tri.edges("|Z").fillet(0.8)
        except Exception:  # noqa: BLE001
            pass
        return anel.union(tri)
    raise ValueError(variante)


def montar(variante="fe"):
    tag = (cq.Workplane("XY").workplane(offset=Z_BOLSO + 0.15)
           .center(*TAG_C).circle(TAG_D / 2).extrude(TAG_H))
    return {"corpo": corpo(), "simbolo": simbolo(variante), "tag": tag}


def checar(partes):
    """Confere folgas que importam e devolve números para o documento."""
    E, L1, L2, T1, r_alca = pontos_berco()
    c = partes["corpo"]
    face = perfil().extrude(ESP).val()
    # 1. tag inteira dentro do perfil com parede de 1,2 mm
    zona = cq.Workplane("XY").center(*TAG_C).circle(BOLSO_D / 2 + 1.2).extrude(ESP).val()
    fora = zona.cut(face).Volume()
    # 2. centro de massa do perfil (para saber como pendura)
    cg = face.Center()
    incl = math.degrees(math.atan2(cg.x - FURO[0], FURO[1] - cg.y))
    # 3. folga entre o furo e a tag
    dist = math.hypot(FURO[0] - TAG_C[0], FURO[1] - TAG_C[1]) - FURO_R - TAG_D / 2
    bb = c.val().BoundingBox()
    vol = c.val().Volume() / 1000
    return {
        "tag_fora_mm3": fora,
        "cg": (cg.x, cg.y),
        "inclinacao_pendurado": incl,
        "furo_ate_tag": dist,
        "parede_furo_encosto": r_alca - FURO_R,
        "altura_encosto": T1[1],
        "comprimento_encosto": math.hypot(T1[0] - K[0], T1[1] - K[1]),
        "bbox": (bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax),
        "vol_cm3": vol,
        "aba_topo": L2,
    }


def exportar(partes, pasta, prefixo):
    os.makedirs(pasta, exist_ok=True)
    cores = {"corpo": (0.08, 0.08, 0.09), "simbolo": (0.83, 0.66, 0.29)}
    asm = cq.Assembly(name=prefixo)
    for nome, corpo_ in partes.items():
        exportar_stl(corpo_, os.path.join(pasta, f"{prefixo}_{nome}.stl"),
                            tolerance=0.01, angularTolerance=0.08)
        if nome in cores:
            asm.add(corpo_, name=nome, color=cq.Color(*cores[nome]))
    asm.save(os.path.join(pasta, f"{prefixo}.step"))


if __name__ == "__main__":
    pasta = os.path.join(AQUI, "c2_chaveiro_suporte")
    for variante in ("fe", "playlist"):
        partes = montar(variante)
        exportar(partes, pasta, f"c2_{variante}")
        print(f"Variante {variante}: ok")
    info = checar(montar("fe"))
    for k, v in info.items():
        print(f"  {k}: {v}")
