"""
Placa de bancada com NFC do restaurante Manjar do Porto.

Duas peças:
- frente: placa de 110 x 150 x 4 mm, impressa de frente para a placa texturizada do A1. A logo e o
  texto ficam embutidos nas 3 primeiras camadas (0,6 mm), em preto, amarelo e cinza sobre o branco.
  A troca de cor só acontece nessas 3 camadas; o resto da placa é branco.
- base: suporte preto com rasgo inclinado 12° para trás, impresso deitado, sem suporte.

A tag NFC (NTAG213 adesiva de 25 mm) cola num rebaixo atrás do símbolo de celular: ficam 3,2 mm de
plástico entre a tag e o celular, o que a NTAG213 lê sem problema. Sem pausa na impressão.

A logo vem de `logo_original.jpg` (500 x 500 px), separada por cor e contornada. Traços abaixo de
0,46 mm são engrossados, para o bico de 0,4 mm conseguir desenhar.

Rodar: python3 clientes/manjar_do_porto/placa_manjar.py
Gera clientes/manjar_do_porto/stl/ e os dois 3MF em clientes/manjar_do_porto/.
"""
import math
import os
import sys

import cadquery as cq
import cv2
import numpy as np
import trimesh
from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, "..", "..")
sys.path.insert(0, os.path.join(RAIZ, "modelos"))
from stl_limpo import exportar_stl  # noqa: E402
from tipografia import engrossa_so_fino, palavra, solido_de_poligono  # noqa: E402

LOGO = os.path.join(AQUI, "logo_original.jpg")
FONTE = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"   # SIL OFL 1.1, uso comercial livre

# Frente (y = 0 é a borda de baixo, que entra no rasgo da base)
W, H, T = 110.0, 150.0, 4.0
R_CANTO = 10.0
INLAY = 0.6                 # cor embutida: 3 camadas de 0,2
ESCONDIDO = 10.0            # quanto da frente entra no rasgo
MOLDURA_RECUO, MOLDURA_LINHA = 3.5, 1.2
LOGO_LARG = 92.0            # largura da logo, da ponta esquerda à direita do risco cinza
LOGO_TOPO = H - 7.5
TXT1, TXT2 = "APROXIME O CELULAR", "PARA VER O CARDÁPIO"
CAP1, CAP2 = 5.0, 3.6
MINIMO = 0.46               # traço mínimo depois de engrossar

# Tag
TAG_D, TAG_REBAIXO = 26.0, 0.8

# Base
BASE_L, BASE_P, BASE_A = 124.0, 60.0, 16.0
INCLINA = 12.0              # graus para trás
RASGO_FOLGA = 0.35          # largura do rasgo = T + folga
RASGO_FUNDO = 11.0          # medido ao longo da inclinação
RASGO_Y = 20.0              # da borda da frente da base até a face da frente da placa, no topo

CORES = {"branco": (0.95, 0.95, 0.93), "preto": (0.05, 0.05, 0.05),
         "amarelo": (0.97, 0.85, 0.38), "cinza": (0.48, 0.47, 0.45)}
FILAMENTO = {"preto": 1, "branco": 2, "amarelo": 3, "cinza": 4}


# ---------- logo: pixel -> polígonos por cor ----------

def _poligonos(mascara, area_min):
    cs, hier = cv2.findContours(mascara.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    if hier is None:
        return []
    hier = hier[0]
    polys = []
    for i, c in enumerate(cs):
        if hier[i][3] != -1 or len(c) < 3:
            continue
        ext = c[:, 0, :].astype(float)
        furos = []
        j = hier[i][2]
        while j != -1:
            if len(cs[j]) >= 3:
                furos.append(cs[j][:, 0, :].astype(float))
            j = hier[j][0]
        p = Polygon(ext, furos).buffer(0)
        if p.area >= area_min:
            polys.append(p)
    return polys


def logo_por_cor():
    """Polígonos em mm, olhando de frente, com o centro da largura em x = 0 e o topo em y = 0."""
    im = cv2.imread(LOGO)
    esc = 4
    up = cv2.resize(im, None, fx=esc, fy=esc, interpolation=cv2.INTER_CUBIC)[:, :, ::-1].astype(int)
    r, g, b = up[:, :, 0], up[:, :, 1], up[:, :, 2]
    sat = up.max(2) - up.min(2)
    # suaviza o serrilhado do JPEG antes de separar: borra a imagem (meio pixel da original)
    lum_bruta = (0.299 * r + 0.587 * g + 0.114 * b).astype(np.float32)
    lum = cv2.GaussianBlur(lum_bruta, (0, 0), 2.5)
    amarelo = cv2.GaussianBlur(((sat > 60) & (r > 150)).astype(np.float32), (0, 0), 2.5) > 0.5
    tinta = (~amarelo) & (lum < 190)              # tudo que não é fundo nem amarelo
    # cinza ou preto se decide na imagem sem borrar: letra preta fina, borrada, viraria cinza
    cinza = (~amarelo) & (lum_bruta > 60) & (lum_bruta < 225)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    cinza = cv2.morphologyEx(cinza.astype(np.uint8), cv2.MORPH_OPEN, k).astype(bool)   # tira a borda do anti-serrilhado
    cinza = (cv2.GaussianBlur(cinza.astype(np.float32), (0, 0), 2.0) > 0.5) & tinta
    preto = tinta & (~cinza)
    bruto = {"preto": _poligonos(preto, 150), "amarelo": _poligonos(amarelo, 150),
             "cinza": _poligonos(cinza, 350)}
    tudo = unary_union([p for ps in bruto.values() for p in ps])
    x0, y0, x1, y1 = tudo.bounds
    mm = LOGO_LARG / (x1 - x0)
    saida = {}
    for cor, ps in bruto.items():
        geo = unary_union(ps).simplify(1.2, preserve_topology=True)
        # imagem: y cresce para baixo -> espelha em y
        geo = affinity.scale(geo, xfact=mm, yfact=-mm, origin=(0, 0))
        geo = affinity.translate(geo, xoff=-(x0 + x1) / 2 * mm, yoff=y0 * mm)
        saida[cor] = geo.buffer(0)
    return saida, (y1 - y0) * mm


# ---------- desenhos ----------

def arco(cx, cy, r, larg, abre):
    anel = Point(cx, cy).buffer(r + larg / 2, quad_segs=64).difference(Point(cx, cy).buffer(r - larg / 2, quad_segs=64))
    a = math.radians(abre)
    cunha = Polygon([(cx, cy), (cx + 3 * r * math.cos(-a), cy + 3 * r * math.sin(-a)),
                     (cx + 3 * r, cy), (cx + 3 * r * math.cos(a), cy + 3 * r * math.sin(a))])
    pontas = [Point(cx + r * math.cos(s * a), cy + r * math.sin(s * a)).buffer(larg / 2, quad_segs=16) for s in (-1, 1)]
    return unary_union([anel.intersection(cunha)] + pontas)


def icone_nfc(cx, cy):
    """Celular com três ondas à direita, centrado em (cx, cy). 15 mm de altura."""
    larg, alt, linha = 9.0, 15.0, 1.3
    fora = box(-larg / 2 + 1.8, -alt / 2 + 1.8, larg / 2 - 1.8, alt / 2 - 1.8).buffer(1.8, quad_segs=12)
    dentro = fora.buffer(-linha, quad_segs=12)
    cel = fora.difference(dentro).union(Point(0, -alt / 2 + linha + 1.3).buffer(0.8, quad_segs=12))
    ondas = unary_union([arco(3.4, 0, r, 1.3, 42) for r in (3.6, 6.0, 8.4)])
    g = unary_union([cel, ondas])
    x0, y0, x1, y1 = g.bounds
    return affinity.translate(g, xoff=cx - (x0 + x1) / 2, yoff=cy - (y0 + y1) / 2)


def contorno_frente():
    return box(-W / 2 + R_CANTO, R_CANTO, W / 2 - R_CANTO, H - R_CANTO).buffer(R_CANTO, quad_segs=24)


def arte_frente():
    """Polígonos da frente, olhando de frente. Devolve dict cor -> polígono e o centro da tag."""
    logo, alt_logo = logo_por_cor()
    arte = {c: affinity.translate(g, yoff=LOGO_TOPO) for c, g in logo.items()}

    # moldura preta: de 1,2 mm, recuada 3,5 mm da borda, terminando acima da parte escondida
    m_fora = contorno_frente().buffer(-MOLDURA_RECUO, quad_segs=24)
    moldura = m_fora.difference(m_fora.buffer(-MOLDURA_LINHA, quad_segs=24))
    moldura = moldura.intersection(box(-W, ESCONDIDO + 3.0, W, H))

    y_logo_base = LOGO_TOPO - alt_logo
    y_icone = y_logo_base - 7.0 - 7.5
    icone = icone_nfc(0, y_icone)
    y1 = y_icone - 7.5 - 5.0 - CAP1
    y2 = y1 - 3.4 - CAP2
    t1 = affinity.translate(palavra(TXT1, FONTE, CAP1, espaco=0.25), yoff=y1)
    t2 = affinity.translate(palavra(TXT2, FONTE, CAP2, espaco=0.2, ref=TXT2.replace("Á", "A")), yoff=y2)

    arte["preto"] = unary_union([arte["preto"], moldura, icone, t1, t2])
    # engrossa traços finos e resolve sobreposição: preto > amarelo > cinza
    for c in arte:
        arte[c] = engrossa_so_fino(arte[c].buffer(0), minimo=MINIMO, folga=0.1)
    arte["amarelo"] = arte["amarelo"].difference(arte["preto"])
    arte["cinza"] = arte["cinza"].difference(arte["preto"]).difference(arte["amarelo"])
    for c in arte:
        g = arte[c].intersection(contorno_frente().buffer(-0.8))
        if c != "preto":   # lascas que sobram entre duas cores: some o que tem menos de 0,4 mm
            g = g.buffer(-0.2, quad_segs=8).buffer(0.2, quad_segs=8)
        arte[c] = g.buffer(0)
    info = {"y_icone": y_icone, "y_logo_base": y_logo_base, "y_txt2": y2, "alt_logo": alt_logo}
    return arte, info


# ---------- sólidos ----------

def espelha(geo):
    """A frente olha para a mesa: no sistema de impressão, x fica espelhado."""
    return affinity.scale(geo, xfact=-1, yfact=1, origin=(0, 0))


def extruda(geo, z0, h):
    """Polígonos shapely (com furos) -> malha fechada do trimesh entre z0 e z0 + h."""
    malhas = []
    for g in getattr(geo, "geoms", [geo]):
        if g.is_empty or g.area < 1e-3:
            continue
        m = trimesh.creation.extrude_polygon(g.simplify(0.005, preserve_topology=True), h)
        m.apply_translation((0, 0, z0))
        malhas.append(m)
    return trimesh.util.concatenate(malhas)


def frente_solidos():
    """Malhas da frente no sistema de impressão (frente na mesa, z = 0)."""
    arte, info = arte_frente()
    malhas = {c: extruda(espelha(g), 0.0, INLAY) for c, g in arte.items()}
    # branco em duas partes fechadas: a face (o que sobra entre as cores) e o miolo acima de 0,6 mm
    face = contorno_frente().difference(unary_union(list(arte.values()))).buffer(0)
    malhas["branco_face"] = extruda(espelha(face), 0.0, INLAY)
    miolo = cq.Workplane("XY").add(solido_de_poligono(espelha(contorno_frente()), INLAY, T - INLAY).val())
    # rebaixo da tag no verso, atrás do ícone
    rebaixo = cq.Workplane("XY").workplane(offset=T - TAG_REBAIXO).center(0, info["y_icone"]).circle(TAG_D / 2).extrude(1)
    malhas["branco_miolo"] = miolo.cut(rebaixo)
    return malhas, arte, info


def base_solido():
    """Base em pé na mesa: x = largura, y = profundidade (0 = frente), z = altura."""
    b = (cq.Workplane("XY").box(BASE_L, BASE_P, BASE_A, centered=(True, False, False))
         .edges("|Z").fillet(8.0).faces(">Z").edges().fillet(3.0))
    larg = T + RASGO_FOLGA
    a = math.radians(INCLINA)
    # rasgo: prisma inclinado para trás, aberto em cima; a face da frente da placa passa por (y = RASGO_Y, z = topo)
    comp = W + 1.0                   # 0,5 mm de folga de cada lado da placa; fechado nas pontas
    # perfil do rasgo no plano YZ, extrudado em x
    topo = BASE_A
    fundo = RASGO_FUNDO
    p0 = (RASGO_Y - 2 * math.tan(a), topo + 2)                       # acima do topo (corte limpo)
    p1 = (RASGO_Y + fundo * math.sin(a), topo - fundo * math.cos(a))
    p2 = (p1[0] + larg * math.cos(a), p1[1] + larg * math.sin(a))
    p3 = (p0[0] + larg * math.cos(a), p0[1] + larg * math.sin(a))
    rasgo = (cq.Workplane("YZ").workplane(offset=-comp / 2)
             .polyline([p0, p1, p2, p3]).close().extrude(comp))
    b = b.cut(rasgo)
    return b, (p0, p1, p2, p3)


def estabilidade(arte_info):
    """Centro de massa do conjunto em pé, em y (profundidade), contra o apoio da base (0 a BASE_P)."""
    dens_frente = W * H * T                     # proporcional: as duas peças com o mesmo preenchimento
    a = math.radians(INCLINA)
    # centro da frente: meio da altura visível acima do fundo do rasgo, inclinado para trás
    y_fundo = RASGO_Y + RASGO_FUNDO * math.sin(a) + T / 2 * math.cos(a)
    z_fundo = BASE_A - RASGO_FUNDO * math.cos(a)
    y_cm_frente = y_fundo + (H / 2) * math.sin(a)
    z_cm_frente = z_fundo + (H / 2) * math.cos(a)
    vol_base = BASE_L * BASE_P * BASE_A * 0.85
    y_cm = (dens_frente * y_cm_frente + vol_base * BASE_P / 2) / (dens_frente + vol_base)
    z_cm = (dens_frente * z_cm_frente + vol_base * BASE_A / 2) / (dens_frente + vol_base)
    # empurrão na frente: ângulo que o conjunto aguenta antes de tombar para trás e para frente
    tras = math.degrees(math.atan((BASE_P - y_cm) / z_cm))
    frente = math.degrees(math.atan(y_cm / z_cm))
    return y_cm, z_cm, tras, frente


def some_no_bico(geo, d=0.42):
    """Área (mm²) e número de pedaços maiores que 0,05 mm² que somem numa abertura com linha de d mm."""
    perdido = geo.difference(geo.buffer(-d / 2, quad_segs=12).buffer(d / 2, quad_segs=12))
    pedacos = [g for g in getattr(perdido, "geoms", [perdido]) if g.area > 0.05]
    return perdido.area, len(pedacos)


def exportar_render(pasta):
    """Cópias só para o render: a frente em pé no rasgo, inclinada, no sistema da base (z para cima)."""
    os.makedirs(pasta, exist_ok=True)
    a = math.radians(INCLINA)
    # impressão (x, y, z) -> em pé (-x, z, y): face para -y; depois inclina para trás e encaixa no rasgo
    em_pe = np.array([[-1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float)
    inclina = trimesh.transformations.rotation_matrix(-a, (1, 0, 0))
    y1 = RASGO_Y + RASGO_FUNDO * math.sin(a) + 0.15 * math.cos(a)
    z1 = BASE_A - RASGO_FUNDO * math.cos(a)
    m = trimesh.transformations.translation_matrix((0, y1, z1)) @ inclina @ em_pe
    stl = os.path.join(AQUI, "stl")
    for n in ("frente_preto", "frente_branco_face", "frente_branco_miolo", "frente_amarelo", "frente_cinza"):
        malha = trimesh.load(os.path.join(stl, f"{n}.stl"))
        malha.apply_transform(m)
        malha.export(os.path.join(pasta, f"{n}.stl"))
    trimesh.load(os.path.join(stl, "base_preto.stl")).export(os.path.join(pasta, "base_preto.stl"))


def main():
    pasta = os.path.join(AQUI, "stl")
    os.makedirs(pasta, exist_ok=True)
    cores, arte, info = frente_solidos()
    for c, s in cores.items():
        caminho = os.path.join(pasta, f"frente_{c}.stl")
        if isinstance(s, trimesh.Trimesh):
            s.export(caminho)
            fechado = s.is_watertight
        else:
            fechado = exportar_stl(s, caminho)
        print(f"frente_{c}.stl  fechado={fechado}")
    base, perfil = base_solido()
    print("base_preto.stl  fechado=", exportar_stl(base, os.path.join(pasta, "base_preto.stl")))
    exportar_render(os.path.join(pasta, "montada_so_para_render"))
    # peça montada para o render: frente em pé no rasgo
    print(f"logo: {LOGO_LARG:.1f} x {info['alt_logo']:.1f} mm; base da logo em y = {info['y_logo_base']:.1f}; "
          f"ícone em y = {info['y_icone']:.1f}; última linha em y = {info['y_txt2']:.1f} (escondido até {ESCONDIDO})")
    for c, g in arte.items():
        area, n = some_no_bico(g)
        print(f"  {c:8s} área {g.area:7.1f} mm²; some numa linha de 0,42 mm: {area:.2f} mm² ({n} pedaços > 0,05 mm²)")
    y_cm, z_cm, tras, frente = estabilidade(info)
    print(f"centro de massa: y = {y_cm:.1f} mm (apoio de 0 a {BASE_P:.0f}), z = {z_cm:.1f} mm; "
          f"tomba para trás com {tras:.0f}° de inclinação da mesa e para frente com {frente:.0f}°")


if __name__ == "__main__":
    main()
