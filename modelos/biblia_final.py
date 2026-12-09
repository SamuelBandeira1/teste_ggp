"""
Bíblia NFC, versão de venda (rodada 3).

Mudanças pedidas pelo Samuel depois de imprimir o modelo dele:
- desenho centralizado e margens iguais;
- peça menor: capa de 30 x 42 mm e livro de 7,6 mm; por fora, com o bojo da lombada e o relevo
  do verso, 31 x 42 x 8 mm;
- argola presa no canto de cima, do lado da lombada, como na peça azul do Samuel: entra por uma
  boca na lombada e sai por outra na cabeça do livro, por um canal curto escondido (sem furo na capa);
- impressão de face para baixo na placa texturizada: a capa sai com a textura da placa,
  sem passar ferro. Cruz, título e moldura viram cor embutida nas 3 primeiras camadas;
- símbolo de NFC em relevo no verso.

O desenho é feito com a capa virada para cima (z = T é a frente) e girado 180° no eixo Y
na hora de exportar, para a frente ficar na mesa.

Cada cor é uma peça separada, para o Bambu Studio:
  corpo, paginas, frente_moldura, frente_titulo, frente_cruz, verso_moldura, verso_nfc.
Peças com o mesmo filamento se juntam no fatiamento e não custam troca.

Rodar: python3 modelos/biblia_final.py
"""
import math
import os

import cadquery as cq
from shapely import affinity

from stl_limpo import exportar_stl
from tipografia import palavra, solido_de_poligono

AQUI = os.path.dirname(os.path.abspath(__file__))
FONTE_TITULO = os.path.join(AQUI, "fontes", "Cinzel-Black.ttf")      # SIL OFL 1.1, uso comercial livre
FONTE_TEXTO = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"   # textos pequenos: traço uniforme
VERSO_CAP = 2.4

# ---------------------------------------------------------------------------
# Medidas (mm). Alturas em múltiplos de 0,2 para casar com as camadas.
# ---------------------------------------------------------------------------
W, H = 30.0, 42.0        # capa: largura x altura (sem o bojo da lombada)
T = 7.6                  # espessura do livro, capa a capa
TB = 1.4                 # espessura de cada capa
CH = 0.4                 # chanfro de 45° na borda de fora das capas
SQ = 0.6                 # quanto a capa passa das páginas (e chanfro de dentro, 45°)
R_CANTO = 2.0            # cantos arredondados do lado das páginas
BOJO = 0.8               # lombada arredondada sai 0,8 mm para fora
LOMBADA_IN = 1.0         # espessura da lombada para dentro do contorno da capa
FRISO_BOJO, FRISO_L = 0.35, 0.9
INLAY = 0.6              # cor embutida na frente: 3 camadas de 0,2
RELEVO = 0.4             # relevo do verso: 2 camadas

MARGEM = 2.2             # da borda da capa até a moldura (igual nos 4 lados)
LINHA = 0.8              # largura da linha da moldura

# tag NTAG213 adesiva redonda de 25 mm, perto da frente
TAG_D, TAG_ESP = 25.0, 0.2
BOLSO_D, BOLSO_H = 25.6, 0.4
BOLSO_Z_IMP = 1.0        # fundo do bolso, medido da mesa (frente). Bolso de 1,0 a 1,4 mm
PAUSA_Z = BOLSO_Z_IMP + BOLSO_H + 0.2   # topo da primeira camada que cobre o bolso: 1,6 mm

# canal da argola no canto de cima, do lado da lombada: arco com o raio da argola que entra por uma
# boca na lombada e sai por outra na cabeça do livro. O canto entre as bocas é o que a argola abraça.
ARGOLA_D, ARGOLA_FIO = 25.0, 2.0
R_ARG = (ARGOLA_D - ARGOLA_FIO) / 2      # 11,5 mm: raio da linha de centro do arame
BOCA_LOMBADA_Y = H - 7.5  # centro da boca da lombada: logo abaixo da nervura de cima (y 37,9)
BOCA_CABECA_X = 5.5       # centro da boca da cabeça, medido da lombada (x = 0)
CANAL_R = 1.9            # meia largura do canal (3,8 mm): argolas de 22 a 28 mm com fio de até 2 mm (analise/canal_argola.md)
CANAL_PONTA = 2.3        # altura do teto acima do centro (canal de 4,2 mm de altura)
BOCA_R = 2.35            # escareado das bocas (2,4 encostaria na face de baixo das páginas: malha não-manifold)


def caixa(x0, x1, y0, y1, z0, z1):
    return (cq.Workplane("XY").workplane(offset=z0)
            .center((x0 + x1) / 2, (y0 + y1) / 2)
            .rect(x1 - x0, y1 - y0).extrude(z1 - z0))


def placa_capa(z0, frente):
    """Capa com chanfro de fora (CH) e de dentro (SQ) nos três lados abertos."""
    p = caixa(0, W, 0, H, z0, z0 + TB).edges("|Z and >X").fillet(R_CANTO)
    fora, dentro = (">Z", "<Z") if frente else ("<Z", ">Z")
    p = p.faces(fora).edges("not <X").chamfer(CH)
    p = p.faces(dentro).edges("not <X").chamfer(SQ)
    return p


def perfil_lombada(bojo, y0, y1):
    plano = cq.Plane(origin=(0, y1, 0), xDir=(1, 0, 0), normal=(0, -1, 0))
    return (cq.Workplane(plano)
            .moveTo(LOMBADA_IN, 0).lineTo(0, 0)
            .threePointArc((-bojo, T / 2), (0, T))
            .lineTo(LOMBADA_IN, T).close()
            .extrude(y1 - y0))


def plano_paginas(x_esq, folga=0.0):
    """Planta do bloco de páginas (recuado SQ nos três lados abertos)."""
    x0, x1 = x_esq, W - SQ - folga
    y0, y1 = SQ + folga, H - SQ - folga
    return (x0, x1, y0, y1, max(R_CANTO - SQ - folga, 0.2))


def prisma_planta(planta, z0, z1):
    x0, x1, y0, y1, r = planta
    return caixa(x0, x1, y0, y1, z0, z1).edges("|Z and >X").fillet(r)


def bloco_paginas():
    planta = plano_paginas(LOMBADA_IN)
    bloco = prisma_planta(planta, TB, T - TB)
    # vincos de 0,15 mm a cada 0,6 mm nas três bordas abertas: imitam as folhas.
    # Cada vinco ocupa exatamente uma camada de 0,2 mm (z de impressão 1,6; 2,2; ... 5,8).
    dentro = plano_paginas(LOMBADA_IN - 1.0, folga=0.15)
    for k in range(8):
        z_imp = 1.6 + 0.6 * k
        z = T - z_imp - 0.2                      # z de desenho do vinco
        anel = prisma_planta(planta, z, z + 0.2).cut(prisma_planta(dentro, z - 0.1, z + 0.3))
        bloco = bloco.cut(anel)
    return bloco


def envelope_corpo():
    corpo = placa_capa(T - TB, frente=True).union(placa_capa(0, frente=False))
    corpo = corpo.union(perfil_lombada(BOJO, 0, H))
    for y0 in (3.2, H - 3.2 - FRISO_L):
        corpo = corpo.union(perfil_lombada(BOJO + FRISO_BOJO, y0, y0 + FRISO_L))
    return corpo


# ---------------------------------------------------------------------------
# Canal da argola e bolso da tag
# ---------------------------------------------------------------------------
def gota_toro(r, ponta, cx, cy, zc):
    """Toro com seção em gota: circunferência de raio r e ponta de 45° para -z de desenho
    (que vira +z na impressão: o teto do canal sobe em 45° e imprime sem suporte)."""
    plano = cq.Plane(origin=(0, 0, 0), xDir=(1, 0, 0), normal=(0, -1, 0))  # local (u, v) = global (x, z)
    a = math.radians(45)
    # pontos da gota no semiplano (raio, z)
    p1 = (R_ARG + r * math.cos(a), zc - r * math.sin(a))
    p2 = (R_ARG - r * math.cos(a), zc - r * math.sin(a))
    corte = zc - ponta                           # topo achatado da gota
    d = (zc - r * math.sin(a)) - corte           # altura do trecho de 45°
    q1 = (p1[0] - d, corte)
    q2 = (p2[0] + d, corte)
    perfil = (cq.Workplane(plano)
              .moveTo(*p1)
              .threePointArc((R_ARG + r, zc), (R_ARG, zc + r))
              .threePointArc((R_ARG - r, zc), p2)
              .lineTo(*q2).lineTo(*q1).close())
    toro = perfil.revolve(360, (0, 0, 0), (0, 1, 0))
    return toro.translate((cx, cy, 0))


def geometria_canal():
    """Centro da argola e arco do canal, a partir das duas bocas (desenho, no meio da espessura).
    A boca da lombada fica no ponto mais saliente do bojo; a da cabeça, na face de cima das páginas."""
    p1 = (-BOJO, BOCA_LOMBADA_Y)
    p2 = (BOCA_CABECA_X, H - SQ)
    mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    corda = math.hypot(dx, dy)
    h = math.sqrt(R_ARG ** 2 - (corda / 2) ** 2)
    cx, cy = mx - dy / corda * h, my + dx / corda * h       # centro fora do canto (x menor, y maior)
    canto = (-BOJO, H)
    ponte = (R_ARG - CANAL_R) - math.hypot(canto[0] - cx, canto[1] - cy)
    return {"centro": (cx, cy, T / 2), "boca_lombada": p1, "boca_cabeca": p2, "corda": corda,
            "meio_angulo": math.asin(corda / 2 / R_ARG), "ponte_no_canto": ponte}


def canal_argola():
    g = geometria_canal()
    cx, cy, zc = g["centro"]
    canal = gota_toro(CANAL_R, CANAL_PONTA, cx, cy, zc)
    # escareado só no último trecho perto de cada face: cabeça (y alto) e lombada (x baixo)
    perto = caixa(-5, W + 5, H - SQ - 0.6, H + 30, -5, T + 5).union(caixa(-30, 0.2, -5, H + 30, -5, T + 5))
    boca = gota_toro(BOCA_R, CANAL_PONTA + 0.4, cx, cy, zc).intersect(perto)
    return canal.union(boca), g


def bolso_tag(cx, cy):
    z0 = T - BOLSO_Z_IMP - BOLSO_H             # z de desenho
    return cq.Workplane("XY").workplane(offset=z0).center(cx, cy).circle(BOLSO_D / 2).extrude(BOLSO_H)


def tag_solida(cx, cy):
    z0 = T - BOLSO_Z_IMP - TAG_ESP
    return cq.Workplane("XY").workplane(offset=z0).center(cx, cy).circle(TAG_D / 2).extrude(TAG_ESP)


# ---------------------------------------------------------------------------
# Arte da frente (cor embutida) e do verso (relevo)
# ---------------------------------------------------------------------------
def texto_base(txt, cap, fonte, cx, y_base, z0, h, fonte_ref="BIBLIA"):
    """Texto centrado em x pela largura e apoiado na linha de base y_base.
    `cap` é a altura da maiúscula; o tamanho da fonte sai da medida de uma palavra só de maiúsculas."""
    sonda = cq.Workplane("XY").text(fonte_ref, 10.0, 1.0, fontPath=fonte, halign="left", valign="bottom")
    bb = sonda.val().BoundingBox()
    tamanho = 10.0 * cap / (bb.ymax - bb.ymin)
    t = (cq.Workplane("XY").workplane(offset=z0)
         .text(txt, tamanho, h, fontPath=fonte, halign="left", valign="bottom"))
    sem_acento = txt.replace("Í", "I").replace("Á", "A").replace("É", "E")
    ref = (cq.Workplane("XY").text(sem_acento, tamanho, h, fontPath=fonte, halign="left", valign="bottom")
           .val().BoundingBox())
    return t.translate((cx - (ref.xmin + ref.xmax) / 2, y_base - ref.ymin, 0))


def texto_poly(txt, fonte, cap, espaco, cx, y_base, z0, h):
    """Texto montado em polígonos (tipografia.py), centrado em cx e apoiado em y_base."""
    g = palavra(txt, fonte, cap, espaco=espaco)
    g = affinity.translate(g, xoff=cx, yoff=y_base)
    return solido_de_poligono(g, z0, h), g


def moldura(x0, x1, y0, y1, larg, z0, h):
    fora = caixa(x0, x1, y0, y1, z0, z0 + h)
    dentro = caixa(x0 + larg, x1 - larg, y0 + larg, y1 - larg, z0 - 0.1, z0 + h + 0.1)
    return fora.cut(dentro)


CRUZ_ALT, CRUZ_LARG, CRUZ_ESP = 16.0, 10.4, 2.0


def cruz(cx, cy, z0, h):
    """Cruz latina centrada no retângulo que a contém (cx, cy = centro desse retângulo)."""
    braco = (CRUZ_LARG - CRUZ_ESP) / 2                 # braço lateral = braço de cima
    y_base = cy - CRUZ_ALT / 2
    y_barra = y_base + CRUZ_ALT - braco - CRUZ_ESP / 2  # centro da barra
    vert = caixa(cx - CRUZ_ESP / 2, cx + CRUZ_ESP / 2, y_base, y_base + CRUZ_ALT, z0, z0 + h)
    horiz = caixa(cx - CRUZ_LARG / 2, cx + CRUZ_LARG / 2, y_barra - CRUZ_ESP / 2, y_barra + CRUZ_ESP / 2, z0, z0 + h)
    return vert.union(horiz)


TITULO_CAP, SUB_CAP = 3.6, 2.5


def arte_frente():
    z0 = T - INLAY
    cx, cy = W / 2, H / 2
    mold = moldura(MARGEM, W - MARGEM, MARGEM, H - MARGEM, LINHA, z0, INLAY)
    c = cruz(cx, cy, z0, INLAY)
    # título e subtítulo centrados nos espaços acima e abaixo da cruz
    dentro_topo = H - MARGEM - LINHA
    dentro_base = MARGEM + LINHA
    topo_cruz, base_cruz = cy + CRUZ_ALT / 2, cy - CRUZ_ALT / 2
    y_tit = (dentro_topo + topo_cruz) / 2 - TITULO_CAP / 2
    y_sub = (base_cruz + dentro_base) / 2 - SUB_CAP / 2
    tit, _ = texto_poly("BÍBLIA", FONTE_TITULO, TITULO_CAP, 0.15, cx, y_tit, z0, INLAY)
    sub, _ = texto_poly("SAGRADA", FONTE_TEXTO, SUB_CAP, 0.45, cx, y_sub, z0, INLAY)
    return {"frente_moldura": mold, "frente_titulo": tit.union(sub, clean=False), "frente_cruz": c}


def ondas(cx, cy, z0, h, larg=0.85, raios=(2.0, 3.5, 5.0), abertura=45.0):
    """Três arcos abrindo para a direita (sinal de aproximação, como nas maquininhas)."""
    s = None
    a0, a1 = math.radians(-abertura), math.radians(abertura)
    for r in raios:
        ro, ri = r + larg / 2, r - larg / 2
        pts_o = [(cx + ro * math.cos(a), cy + ro * math.sin(a)) for a in (a0, 0.0, a1)]
        pts_i = [(cx + ri * math.cos(a), cy + ri * math.sin(a)) for a in (a1, 0.0, a0)]
        arco = (cq.Workplane("XY").workplane(offset=z0)
                .moveTo(*pts_o[0]).threePointArc(pts_o[1], pts_o[2])
                .lineTo(*pts_i[0]).threePointArc(pts_i[1], pts_i[2]).close().extrude(h))
        for a in (a0, a1):                      # pontas arredondadas
            arco = arco.union(cq.Workplane("XY").workplane(offset=z0)
                              .center(cx + r * math.cos(a), cy + r * math.sin(a)).circle(larg / 2).extrude(h))
        s = arco if s is None else s.union(arco)
    return s


def celular_icone(cx, cy, z0, h, larg=5.4, alt=9.4, linha=0.8, r=1.2):
    fora = (cq.Workplane("XY").workplane(offset=z0).center(cx, cy).rect(larg, alt).extrude(h)
            .edges("|Z").fillet(r))
    dentro = (cq.Workplane("XY").workplane(offset=z0 - 0.1).center(cx, cy)
              .rect(larg - 2 * linha, alt - 2 * linha).extrude(h + 0.2).edges("|Z").fillet(max(r - linha, 0.2)))
    botao = cq.Workplane("XY").workplane(offset=z0).center(cx, cy - alt / 2 + linha + 0.95).circle(0.5).extrude(h)
    return fora.cut(dentro).union(botao)


def simbolo_nfc(z0, h):
    """Celular + ondas, montado em torno da origem e depois centralizado."""
    cel = celular_icone(0, 0, z0, h)
    # ondas com centro perto da borda do celular e folga de ~0,7 mm até ela: sem encostar
    on = ondas(2.2, 0, z0, h, raios=(2.1, 3.6, 5.1))
    s = cel.union(on)
    bb = s.val().BoundingBox()
    return s.translate((-(bb.xmin + bb.xmax) / 2, -(bb.ymin + bb.ymax) / 2, 0)), bb.ylen


def arte_verso():
    """Relevo no verso. Desenhado como visto de trás e espelhado em x (o verso olha para -z)."""
    z0, h = -RELEVO, RELEVO
    cx = W / 2
    mold = moldura(MARGEM, W - MARGEM, MARGEM, H - MARGEM, LINHA, z0, h)
    icone, alt_icone = simbolo_nfc(z0, h)
    # bloco centralizado na altura: ícone, NFC, APROXIME, O CELULAR
    g1, cap_nfc, g2, cap_txt, g3 = 2.2, 3.4, 2.6, VERSO_CAP, 1.3
    total = alt_icone + g1 + cap_nfc + g2 + cap_txt + g3 + cap_txt
    topo = H / 2 + total / 2
    y_icone = topo - alt_icone / 2
    y_nfc = topo - alt_icone - g1 - cap_nfc
    y_l1 = y_nfc - g2 - cap_txt
    y_l2 = y_l1 - g3 - cap_txt
    icone = icone.translate((cx, y_icone, 0))
    nfc, _ = texto_poly("NFC", FONTE_TITULO, cap_nfc, 0.25, cx, y_nfc, z0, h)
    l1, _ = texto_poly("APROXIME", FONTE_TEXTO, cap_txt, 0.3, cx, y_l1, z0, h)
    l2, _ = texto_poly("O CELULAR", FONTE_TEXTO, cap_txt, 0.3, cx, y_l2, z0, h)
    simbolo = icone.union(nfc, clean=False).union(l1, clean=False).union(l2, clean=False)
    esp = lambda s: s.mirror("YZ", basePointVector=(W / 2, 0, 0))
    return {"verso_moldura": esp(mold), "verso_nfc": esp(simbolo)}


# ---------------------------------------------------------------------------
# Montagem
# ---------------------------------------------------------------------------
def centro_de_massa_x(solido):
    return cq.Shape.centerOfMass(solido.val()).x


def montar():
    corpo = envelope_corpo()
    paginas = bloco_paginas()
    cx_massa = centro_de_massa_x(corpo.union(paginas))
    canal, geo = canal_argola()
    bolso = bolso_tag(W / 2, H / 2)
    vazios = canal.union(bolso)
    corpo = corpo.cut(paginas).cut(vazios)
    paginas = paginas.cut(vazios)
    frente = arte_frente()
    for s in frente.values():
        corpo = corpo.cut(s, clean=False)
    partes = {"corpo": corpo, "paginas": paginas, **frente, **arte_verso()}
    info = {"cx_massa": cx_massa, "centro_argola": geo["centro"], "geo_canal": geo, "canal": canal,
            "envelope": envelope_corpo().union(bloco_paginas())}
    return partes, tag_solida(W / 2, H / 2), info


def para_impressao(solido):
    """Gira 180° em Y: a frente (z = T) vai para a mesa (z = 0)."""
    return solido.rotate((0, 0, 0), (0, 1, 0), 180).translate((W, 0, T))


CORES = {"corpo": (0.07, 0.07, 0.08), "paginas": (0.07, 0.07, 0.08),
         "frente_moldura": (0.83, 0.66, 0.29), "frente_titulo": (0.83, 0.66, 0.29),
         "frente_cruz": (0.83, 0.66, 0.29), "verso_moldura": (0.07, 0.07, 0.08),
         "verso_nfc": (0.83, 0.66, 0.29)}


def exportar(partes, tag, pasta, prefixo="biblia", canal=None, envelope=None):
    os.makedirs(pasta, exist_ok=True)
    asm = cq.Assembly(name=prefixo)
    for nome, corpo in partes.items():
        imp = para_impressao(corpo)
        fechado = exportar_stl(imp, os.path.join(pasta, f"{prefixo}_{nome}.stl"),
                               tolerance=0.005, angularTolerance=0.05)
        if fechado is False:
            print(f"  aviso: malha aberta em {nome}")
        asm.add(imp, name=nome, color=cq.Color(*CORES[nome]))
    exportar_stl(para_impressao(tag), os.path.join(pasta, f"{prefixo}_tag_so_para_render.stl"))
    if canal is not None:   # o vazio do canal, só para a imagem de raio-x
        dentro = canal.intersect(envelope if envelope is not None else caixa(-5, W + 5, -1, H, -5, T + 5))
        exportar_stl(para_impressao(dentro), os.path.join(pasta, f"{prefixo}_canal_so_para_render.stl"))
    asm.save(os.path.join(pasta, f"{prefixo}.step"))


def resumo(partes):
    total = 0.0
    for nome, corpo in partes.items():
        imp = para_impressao(corpo)
        bb = imp.val().BoundingBox()
        vol = imp.val().Volume()
        total += vol
        print(f"  {nome:15s} vol {vol/1000:6.3f} cm3  x[{bb.xmin:6.2f},{bb.xmax:6.2f}] "
              f"y[{bb.ymin:6.2f},{bb.ymax:6.2f}] z[{bb.zmin:5.2f},{bb.zmax:5.2f}]")
    print(f"  total maciço {total/1000:.3f} cm3 = {total/1000*1.24:.1f} g de PLA se fosse 100% cheio")


if __name__ == "__main__":
    partes, tag, info = montar()
    print("centro de massa x (desenho):", round(info["cx_massa"], 3))
    print("centro da argola (desenho):", tuple(round(v, 2) for v in info["centro_argola"]))
    g = info["geo_canal"]
    print(f"canal no canto: arco de {2 * math.degrees(g['meio_angulo']):.0f}° ({2 * g['meio_angulo'] * R_ARG:.1f} mm), "
          f"corda {g['corda']:.2f} mm, ponte no canto {g['ponte_no_canto']:.2f} mm")
    resumo(partes)
    exportar(partes, tag, os.path.join(AQUI, "biblia_final"), canal=info["canal"], envelope=info["envelope"])
    print("pausa: antes da camada que termina em", PAUSA_Z, "mm")
    print("ok")
