"""
Conceito 1: Bíblia de bolso com NFC (chaveiro).

Livro em miniatura impresso deitado: capa de baixo, bloco de páginas, capa de cima,
detalhes dourados no topo. A cor muda por camada, então a mesa cheia gasta poucas
trocas no AMS. A tag NFC entra numa pausa, dentro do bloco de páginas.

Gera um STL por cor (para montar no Bambu Studio) e um STEP com tudo.
Rodar: python3 modelos/c1_biblia_bolso.py
"""
import os
import cadquery as cq
from stl_limpo import exportar_stl

AQUI = os.path.dirname(os.path.abspath(__file__))
FONTE_SERIFA = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONTE_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# ---------------------------------------------------------------------------
# Medidas (mm)
# ---------------------------------------------------------------------------
W, H = 34.0, 46.0        # capa: largura x altura
TC = 1.4                 # espessura de cada capa (7 camadas de 0,2)
TP = 6.0                 # bloco de páginas
T = 2 * TC + TP          # 8,8 mm de livro
LOMBADA = 1.8            # parte da lombada dentro do contorno da capa
BOJO = 1.2               # quanto a lombada arredondada sai para fora
RECUO_PAG = 1.0          # páginas recuadas em relação à capa
OURO_H = 0.6             # relevo dourado (3 camadas)
TAG_D, TAG_H = 25.0, 0.3 # NTAG213 adesiva de 25 mm
BOLSO_D, BOLSO_H = 25.8, 0.6
Z_BOLSO = TC + TP - 1.2  # bolso de 6,2 a 6,8: pausa antes da camada de 7,0 mm (a primeira que cobre o bolso)


def caixa(x0, x1, y0, y1, z0, z1):
    return (cq.Workplane("XY").workplane(offset=z0)
            .center((x0 + x1) / 2, (y0 + y1) / 2)
            .rect(x1 - x0, y1 - y0).extrude(z1 - z0))


def capa(z0):
    placa = caixa(0, W, 0, H, z0, z0 + TC)
    return placa.edges("|Z and >X").fillet(1.6)


def perfil_lombada(bojo, y0, y1):
    """Perfil no plano XZ (x = X global, y local = Z global), extrudado de y1 até y0."""
    plano = cq.Plane(origin=(0, y1, 0), xDir=(1, 0, 0), normal=(0, -1, 0))
    return (cq.Workplane(plano)
            .moveTo(LOMBADA, 0).lineTo(0, 0)
            .threePointArc((-bojo, T / 2), (0, T))
            .lineTo(LOMBADA, T).close()
            .extrude(y1 - y0))


def alca():
    """Alça para a argola no alto da lombada. Começa na mesa (z = 0) para imprimir sem suporte."""
    cx, r_ext, r_furo = 1.0, 3.2, 1.6
    corpo = (cq.Workplane("XY")
             .moveTo(cx - r_ext, H - 1.0).lineTo(cx + r_ext, H - 1.0)
             .lineTo(cx + r_ext, H + 4.0)
             .threePointArc((cx, H + 4.0 + r_ext), (cx - r_ext, H + 4.0))
             .close().extrude(3.0))
    furo = cq.Workplane("XY").center(cx, H + 4.0).circle(r_furo).extrude(3.0)
    return corpo.cut(furo)


def fitinha():
    pts = [(21.0, 2.0), (24.0, 2.0), (24.0, -6.0), (22.5, -4.6), (21.0, -6.0)]
    return cq.Workplane("XY").polyline(pts).close().extrude(1.0)


def bloco_paginas():
    x0, x1 = LOMBADA, W - RECUO_PAG
    y0, y1 = RECUO_PAG, H - RECUO_PAG
    bloco = caixa(x0, x1, y0, y1, TC, TC + TP)
    # vincos horizontais nas três bordas abertas: imitam as folhas
    prof, alt = 0.25, 0.4
    for k in range(5):
        z = TC + 0.8 + k * 1.0
        anel = (caixa(x0 + 2.0, W + 1, -1, H + 1, z, z + alt)
                .cut(caixa(x0 + 1.0, x1 - prof, y0 + prof, y1 - prof, z - 0.1, z + alt + 0.1)))
        bloco = bloco.cut(anel)
    # bolso da tag NFC
    cx, cy = (x0 + x1) / 2, H / 2
    bolso = (cq.Workplane("XY").workplane(offset=Z_BOLSO)
             .center(cx, cy).circle(BOLSO_D / 2).extrude(BOLSO_H))
    return bloco.cut(bolso), (cx, cy)


def texto(txt, altura_maiuscula, fonte, cx, cy, z0, h):
    """Texto centrado com altura de maiúscula aproximada."""
    tamanho = altura_maiuscula / 0.73
    t = (cq.Workplane("XY").workplane(offset=z0)
         .text(txt, tamanho, h, fontPath=fonte, halign="center", valign="center"))
    bb = t.val().BoundingBox()
    return t.translate((cx - (bb.xmin + bb.xmax) / 2, cy - (bb.ymin + bb.ymax) / 2, 0))


def moldura(x0, x1, y0, y1, larg, z0, h):
    fora = caixa(x0, x1, y0, y1, z0, z0 + h)
    dentro = caixa(x0 + larg, x1 - larg, y0 + larg, y1 - larg, z0 - 0.1, z0 + h + 0.1)
    return fora.cut(dentro)


def cruz(cx, cy_barra, z0, h, alt=19.0, larg_barra=13.0, esp=2.6, base_y=11.0):
    vert = caixa(cx - esp / 2, cx + esp / 2, base_y, base_y + alt, z0, z0 + h)
    horiz = caixa(cx - larg_barra / 2, cx + larg_barra / 2, cy_barra - esp / 2, cy_barra + esp / 2, z0, z0 + h)
    return vert.union(horiz)


def detalhes_dourados(variante, cx):
    z0 = T
    m = moldura(LOMBADA + 2.4, W - 2.2, 2.2, H - 2.2, 0.9, z0, OURO_H)   # 0,9 mm = 2 linhas de bico
    if variante == "biblia":
        c = cruz(cx, 24.5, z0, OURO_H)
        t = texto("BÍBLIA", 4.2, FONTE_SERIFA, cx, 36.6, z0, OURO_H)
        return m.union(c).union(t)
    if variante == "sao_bento":
        cy = 25.0
        anel = (cq.Workplane("XY").workplane(offset=z0).center(cx, cy).circle(11.5).extrude(OURO_H)
                .cut(cq.Workplane("XY").workplane(offset=z0 - 0.1).center(cx, cy).circle(10.5).extrude(OURO_H + 0.2)))
        braco = 2.6
        c = (caixa(cx - braco / 2, cx + braco / 2, cy - 9.0, cy + 9.0, z0, z0 + OURO_H)
             .union(caixa(cx - 9.0, cx + 9.0, cy - braco / 2, cy + braco / 2, z0, z0 + OURO_H)))
        letras = None
        for txt, dx, dy in [("C", -4.6, 4.6), ("S", 4.6, 4.6), ("P", -4.6, -4.6), ("B", 4.6, -4.6)]:
            l = texto(txt, 3.6, FONTE_SANS, cx + dx, cy + dy, z0, OURO_H)
            letras = l if letras is None else letras.union(l)
        t = texto("BÍBLIA", 3.4, FONTE_SERIFA, cx, 40.0, z0, OURO_H)
        return m.union(anel).union(c).union(letras).union(t)
    raise ValueError(variante)


def montar(variante="biblia"):
    paginas, (cx, cy) = bloco_paginas()
    fita = fitinha()
    capa_baixo = capa(0).cut(fita)
    capa_cima = capa(TC + TP)
    lombada = perfil_lombada(BOJO, 0, H)
    for y0 in (5.0, H - 6.2):
        lombada = lombada.union(perfil_lombada(BOJO + 0.45, y0, y0 + 1.2))
    corpo_capa = capa_baixo.union(capa_cima).union(lombada).union(alca())
    ouro = detalhes_dourados(variante, cx)
    tag = (cq.Workplane("XY").workplane(offset=Z_BOLSO + 0.15)
           .center(cx, cy).circle(TAG_D / 2).extrude(TAG_H))
    return {"capa": corpo_capa, "paginas": paginas, "ouro": ouro, "fita": fita, "tag": tag}


def exportar(partes, pasta, prefixo):
    os.makedirs(pasta, exist_ok=True)
    cores = {"capa": (0.08, 0.08, 0.09), "paginas": (0.95, 0.93, 0.88),
             "ouro": (0.83, 0.66, 0.29), "fita": (0.70, 0.12, 0.15), "tag": (0.2, 0.5, 0.9)}
    asm = cq.Assembly(name=prefixo)
    for nome, corpo in partes.items():
        exportar_stl(corpo, os.path.join(pasta, f"{prefixo}_{nome}.stl"),
                            tolerance=0.01, angularTolerance=0.08)
        if nome != "tag":
            asm.add(corpo, name=nome, color=cq.Color(*cores[nome]))
    asm.save(os.path.join(pasta, f"{prefixo}.step"))


def resumo(partes):
    for nome, corpo in partes.items():
        bb = corpo.val().BoundingBox()
        vol = corpo.val().Volume()
        print(f"  {nome:8s} vol {vol/1000:6.2f} cm3  x[{bb.xmin:6.1f},{bb.xmax:6.1f}] "
              f"y[{bb.ymin:6.1f},{bb.ymax:6.1f}] z[{bb.zmin:5.2f},{bb.zmax:5.2f}]")


if __name__ == "__main__":
    for variante in ("biblia", "sao_bento"):
        partes = montar(variante)
        print(f"Variante {variante}:")
        resumo(partes)
        exportar(partes, os.path.join(AQUI, "c1_biblia_bolso"), f"c1_{variante}")
    print("ok")
