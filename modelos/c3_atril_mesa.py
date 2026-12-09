"""
Conceito 3: atril de mesa com NFC (celular em pé, retrato).

Base larga com o círculo da tag na frente e "PALAVRA DE HOJE" em relevo dourado.
Berço em "L" inclinado 20° (piso perpendicular ao encosto, como no conceito 2),
encosto em arco com cruz vazada, duas escoras atrás. Impresso em pé, sem suporte:
o encosto pende 20°, as escoras ~20° e o teto da cruz
vazada 39° (graças ao chanfro na frente).

O usuário encosta o celular no círculo (abre a página do dia) e põe o celular no atril.

Gera um STL por cor e um STEP. Rodar: python3 modelos/c3_atril_mesa.py
"""
import math
import os
import cadquery as cq
from stl_limpo import exportar_stl

AQUI = os.path.dirname(os.path.abspath(__file__))
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# ---------------------------------------------------------------------------
# Medidas (mm). X = largura, Y = profundidade (0 na frente, cresce para trás), Z = altura.
# ---------------------------------------------------------------------------
LARG, PROF, BASE_H, R_CANTO = 94.0, 132.0, 5.0, 10.0   # 132: 25% de folga no arrasto (rodada 2)
ANG = 20.0
K = (50.0, 8.0)                  # canto do berço (y, z)
PISO, ABA_H, ABA_E = 15.0, 4.0, 4.0
LARG_BERCO = 88.0                # cabe celular com capa de até ~85 mm de largura
ENC_L, ENC_E, ENC_LARG = 92.0, 5.0, 64.0   # encosto: comprimento na rampa, espessura, largura
ESCORA_X = (26.0, 32.0)          # escoras: faixa em |x|
TAG_C = (-24.0, 15.5)            # centro da tag na placa da frente (x, y)
TAG_D, TAG_H = 25.0, 0.3
BOLSO_D, BOLSO_H = 25.8, 0.6
Z_BOLSO = 2.4                    # bolso de 2,4 a 3,0: pausa antes da camada de 3,2 mm (a primeira que cobre o bolso)
RELEVO = 0.6

sa, ca = math.sin(math.radians(ANG)), math.cos(math.radians(ANG))
W = (sa, ca)        # sobe pelo encosto (y, z)
F = (-ca, sa)       # piso: vem para a frente e sobe
N = (ca, -sa)       # normal do encosto, para dentro (para trás e para baixo)


def p(base, d, s):
    return (base[0] + d[0] * s, base[1] + d[1] * s)


def pontos_berco():
    E = p(K, F, PISO)
    L1 = p(E, W, ABA_H)
    L2 = p(L1, F, ABA_E)
    return E, L1, L2


def prisma_yz(pts, x0, x1):
    """Polígono no plano YZ extrudado de x0 a x1."""
    pl = cq.Plane(origin=(x0, 0, 0), xDir=(0, 1, 0), normal=(1, 0, 0))
    return cq.Workplane(pl).polyline(pts).close().extrude(x1 - x0)


def base():
    b = (cq.Workplane("XY").center(0, PROF / 2).rect(LARG, PROF).extrude(BASE_H)
         .edges("|Z").fillet(R_CANTO))
    return b.faces(">Z").edges().fillet(1.6)


def berco():
    E, L1, L2 = pontos_berco()
    Kt = p(K, N, ENC_E)
    pts = [(L2[0] - 1.6, BASE_H - 0.5), L2, L1, E, K, Kt, (Kt[0] + 2.0, BASE_H - 0.5)]
    return prisma_yz(pts, -LARG_BERCO / 2, LARG_BERCO / 2)


def plano_encosto(s=0.0, frente=0.0):
    """Plano na face da frente do encosto: x local = X global, y local = subida na rampa."""
    o = p(K, W, s)
    o = p(o, N, -frente)
    return cq.Plane(origin=(0, o[0], o[1]), xDir=(1, 0, 0), normal=(0, -ca, sa))


def encosto():
    meia = ENC_LARG / 2
    reta = ENC_L - meia
    # começa 3 mm abaixo do canto, enterrado no berço: o filete de baixo fica escondido
    painel = (cq.Workplane(plano_encosto())
              .moveTo(-meia, -3.0).lineTo(meia, -3.0).lineTo(meia, reta)
              .threePointArc((0, ENC_L), (-meia, reta)).close()
              .extrude(-ENC_E))
    try:
        painel = painel.edges().fillet(1.2)
    except Exception as e:  # noqa: BLE001
        print("  aviso: encosto sem filete:", e)
    # cruz vazada com chanfro na frente: o teto de cada braço sobe 3 mm da face de trás
    # para a da frente. Sem isso o teto fica a 20° da horizontal (balanço de 70°) e cede;
    # com o chanfro fica a ~51° e imprime sem suporte.
    return painel.cut(cruz_vazada())


def contorno_cruz(folga):
    b, meio = 9.0 / 2 + folga, 34.0 / 2 + folga
    v0, v1 = 49.0 - 24.0 - folga, 49.0 + 24.0 + folga       # barra vertical (s)
    h0, h1 = 59.0 - 4.5 - folga, 59.0 + 4.5 + folga         # braço (s)
    return [(-b, v0), (b, v0), (b, h0), (meio, h0), (meio, h1), (b, h1), (b, v1),
            (-b, v1), (-b, h1), (-meio, h1), (-meio, h0), (-b, h0)]


def cruz_vazada(chanfro=3.0):
    atras = cq.Workplane(plano_encosto(frente=-(ENC_E + 0.5))).polyline(contorno_cruz(-0.5 * chanfro / ENC_E)).close()
    frente = contorno_cruz(chanfro * (ENC_E + 1.5) / ENC_E - 0.5 * chanfro / ENC_E)
    return atras.workplane(offset=ENC_E + 1.5).polyline(frente).close().loft(ruled=True)


def escoras():
    a1 = p(p(K, W, 62.0), N, ENC_E - 0.3)
    a2 = p(p(K, W, 74.0), N, ENC_E - 0.3)
    c1, c2 = (98.0, BASE_H - 0.5), (110.0, BASE_H - 0.5)
    pts = [a1, a2, c2, c1]
    e1 = prisma_yz(pts, ESCORA_X[0], ESCORA_X[1])
    e2 = prisma_yz(pts, -ESCORA_X[1], -ESCORA_X[0])
    try:
        e1, e2 = e1.edges().fillet(1.5), e2.edges().fillet(1.5)
    except Exception as e:  # noqa: BLE001
        print("  aviso: escoras sem filete:", e)
    return e1.union(e2)


def corpo():
    c = base().union(berco()).union(encosto()).union(escoras())
    bolso = (cq.Workplane("XY").workplane(offset=Z_BOLSO)
             .center(*TAG_C).circle(BOLSO_D / 2).extrude(BOLSO_H))
    return c.cut(bolso)


def caixa(x0, x1, y0, y1, z0, z1):
    return (cq.Workplane("XY").workplane(offset=z0)
            .center((x0 + x1) / 2, (y0 + y1) / 2).rect(x1 - x0, y1 - y0).extrude(z1 - z0))


def texto(txt, cap, cx, cy, z0, h):
    t = cq.Workplane("XY").workplane(offset=z0).text(txt, cap / 0.73, h, fontPath=FONTE,
                                                      halign="center", valign="center")
    bb = t.val().BoundingBox()
    return t.translate((cx - (bb.xmin + bb.xmax) / 2, cy - (bb.ymin + bb.ymax) / 2, 0))


def relevo():
    z0, h = BASE_H, RELEVO
    cx, cy = TAG_C
    anel = (cq.Workplane("XY").workplane(offset=z0).center(cx, cy).circle(11.6).extrude(h)
            .cut(cq.Workplane("XY").workplane(offset=z0 - 0.1).center(cx, cy).circle(10.6).extrude(h + 0.2)))
    bb = 2.4
    cruz = (caixa(cx - bb / 2, cx + bb / 2, cy - 7.2, cy + 7.8, z0, z0 + h)
            .union(caixa(cx - 5.0, cx + 5.0, cy + 3.0 - bb / 2, cy + 3.0 + bb / 2, z0, z0 + h)))
    t1 = texto("PALAVRA", 5.0, 14.0, 20.0, z0, h)
    t2 = texto("DE HOJE", 5.0, 14.0, 11.0, z0, h)
    return anel.union(cruz).union(t1).union(t2)


def cupom_berco():
    """Fatia de 12 mm do berço e do pé do encosto: imprime em ~20 min e testa o encaixe
    do celular com capa antes de gastar ~60 g no atril inteiro."""
    faixa = caixa(-6.0, 6.0, 22.0, 66.0, 0.0, 27.0)   # para abaixo da cruz vazada
    return corpo().intersect(faixa)


def montar():
    tag = (cq.Workplane("XY").workplane(offset=Z_BOLSO + 0.15)
           .center(*TAG_C).circle(TAG_D / 2).extrude(TAG_H))
    return {"corpo": corpo(), "relevo": relevo(), "tag": tag}


def exportar(partes, pasta, prefixo):
    os.makedirs(pasta, exist_ok=True)
    cores = {"corpo": (0.92, 0.91, 0.88), "relevo": (0.83, 0.66, 0.29)}
    asm = cq.Assembly(name=prefixo)
    for nome, s in partes.items():
        exportar_stl(s, os.path.join(pasta, f"{prefixo}_{nome}.stl"),
                            tolerance=0.02, angularTolerance=0.1)
        if nome in cores:
            asm.add(s, name=nome, color=cq.Color(*cores[nome]))
    asm.save(os.path.join(pasta, f"{prefixo}.step"))


if __name__ == "__main__":
    partes = montar()
    exportar(partes, os.path.join(AQUI, "c3_atril_mesa"), "c3_atril")
    cupom = cupom_berco()
    exportar_stl(cupom, os.path.join(AQUI, "c3_atril_mesa", "c3_cupom_berco.stl"), tolerance=0.02, angularTolerance=0.1)
    print(f"cupom do berço: vol {cupom.val().Volume()/1000:.1f} cm3")
    c = partes["corpo"].val()
    bb = c.BoundingBox()
    cg = c.Center()
    print(f"corpo: vol {c.Volume()/1000:.1f} cm3  bbox x[{bb.xmin:.1f},{bb.xmax:.1f}] "
          f"y[{bb.ymin:.1f},{bb.ymax:.1f}] z[{bb.zmin:.1f},{bb.zmax:.1f}]  cg y={cg.y:.1f} z={cg.z:.1f}")
    E, L1, L2 = pontos_berco()
    print("berço: E", [round(v, 2) for v in E], "L1", [round(v, 2) for v in L1], "L2", [round(v, 2) for v in L2])
    print("ok")
