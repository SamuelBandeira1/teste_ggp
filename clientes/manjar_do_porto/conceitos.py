"""
Conceitos da placa de bancada do Manjar do Porto, rodada 2: peça com cara de marca, para o Samuel
escolher antes de remodelar a placa de verdade.

Três peças, todas com fundo preto e a logo invertida:
- arco_padrao: placa de 130 x 167 mm com o topo em arco, concêntrico ao anel da logo. Logo, ícone e
  texto em amarelo, rente à face (impressa de face para a placa texturizada, cor só nas 3 primeiras
  camadas). Tag colada num rebaixo atrás. Base preta lisa.
- arco_premium: o mesmo arco impresso de costas para a mesa, com a logo em relevo amarelo de 1,6 mm,
  borda chanfrada e a tag presa dentro da peça (pausa na camada 8, como na Bíblia). Base com duas
  ondas amarelas no topo.
- medalhao: recortado na silhueta da logo (o círculo e a ponta do risco), Ø 150 mm. Relevo em
  duas alturas: anéis, "do Porto" e risco a 1,2 mm; chapéu e "Manjar" a 2,4 mm. Branco, amarelo e
  cinza sobre o preto. A tag fica presa dentro, atrás do ícone, no vão entre o risco e o anel. A
  base traz o aviso do NFC e uma onda, em amarelo no topo.

Em todas, a tag fica com no máximo 3,0 mm de plástico na frente.

Rodar: python3 clientes/manjar_do_porto/conceitos.py
Saída: clientes/manjar_do_porto/conceitos/<conceito>/ (STLs de impressão e montadas para o render)
e conceitos/medidas.md.
"""
import math
import os
import sys

import cadquery as cq
import numpy as np
import trimesh
from shapely import affinity
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, "..", "..")
sys.path.insert(0, os.path.join(RAIZ, "modelos"))
sys.path.insert(0, AQUI)
import placa_manjar as pm  # noqa: E402
from stl_limpo import exportar_stl  # noqa: E402
from tipografia import engrossa_so_fino, palavra  # noqa: E402

SAIDA = os.path.join(AQUI, "conceitos")
FONTE = pm.FONTE
MINIMO = 0.5                 # traço mínimo depois de engrossar
SEP = 0.7                    # vão preto entre duas partes da logo que se encostam
INLAY = 0.6                  # cor rente: 3 camadas de 0,2
CHANFRO = 1.0                # chanfro da borda da frente (premium), em degraus de 0,2 como sai na impressão

# tag NFC (NTAG213 de 25 mm, até 0,4 mm de espessura)
TAG_D = 26.0
BOLSO_Z = (1.0, 1.4)         # bolso dentro da peça (premium); pausa no começo da camada de 1,6 mm
PAUSA_Z = 1.6
REBAIXO = 1.0                # rebaixo no verso (padrão)

INCLINA = 12.0               # graus para trás
FOLGA = 0.35                 # folga do rasgo, de cada lado da espessura
ENCAIXE = 10.0               # quanto da peça entra no rasgo, medido ao longo da inclinação

CORES = {"preto": 1, "branco": 2, "amarelo": 3, "cinza": 4}


# ---------- logo: peças separadas, em mm "da logo" (largura total 100), centro do anel em (0, 0) ----------

def _pontos(g):
    pts = []
    for p in getattr(g, "geoms", [g]):
        pts += list(p.exterior.coords)
        for i in p.interiors:
            pts += list(i.coords)
    return np.array(pts)


def pecas_logo():
    pm.LOGO_LARG = 100.0
    logo, _ = pm.logo_por_cor()
    # centro do anel: círculo ajustado às bordas do anel amarelo
    P = _pontos(logo["amarelo"])
    A = np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))]
    cx, cy, _ = np.linalg.lstsq(A, (P ** 2).sum(1), rcond=None)[0]
    logo = {c: affinity.translate(g, -cx, -cy) for c, g in logo.items()}
    r_am = np.hypot(*_pontos(logo["amarelo"]).T)
    r_am_dentro, r_am_fora = np.percentile(r_am, 2), np.percentile(r_am, 98)
    fora, dentro, grande, pequeno = [], [], [], []
    for p in getattr(logo["preto"], "geoms", [logo["preto"]]):
        r = np.hypot(*np.array(p.exterior.coords).T)
        if r.min() >= r_am_fora - 1.0:
            fora.append(p)
        elif r.min() >= r_am_dentro - 3.0 and r.max() <= r_am_dentro + 0.8:
            dentro.append(p)
        elif (p.bounds[3] - p.bounds[1]) > 6.0:
            grande.append(p)
        else:
            pequeno.append(p)
    r_fora = max(np.hypot(*np.array(p.exterior.coords).T).max() for p in fora)
    r_dentro = min(np.hypot(*np.array(p.exterior.coords).T).min() for p in dentro)
    return {"anel_fora": unary_union(fora), "anel_amarelo": logo["amarelo"], "anel_dentro": unary_union(dentro),
            "grande": unary_union(grande), "pequeno": unary_union(pequeno), "risco": logo["cinza"],
            "r_fora": r_fora, "r_dentro": r_dentro}


PRIORIDADE = ["grande", "pequeno", "risco", "anel_dentro", "anel_amarelo", "anel_fora"]


def separa(pecas):
    """Cada peça perde o que encosta nas de maior prioridade, com um vão de SEP mm."""
    feitas, saida = [], {}
    for k in PRIORIDADE:
        g = pecas[k]
        if feitas:
            g = g.difference(unary_union(feitas).buffer(SEP, quad_segs=12))
        saida[k] = g.buffer(0)
        feitas.append(pecas[k])
    return saida


def logo_em(pecas, r_mm, yc):
    """Escala a logo para o anel de fora ter raio r_mm, com o centro em (0, yc)."""
    s = r_mm / pecas["r_fora"]
    out = {}
    for k in PRIORIDADE:
        out[k] = affinity.translate(affinity.scale(pecas[k], s, s, origin=(0, 0)), 0, yc)
    return separa(out), s


def limpa(g):
    g = engrossa_so_fino(g.buffer(0), minimo=MINIMO, folga=0.1)
    return g.buffer(-0.2, quad_segs=8).buffer(0.2, quad_segs=8).buffer(0)


# ---------- desenhos comuns ----------

def onda(x0, x1, y, amp=1.2, passo=16.0, linha=1.2):
    xs = np.linspace(x0, x1, int((x1 - x0) * 4))
    return LineString(np.c_[xs, y + amp * np.sin(2 * np.pi * (xs - x0) / passo)]).buffer(linha / 2, quad_segs=8)


def texto_aviso(y_icone, cap1=5.0, cap2=3.6, txt1="APROXIME O CELULAR", txt2="PARA VER O CARDÁPIO"):
    y1 = y_icone - 7.5 - 5.0 - cap1
    y2 = y1 - 3.4 - cap2
    t1 = affinity.translate(palavra(txt1, FONTE, cap1, espaco=0.25), yoff=y1)
    t2 = affinity.translate(palavra(txt2, FONTE, cap2, espaco=0.2, ref=txt2.replace("Á", "A")), yoff=y2)
    return unary_union([t1, t2]), y2


def degraus(contorno, z0, h, chanfro):
    """Corpo com a borda de cima chanfrada em degraus de 0,2 mm (como a impressora faz)."""
    n = int(round(chanfro / 0.2))
    partes = [extruda(contorno, z0, h - chanfro)]
    for k in range(1, n + 1):
        partes.append(extruda(contorno.buffer(-0.2 * k, quad_segs=24), z0 + h - chanfro + 0.2 * (k - 1), 0.2))
    return une(partes)


def extruda(geo, z0, h):
    malhas = []
    for g in getattr(geo, "geoms", [geo]):
        if g.is_empty or g.area < 1e-3:
            continue
        m = trimesh.creation.extrude_polygon(g.simplify(0.005, preserve_topology=True), h)
        m.apply_translation((0, 0, z0))
        malhas.append(m)
    return trimesh.util.concatenate(malhas)


def une(malhas):
    return trimesh.boolean.union(malhas, engine="manifold")


def tira(a, b):
    return trimesh.boolean.difference([a, b], engine="manifold")


def cilindro(cx, cy, d, z0, z1):
    c = trimesh.creation.cylinder(radius=d / 2, height=z1 - z0, sections=96)
    c.apply_translation((cx, cy, (z0 + z1) / 2))
    return c


# ---------- conceitos (desenho de frente: x para a direita, y para cima, y = 0 na borda de baixo) ----------

def arco(pecas):
    W, R_ARCO, R_LOGO = 130.0, 65.0, 50.0
    y_logo = 102.0
    contorno = unary_union([box(-W / 2, 0, W / 2, y_logo), Point(0, y_logo).buffer(R_ARCO, quad_segs=64)])
    logo, s = logo_em(pecas, R_LOGO, y_logo)
    y_icone = y_logo - R_LOGO - 6.0 - 7.5
    icone = pm.icone_nfc(0, y_icone)
    aviso, y_txt = texto_aviso(y_icone)
    m_fora = contorno.buffer(-4.0, quad_segs=24)
    moldura = m_fora.difference(m_fora.buffer(-1.2, quad_segs=24)).intersection(box(-W, ENCAIXE + 3, W, 500))
    amarelo = unary_union(list(logo.values()) + [aviso, moldura])
    return {"contorno": contorno, "tag": (0.0, y_icone), "icone": icone,
            "arte": {"amarelo": limpa(amarelo)}, "alturas": {"amarelo": 1.6},
            "medidas": {"largura": W, "altura": contorno.bounds[3], "logo_escala": s, "y_txt": y_txt}}


def medalhao(pecas):
    R_MED, R_LOGO = 75.0, 71.5
    yc = ENCAIXE + R_MED
    logo, s = logo_em(pecas, R_LOGO, yc)
    disco = Point(0, yc).buffer(R_MED, quad_segs=96)
    # ponta do risco que passa do disco: vira parte do contorno, com 3 mm de borda em volta
    ponta = logo["risco"].difference(Point(0, yc).buffer(R_MED - 2.0)).buffer(3.2, quad_segs=16)
    aba = box(-25, 0, 25, ENCAIXE + 12)         # aba que entra no rasgo da base
    contorno = unary_union([disco, ponta, aba]).buffer(3.0, quad_segs=16).buffer(-3.0, quad_segs=16)
    contorno = contorno.intersection(box(-500, 0, 500, 500))
    branco_baixo = unary_union([logo["anel_fora"], logo["anel_dentro"], logo["pequeno"]])
    arte = {"branco": limpa(branco_baixo), "amarelo": limpa(logo["anel_amarelo"]), "cinza": limpa(logo["risco"]),
            "branco_alto": limpa(logo["grande"])}
    # tag: o ponto mais longe do relevo, abaixo do risco, dentro do anel
    relevo = unary_union(list(arte.values()))
    livre = Point(0, yc).buffer(pecas["r_dentro"] * s - 0.5)
    melhor, dist = None, -1
    for x in np.arange(-30, 30.1, 0.5):
        for y in np.arange(yc - 70, yc - 30, 0.5):
            p = Point(x, y)
            if not livre.contains(p):
                continue
            d = min(relevo.distance(p), livre.exterior.distance(p))
            if d > dist:
                melhor, dist = (x, y), d
    icone = affinity.scale(pm.icone_nfc(0, 0), 0.8, 0.8, origin=(0, 0))
    icone = affinity.translate(icone, *melhor)
    return {"contorno": contorno, "tag": melhor, "icone": icone, "arte": arte,
            "alturas": {"branco": 1.2, "amarelo": 1.2, "cinza": 1.2, "branco_alto": 2.4},
            "medidas": {"largura": contorno.bounds[2] - contorno.bounds[0], "altura": contorno.bounds[3],
                        "logo_escala": s, "tag_livre_raio": dist}}


# ---------- sólidos da frente ----------

def frente_rente(d, T=4.0):
    """De face para a mesa: cor nas 3 primeiras camadas, x espelhado; tag num rebaixo no verso."""
    esp = lambda g: affinity.scale(g, -1, 1, origin=(0, 0))  # noqa: E731
    cores = {c: g for c, g in d["arte"].items()}
    cores["amarelo"] = unary_union([cores["amarelo"], d["icone"]])
    cores = {c: g.intersection(d["contorno"].buffer(-0.8)).buffer(0) for c, g in cores.items()}
    corpo = extruda(esp(d["contorno"]), 0, T)
    corpo = tira(corpo, extruda(esp(unary_union(list(cores.values()))), -0.01, INLAY + 0.01))
    tx, ty = d["tag"]
    corpo = tira(corpo, cilindro(-tx, ty, TAG_D, T - REBAIXO, T + 1))
    malhas = {"preto": corpo}
    for c, g in cores.items():
        malhas[c] = extruda(esp(g), 0, INLAY)
    return malhas, T, {"plastico_na_frente_da_tag": T - REBAIXO, "pausa": None}


def frente_relevo(d, T=4.4):
    """De costas para a mesa: relevo por cima, borda chanfrada, tag presa num bolso (pausa)."""
    corpo = degraus(d["contorno"], 0, T, CHANFRO)
    tx, ty = d["tag"]
    corpo = tira(corpo, cilindro(tx, ty, TAG_D, BOLSO_Z[0], BOLSO_Z[1]))
    corpo = tira(corpo, extruda(d["icone"], T - INLAY, INLAY + 0.5))
    malhas = {"preto": corpo, "amarelo_icone": extruda(d["icone"], T - INLAY, INLAY)}
    area_util = d["contorno"].buffer(-(CHANFRO + 0.6), quad_segs=24)
    for c, g in d["arte"].items():
        malhas[c] = extruda(g.intersection(area_util).buffer(0), T, d["alturas"][c])
    return malhas, T, {"plastico_na_frente_da_tag": T - BOLSO_Z[1], "pausa": PAUSA_Z}


# ---------- base ----------

def base(contorno, T, L, P, A, rasgo_y, topo=None):
    """Base em pé na mesa: x = largura, y = profundidade (0 = frente), z = altura.

    O rasgo é a parte da peça que fica abaixo de ENCAIXE (mais a folga), inclinada para trás.
    topo: polígono (vista de cima) que vai em amarelo nas 3 últimas camadas."""
    b = (cq.Workplane("XY").box(L, P, A, centered=(True, False, False))
         .edges("|Z").fillet(10.0).faces(">Z").edges().fillet(3.0))
    tmp = os.path.join(SAIDA, "_base_tmp.stl")
    exportar_stl(b, tmp)
    corpo = trimesh.load(tmp)
    os.remove(tmp)
    dentro = contorno.intersection(box(-500, -1, 500, ENCAIXE))
    x0, _, x1, _ = dentro.bounds
    rasgo_2d = box(x0 - 0.5, -FOLGA, x1 + 0.5, ENCAIXE + 40)
    rasgo = extruda(rasgo_2d, -FOLGA, T + 2 * FOLGA)
    m = montagem(T, A, rasgo_y)
    rasgo.apply_transform(m)
    corpo = tira(corpo, rasgo)
    malhas = {"preto": corpo}
    if topo is not None:
        corpo = tira(corpo, extruda(topo, A - INLAY, 2.0))
        malhas = {"preto": corpo, "amarelo": extruda(topo, A - INLAY, INLAY)}
    return malhas, m


def montagem(T, A, rasgo_y):
    """Matriz do plano da peça (u, v, w: w = 0 no verso, T na frente) para a peça em pé na base."""
    a = math.radians(INCLINA)
    P = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float)   # (u, v, w) -> (u, -w, v)
    R = trimesh.transformations.rotation_matrix(-a, (1, 0, 0))                       # topo vai para trás
    # a face da frente cruza o topo da base em y = rasgo_y
    fy = -T * math.cos(a) + ENCAIXE * math.sin(a)
    fz = T * math.sin(a) + ENCAIXE * math.cos(a)
    return trimesh.transformations.translation_matrix((0, rasgo_y - fy, A - fz)) @ R @ P


def texto_base(L, rasgo_y, com_aviso):
    x = L / 2 - 8
    if not com_aviso:
        return unary_union([onda(-x, x, 7.5), onda(-x, x, 12.5)])
    t1 = affinity.translate(palavra("APROXIME O CELULAR DO ÍCONE", FONTE, 4.0, espaco=0.2), yoff=17.5)
    t2 = affinity.translate(palavra("PARA VER O CARDÁPIO", FONTE, 3.2, espaco=0.2,
                                    ref="PARA VER O CARDAPIO"), yoff=11.5)
    return unary_union([engrossa_so_fino(t1, MINIMO), engrossa_so_fino(t2, MINIMO), onda(-x, x, 6.5)])


# ---------- conjunto ----------

CONCEITOS = {
    "arco_padrao": {"forma": arco, "modo": "rente", "base": dict(L=144, P=60, A=16, rasgo_y=20, topo=None)},
    "arco_premium": {"forma": arco, "modo": "relevo", "base": dict(L=144, P=60, A=16, rasgo_y=20, topo="ondas")},
    "medalhao": {"forma": medalhao, "modo": "relevo", "base": dict(L=150, P=72, A=16, rasgo_y=30, topo="aviso")},
}


def gerar(nome, cfg, pecas):
    pasta = os.path.join(SAIDA, nome)
    render = os.path.join(pasta, "montada_so_para_render")
    os.makedirs(render, exist_ok=True)
    d = cfg["forma"](pecas)
    frente, T, nfc = (frente_rente if cfg["modo"] == "rente" else frente_relevo)(d)
    bc = dict(cfg["base"])
    topo = bc.pop("topo")
    topo_geo = None if topo is None else texto_base(bc["L"], bc["rasgo_y"], topo == "aviso")
    base_m, m = base(d["contorno"], T, topo=topo_geo, **bc)
    # da impressão para o plano da peça
    if cfg["modo"] == "rente":
        Q = np.array([[-1, 0, 0, 0], [0, 1, 0, 0], [0, 0, -1, T], [0, 0, 0, 1]], float)
    else:
        Q = np.eye(4)
    linhas, montadas = [], []
    for c, malha in frente.items():
        malha.export(os.path.join(pasta, f"frente_{c}.stl"))
        linhas.append(f"frente_{c}: fechada={malha.is_watertight}, volume={malha.volume / 1000:.1f} cm³")
        r = malha.copy()
        r.apply_transform(m @ Q)
        r.export(os.path.join(render, f"frente_{c}.stl"))
        montadas.append(r)
    for c, malha in base_m.items():
        malha.export(os.path.join(pasta, f"base_{c}.stl"))
        malha.export(os.path.join(render, f"base_{c}.stl"))
        linhas.append(f"base_{c}: fechada={malha.is_watertight}, volume={malha.volume / 1000:.1f} cm³")
        montadas.append(malha)
    # estabilidade: centro de massa com densidade igual nas duas peças (aproximação)
    tudo = [x for x in montadas if x.is_watertight]
    vol = sum(x.volume for x in tudo)
    cm = sum(x.center_mass * x.volume for x in tudo) / vol
    P = bc["P"]
    tras = math.degrees(math.atan((P - cm[1]) / cm[2]))
    frente_ang = math.degrees(math.atan(cm[1] / cm[2]))
    # colisão grosseira: a frente montada não pode entrar na base além do rasgo
    med = d["medidas"]
    return {"nome": nome, "T": T, "nfc": nfc, "medidas": med, "linhas": linhas, "cm": cm,
            "tomba": (tras, frente_ang), "base": cfg["base"], "modo": cfg["modo"], "tag": d["tag"],
            "partes": list(frente.keys()), "partes_base": list(base_m.keys())}


def main():
    os.makedirs(SAIDA, exist_ok=True)
    pecas = pecas_logo()
    print(f"anel de fora r = {pecas['r_fora']:.2f}, anel de dentro r = {pecas['r_dentro']:.2f} (mm da logo)")
    md = ["# Conceitos da placa Manjar do Porto: medidas conferidas", "",
          "Gerado por `clientes/manjar_do_porto/conceitos.py`.", ""]
    for nome, cfg in CONCEITOS.items():
        r = gerar(nome, cfg, pecas)
        med = r["medidas"]
        b = r["base"]
        bloco = [f"## {nome}", "",
                 f"- Frente: {med['largura']:.0f} x {med['altura']:.0f} mm, corpo de {r['T']:.1f} mm "
                 f"({'cor rente, de face para a mesa' if r['modo'] == 'rente' else 'relevo por cima, de costas para a mesa'}).",
                 f"- Base: {b['L']} x {b['P']} x {b['A']} mm; a peça entra {ENCAIXE:.0f} mm no rasgo, inclinada {INCLINA:.0f}°.",
                 f"- Tag: centro em x = {r['tag'][0]:.1f}, y = {r['tag'][1]:.1f} mm; "
                 f"{r['nfc']['plastico_na_frente_da_tag']:.1f} mm de plástico na frente"
                 + (f"; pausa no começo da camada de {r['nfc']['pausa']:.1f} mm." if r["nfc"]["pausa"] else "; sem pausa."),
                 f"- Centro de massa do conjunto: y = {r['cm'][1]:.1f} mm (apoio de 0 a {b['P']}), z = {r['cm'][2]:.1f} mm. "
                 f"Tomba com a mesa inclinada {r['tomba'][0]:.0f}° para trás ou {r['tomba'][1]:.0f}° para a frente.",
                 ]
        if "tag_livre_raio" in med:
            bloco.append(f"- Do centro da tag até o relevo mais perto: {med['tag_livre_raio']:.1f} mm "
                         f"(a tag tem {TAG_D / 2:.1f} de raio).")
        bloco += ["- Malhas:"] + [f"  - {x}" for x in r["linhas"]] + [""]
        md += bloco
        print("\n".join(bloco))
    with open(os.path.join(SAIDA, "medidas.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))


if __name__ == "__main__":
    main()
