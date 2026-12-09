"""
Texto pronto para impressão multicolor: letras viram polígonos (shapely), ganham espaço entre
si e são engrossadas por igual (dilatação), para que nenhum traço fique mais fino que a linha
do bico. Depois voltam para o CadQuery como sólidos.

Por que engrossar: a Cinzel tem serifas e traços finos de 0,2 a 0,3 mm no tamanho do chaveiro.
O fatiador não desenha isso bem na primeira camada. Engrossar 0,1 mm de cada lado deixa tudo
acima de 0,45 mm sem mudar o desenho das letras.
"""
import cadquery as cq
from shapely import affinity
from shapely.geometry import Polygon
from shapely.ops import unary_union


def _poligono_da_face(solido):
    tris = []
    for face in solido.faces(">Z").vals():
        verts, idx = face.tessellate(0.002, 0.05)
        for a, b, c in idx:
            p = Polygon([(verts[a].x, verts[a].y), (verts[b].x, verts[b].y), (verts[c].x, verts[c].y)])
            if p.area > 1e-9:
                tris.append(p.buffer(1e-6))
    return unary_union(tris).buffer(-1e-6)


def _tamanho_para_cap(fonte, cap, ref):
    sonda = cq.Workplane("XY").text(ref, 10.0, 1.0, fontPath=fonte, halign="left", valign="bottom")
    bb = sonda.val().BoundingBox()
    return 10.0 * cap / (bb.ymax - bb.ymin)


def engrossa_so_fino(geom, minimo=0.46, folga=0.11):
    """Engrossa só o que é mais fino que `minimo` (serifas, traço fino do A); o resto fica igual.

    Acha as partes que somem numa abertura com linha de `minimo` mm, cresce essas partes `folga`
    mm e junta com o desenho original, sem deixar sair do contorno engrossado."""
    r = minimo / 2
    aberto = geom.buffer(-r, quad_segs=16).buffer(r, quad_segs=16)
    fino = geom.difference(aberto)
    if fino.is_empty:
        return geom
    reforco = fino.buffer(folga, quad_segs=12).intersection(geom.buffer(folga, quad_segs=12))
    return unary_union([geom, reforco])


def palavra(txt, fonte, cap, espaco=0.0, engrossa=0.0, ref=None, so_fino=False):
    """Polígono da palavra com linha de base em y = 0 e centro do desenho (sem acento) em x = 0.

    espaco: mm a mais entre letras vizinhas; engrossa: mm somados em cada lado do traço."""
    ref = ref or txt.replace("Í", "I").replace("Á", "A").replace("É", "E")
    tam = _tamanho_para_cap(fonte, cap, ref)
    solido = cq.Workplane("XY").text(txt, tam, 1.0, fontPath=fonte, halign="left", valign="bottom")
    geom = _poligono_da_face(solido)
    pecas = sorted(getattr(geom, "geoms", [geom]), key=lambda g: g.bounds[0])
    # agrupa as peças por letra: peça cujo centro cai dentro da faixa x de uma letra maior
    # (acento, pingo) acompanha essa letra
    grandes = [p for p in pecas if (p.bounds[3] - p.bounds[1]) > cap * 0.5]
    grandes.sort(key=lambda g: g.bounds[0])
    deslocadas = []
    for p in pecas:
        cxp = p.centroid.x
        if p in grandes:
            i = grandes.index(p)
        else:
            i = min(range(len(grandes)), key=lambda k: abs(grandes[k].centroid.x - cxp))
        deslocadas.append(affinity.translate(p, xoff=i * espaco))
    geom = unary_union(deslocadas)
    if engrossa > 0 and so_fino:
        geom = engrossa_so_fino(geom, folga=engrossa)
    elif engrossa > 0:
        geom = geom.buffer(engrossa, quad_segs=12, join_style="round")
    # centraliza pelo desenho sem acento (as letras grandes)
    corpo = unary_union([affinity.translate(g, xoff=grandes.index(g) * espaco) for g in grandes])
    if engrossa > 0 and not so_fino:
        corpo = corpo.buffer(engrossa, quad_segs=12)
    x0, y0, x1, y1 = corpo.bounds
    return affinity.translate(geom, xoff=-(x0 + x1) / 2, yoff=-y0)


def solido_de_poligono(geom, z0, h, simplifica=0.004):
    """Extruda polígonos shapely (com furos) entre z0 e z0 + h."""
    resultado = None
    for g in getattr(geom, "geoms", [geom]):
        if g.is_empty or g.area < 1e-4:
            continue
        g = g.simplify(simplifica, preserve_topology=True)
        ext = list(g.exterior.coords)[:-1]
        s = cq.Workplane("XY").workplane(offset=z0).polyline(ext).close().extrude(h)
        for anel in g.interiors:
            furo = list(anel.coords)[:-1]
            s = s.cut(cq.Workplane("XY").workplane(offset=z0 - 0.1).polyline(furo).close().extrude(h + 0.2),
                      clean=False)
        resultado = s if resultado is None else resultado.union(s, clean=False)
    return resultado
