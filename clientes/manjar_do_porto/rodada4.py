"""
Placa do Manjar do Porto, rodada 4: dois conceitos que partem do leme da rodada 3 e levam a peça mais longe.

- ancora: o leme ganha a cena do porto. Âncora pendurada numa corda embaixo da faixa "CARDÁPIO",
  mar em azul (quarta cor do AMS) com crista de onda branca. Mais alta: a âncora precisa de espaço.
- leme_gira: o leme vira uma peça separada, atrás do emblema, presa num cubo. Gira na mão.
  A frente fica com o emblema, a faixa e as ondas; o leme não encosta na base em nenhuma posição
  (conferido girando de 3 em 3 graus).

Os dois usam um pedestal com o degrau de cima mais alto e uma plaqueta "MANJAR DO PORTO" colada num
rebaixo da frente desse degrau, como a placa de nome dos troféus.

As camadas da frente são as da rodada 3 (trofeus.py): contorno 0 a 2 mm, corpo preto 2 a 4 mm com o
bolso da tag de 3,4 a 3,8 mm, relevo até 5,2 e o mais alto até 6,4.

Rodar: python3 clientes/manjar_do_porto/rodada4.py
"""
import math
import os
import sys

import cadquery as cq
import numpy as np
import trimesh
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import conceitos as cc  # noqa: E402
import placa_manjar as pm  # noqa: E402
import trofeus as tf  # noqa: E402
from stl_limpo import exportar_stl  # noqa: E402

SAIDA = os.path.join(AQUI, "rodada4")
Z1, Z2, Z3 = tf.Z1, tf.Z2, tf.Z3
H3, H4 = tf.H3, tf.H4
T = tf.T
SEP = tf.SEP
ENCAIXE = cc.ENCAIXE

# pedestal: degrau de cima mais alto para caber a plaqueta de nome
PED = dict(L=184, P=86, h1=15, L2=150, P2=62, h2=20, ch2=3)
PLAQ = dict(w=124, h=13, ponta=6, base=1.6, letra=0.8, rebaixo=0.6)

# leme que gira
LEME_ESP = 4.0          # espessura do leme
FOLGA_GIRO = 0.3        # vão de cada lado do leme (frente e aba do cubo)
FURO_LEME = 18.0        # raio do furo do leme
FOLGA_EIXO = 0.4        # o eixo do cubo tem FURO_LEME - FOLGA_EIXO de raio
ABA_CUBO = (26.0, 2.5)  # raio e espessura da aba atrás do leme
PINO = (5.0, 1.4)       # pino do cubo que entra no verso da frente (raio, altura); furo com +0,2 no raio


# ---------- desenhos ----------

def leme2(cx, cy, r_aro, n=8, giro=22.5, cabo=12.0, cubo=None):
    """Leme com os pinos mais curtos que o da rodada 3 (a peça já está no limite da mesa)."""
    aro = Point(cx, cy).buffer(r_aro + 5).difference(Point(cx, cy).buffer(r_aro - 4))
    pecas = [aro]
    r_in = 30 if cubo is None else cubo[0] + 2
    for k in range(n):
        a = math.radians(giro + 360 * k / n)
        u = (math.cos(a), math.sin(a))
        raio = LineString([(cx + r_in * u[0], cy + r_in * u[1]),
                           (cx + (r_aro + 10) * u[0], cy + (r_aro + 10) * u[1])]).buffer(3.6)
        punho = unary_union([Point(cx + (r_aro + 10) * u[0], cy + (r_aro + 10) * u[1]).buffer(3.4),
                             Point(cx + (r_aro + 10 + cabo) * u[0], cy + (r_aro + 10 + cabo) * u[1]).buffer(5.2)]).convex_hull
        pecas += [raio, punho]
    if cubo is not None:                      # miolo com furo para o eixo
        r_furo, r_cubo = cubo
        pecas.append(Point(cx, cy).buffer(r_cubo))
        return unary_union(pecas).difference(Point(cx, cy).buffer(r_furo, quad_segs=48))
    return unary_union(pecas)


def ancora(cx, y_argola, alt=46.0):
    """Âncora com argola em cima, cepo, haste e braços curvos com unhas. alt = da argola às unhas de baixo."""
    argola = Point(0, 0).buffer(6.0).difference(Point(0, 0).buffer(3.0))
    haste = box(-3.2, -40, 3.2, -5.2)
    cepo = unary_union([box(-15, -13.5, 15, -8.5), Point(-15, -11).buffer(3.4), Point(15, -11).buffer(3.4)])
    arco = Point(0, -16).buffer(27, quad_segs=48).difference(Point(0, -16).buffer(21, quad_segs=48))
    arco = arco.intersection(box(-40, -60, 40, -26))
    unhas = []
    for s in (1, -1):
        unhas.append(Polygon([(s * 17.5, -29), (s * 30.5, -31), (s * 27, -18)]))
    ponta = Polygon([(-4.5, -40), (4.5, -40), (0, -45.5)])
    g = unary_union([argola, haste, cepo, arco, ponta] + unhas)
    return affinity.translate(affinity.scale(g, alt / 46, alt / 46, origin=(0, 0)), cx, y_argola)


def corda(pontos, passo=5.6, comp=7.0, larg=3.9):
    """Corda torcida: gomos ovais inclinados ao longo de uma linha, com vão preto entre eles."""
    ln = LineString(pontos)
    gomos = []
    d = passo / 2
    while d < ln.length - passo / 2:
        p, q = ln.interpolate(d), ln.interpolate(d + 0.5)
        ang = math.degrees(math.atan2(q.y - p.y, q.x - p.x))
        g = affinity.scale(Point(0, 0).buffer(1, quad_segs=16), comp / 2, larg / 2)
        gomos.append(affinity.translate(affinity.rotate(g, ang + 38, origin=(0, 0)), p.x, p.y))
        d += passo
    return gomos, ln.buffer(larg / 2 + 0.6)


def mar(x0, x1, y0, y_top, amp=2.6, passo=34.0):
    xs = np.linspace(x0, x1, 300)
    topo = [(x, y_top + amp * math.sin(2 * math.pi * (x - x0) / passo)) for x in xs]
    return Polygon([(x0, y0)] + topo + [(x1, y0)]).buffer(3.0).buffer(-3.0)


# ---------- composição ----------

def montar4(sil, disco, placa, eixo, det, alto, enfeites, moldura, cor_borda, icone_x, txt_cx):
    """Como trofeus.montar, mas com enfeites de qualquer cor: lista (nome, cor, geometria, altura, recua_do_emblema)."""
    yb = eixo(0)
    t1 = tf.curvar(affinity.translate(tf.texto("CARDÁPIO", 11.0, 0.6), txt_cx, yb - 3.0), eixo, txt_cx)
    t2 = tf.curvar(affinity.translate(tf.texto("APROXIME O CELULAR", 3.6, 0.25), txt_cx, yb - 11.5), eixo, txt_cx)
    yi = eixo(icone_x)
    icone = affinity.translate(affinity.scale(pm.icone_nfc(0, 0), 1.15, 1.15, origin=(0, 0)), icone_x, yi)
    na_frente = placa.buffer(1.2)
    qs = list(getattr(alto["branco"], "geoms", [alto["branco"]]))
    topo = max(qs, key=lambda q: q.centroid.y)
    cheio = unary_union([Polygon(q.exterior) for q in qs] + [topo.convex_hull])
    det = {c: g.difference(cheio.buffer(SEP)) for c, g in det.items()}
    camadas = [
        ("texto_alto", "branco", t1, H4),
        ("logo_alto", "branco", alto["branco"].difference(na_frente), H4),
        ("texto", "branco", unary_union([t2, icone]), H3),
        ("moldura", "amarelo", moldura, H3),
        ("logo_branco", "branco", det["branco"].difference(na_frente), H3),
        ("logo_amarelo", "amarelo", det["amarelo"].difference(na_frente), H3),
    ]
    fora = unary_union([disco.buffer(1.4), na_frente])
    for nome, cor, g, h, recua in enfeites:
        camadas.append((nome, cor, g.difference(fora) if recua else g, h))
    piso = box(-500, ENCAIXE + 1.5, 500, 1000)          # nada de relevo no trecho que entra no rasgo
    feitas, saida = [], []
    for nome, cor, g, h in camadas:
        g = g.intersection(sil.buffer(-1.2)).intersection(piso).buffer(0)
        if feitas:
            g = g.difference(unary_union(feitas).buffer(SEP, quad_segs=8))
        g = cc.limpa(g)
        if not g.is_empty:
            saida.append((nome, cor, g, h))
            feitas.append(g)
    borda = sil.buffer(tf.BORDA, quad_segs=24).intersection(box(-500, 0, 500, 1000))
    return {"sil": sil, "borda": borda, "cor_borda": cor_borda, "camadas": saida, "tag": (icone_x, yi), "icone": icone}


def ancora_conceito(pecas):
    R, yc = 58.0, 146.0
    disco, det, alto, _ = tf.emblema(pecas, R, yc)
    roda = leme2(0, yc, R + 10, cabo=12)
    frente, caudas, eixo = tf.faixa(yc - 62, 156, 32, 12, 14)
    y_arg = eixo(0) - 16 - 7.0
    anc = ancora(0, y_arg, 46)
    # corda: passa por dentro da argola, segue por baixo da faixa e as pontas caem soltas
    k = 0.0017
    y0c = y_arg - 3.0
    xs = np.linspace(0, 94, 80)
    lado = [(x, y0c + k * x * x) for x in xs]
    xe, ye = lado[-1]
    queda = [(xe + 2.5 * math.sin(t), ye - 16 * t / math.pi) for t in np.linspace(0.1, math.pi, 14)]
    meia = lado + queda
    pts = [(-x, y) for x, y in meia[::-1]] + meia[1:]
    gomos, corda_sil = corda(pts)
    agua = mar(-92, 92, ENCAIXE + 3.0, 33.0)
    cristas = unary_union([cc.onda(-74, 74, 25.0, amp=2.0, passo=24, linha=2.4),
                           cc.onda(-58, 58, 17.5, amp=1.6, passo=20, linha=2.2)])
    aba = box(-35, 0, 35, ENCAIXE + 6)
    sil = unary_union([disco, roda, frente, caudas, corda_sil, anc.buffer(2.0), agua, aba]).buffer(1.0).buffer(-1.0)
    enfeites = [
        ("ancora", "amarelo", anc, H4, True),
        ("corda", "branco", unary_union(gomos), H3, True),
        ("leme", "amarelo", roda.buffer(-1.6, join_style=1), H3, True),
        ("caudas", "amarelo", caudas.buffer(-1.6, join_style=1), H3, True),
        ("cristas", "branco", cristas, H3, False),
        ("mar", "azul", agua, H3, False),
    ]
    d = montar4(sil, disco, frente, eixo, det, alto, enfeites, tf.contorno_interno(frente, 2.0, 3.6),
                cor_borda="branco", icone_x=-54, txt_cx=12)
    return d


def leme_gira_conceito(pecas):
    R, yc = 62.0, 119.0
    disco, det, alto, _ = tf.emblema(pecas, R, yc)
    frente, caudas, eixo = tf.faixa(yc - 66, 162, 34, 12, 15)
    ondas = unary_union([cc.onda(-84, 84, yc - 98 + 6 * i, amp=2.6, passo=22, linha=3.2) for i in range(2)])
    aba = box(-35, 0, 35, yc - 90)
    sil = unary_union([disco, frente, caudas, ondas.buffer(2.0), aba]).buffer(1.0).buffer(-1.0)
    enfeites = [("caudas", "amarelo", caudas.buffer(-1.6, join_style=1), H3, True),
                ("ondas", "amarelo", ondas, H3, False)]
    d = montar4(sil, disco, frente, eixo, det, alto, enfeites, tf.contorno_interno(frente, 2.0, 3.6),
                cor_borda="branco", icone_x=-56, txt_cx=12)
    d["leme"] = leme2(0, yc, R + 12, cabo=12, cubo=(FURO_LEME, 26.0))
    d["centro"] = (0.0, yc)
    return d


# ---------- sólidos ----------

def frente(d):
    malhas, plast = tf.frente(d)
    if "leme" in d:                                       # furo do pino do cubo no verso
        cx, cy = d["centro"]
        k = f"contorno_{d['cor_borda']}"
        malhas[k] = cc.tira(malhas[k], cc.cilindro(cx, cy, 2 * (PINO[0] + 0.2), -1, PINO[1] + 0.2))
    return malhas, plast


def pecas_giro(d):
    """Leme (w negativo, atrás da frente) e cubo, no plano da peça."""
    cx, cy = d["centro"]
    w0 = -FOLGA_GIRO - LEME_ESP
    leme = cc.extruda(d["leme"], w0, LEME_ESP)
    r_eixo = FURO_LEME - FOLGA_EIXO
    w_aba = w0 - FOLGA_GIRO - ABA_CUBO[1]
    cubo = cc.une([cc.cilindro(cx, cy, 2 * ABA_CUBO[0], w_aba, w_aba + ABA_CUBO[1]),
                   cc.cilindro(cx, cy, 2 * r_eixo, w_aba + ABA_CUBO[1] - 0.01, 0.0),
                   cc.cilindro(cx, cy, 2 * PINO[0], -0.01, PINO[1])])
    return leme, cubo


def pedestal4():
    L, P, h1, L2, P2, h2, ch2 = (PED[k] for k in ("L", "P", "h1", "L2", "P2", "h2", "ch2"))
    d1 = (cq.Workplane("XY").box(L, P, h1, centered=(True, True, False))
          .edges("|Z").fillet(6).faces(">Z").edges().chamfer(5))
    d2 = (cq.Workplane("XY").workplane(offset=h1).box(L2, P2, h2, centered=(True, True, False))
          .edges("|Z").fillet(5).faces(">Z").edges().chamfer(ch2))
    os.makedirs(SAIDA, exist_ok=True)
    tmp = os.path.join(SAIDA, "_ped.stl")
    exportar_stl(d1.union(d2), tmp)
    corpo = trimesh.load(tmp)
    os.remove(tmp)
    corpo.apply_translation((0, P / 2, 0))
    return corpo, h1 + h2, P


def plaqueta():
    """Plaqueta de nome, impressa de face para cima: preto até 1,6 mm, letras e friso em amarelo por cima."""
    w, h, pt = PLAQ["w"], PLAQ["h"], PLAQ["ponta"]
    forma = tf.placa_chanfrada(0, 0, w, h, pt)
    nome = tf.texto("MANJAR DO PORTO", 6.2, 0.9)
    x0, y0, x1, y1 = nome.bounds
    nome = affinity.translate(nome, -(x0 + x1) / 2, -(y0 + y1) / 2)
    friso = tf.contorno_interno(forma, 1.0, 2.0)
    top = cc.limpa(unary_union([nome, friso]))
    top = unary_union([q.buffer(0.01).buffer(-0.01) for q in getattr(top, "geoms", [top])])  # fecha a malha de uma letra
    return {"preto": cc.extruda(forma, 0, PLAQ["base"]),
            "amarelo": cc.extruda(top, PLAQ["base"], PLAQ["letra"])}, forma


def montar_pedestal4(sil, cor_filete):
    corpo, A, P = pedestal4()
    rasgo_y = P / 2 - 4
    dentro = sil.intersection(box(-500, -1, 500, ENCAIXE))
    x0, _, x1, _ = dentro.bounds
    rasgo = cc.extruda(box(x0 - 0.5, -cc.FOLGA, x1 + 0.5, ENCAIXE + 60), -cc.FOLGA, T + 2 * cc.FOLGA)
    m = cc.montagem(T, A, rasgo_y)
    rasgo.apply_transform(m)
    corpo = cc.tira(corpo, rasgo)
    # rebaixo da plaqueta na frente do degrau de cima
    plaq, forma = plaqueta()
    y_face = (P - PED["P2"]) / 2
    zc = PED["h1"] + (PED["h2"] - PED["ch2"]) / 2
    mp = np.array([[1, 0, 0, 0], [0, 0, -1, y_face + PLAQ["rebaixo"]], [0, 1, 0, zc], [0, 0, 0, 1]], float)
    reb = cc.extruda(forma.buffer(0.2, join_style=2), 0, PLAQ["rebaixo"] + 1)
    reb.apply_transform(mp)                               # mesma posição da plaqueta: some 0,6 mm no degrau
    corpo = cc.tira(corpo, reb)
    fil = 1.6
    faixas = [cc.extruda(box(-300, -300, 300, 300), 0, fil), cc.extruda(box(-300, -300, 300, 300), PED["h1"], fil)]
    filetes = trimesh.boolean.intersection([corpo, cc.une(faixas)], engine="manifold")
    preto = cc.tira(corpo, cc.une(faixas))
    return {"preto": preto, cor_filete: filetes}, plaq, mp, m, A, P


CONCEITOS = {"ancora": ancora_conceito, "leme_gira": leme_gira_conceito}


def checar_giro(leme_plano, m, base, cx, cy):
    """Gira o leme de 0 a 45 graus (o desenho se repete a cada 45) e mede o que entra na base."""
    pior = 0.0
    for ang in range(0, 46, 3):
        r = leme_plano.copy()
        r.apply_transform(trimesh.transformations.rotation_matrix(math.radians(ang), (0, 0, 1), (cx, cy, 0)))
        r.apply_transform(m)
        v = trimesh.boolean.intersection([r, base], engine="manifold")
        pior = max(pior, 0.0 if v.is_empty else v.volume)
    # folga mínima: o ponto mais baixo do leme acima do topo do degrau de cima, girando
    folga = []
    for ang in range(0, 46, 3):
        r = leme_plano.copy()
        r.apply_transform(trimesh.transformations.rotation_matrix(math.radians(ang), (0, 0, 1), (cx, cy, 0)))
        r.apply_transform(m)
        folga.append(r.bounds[0][2])
    return pior, min(folga)


def gerar(nome, fn, pecas):
    pasta = os.path.join(SAIDA, nome)
    render = os.path.join(pasta, "montada_so_para_render")
    os.makedirs(render, exist_ok=True)
    for p in (pasta, render):
        for f in os.listdir(p):
            if f.endswith(".stl"):
                os.remove(os.path.join(p, f))
    d = fn(pecas)
    malhas, frente_tag = frente(d)
    ped, plaq, mp, m, A, P = montar_pedestal4(d["sil"], "amarelo")
    linhas, todas, extra = [], [], {}
    for n, malha in malhas.items():
        malha.export(os.path.join(pasta, f"frente_{n}.stl"))
        r = malha.copy()
        r.apply_transform(m)
        r.export(os.path.join(render, f"frente_{n}.stl"))
        todas.append(r)
        linhas.append(f"frente_{n}: fechada={malha.is_watertight}, {malha.volume / 1000:.1f} cm³")
    for c, malha in ped.items():
        malha.export(os.path.join(pasta, f"base_{c}.stl"))
        malha.export(os.path.join(render, f"base_{c}.stl"))
        todas.append(malha)
        linhas.append(f"base_{c}: fechada={malha.is_watertight}, {malha.volume / 1000:.1f} cm³")
    for c, malha in plaq.items():
        malha.export(os.path.join(pasta, f"plaqueta_{c}.stl"))
        r = malha.copy()
        r.apply_transform(mp)
        r.export(os.path.join(render, f"plaqueta_{c}.stl"))
        todas.append(r)
        linhas.append(f"plaqueta_{c}: fechada={malha.is_watertight}, {malha.volume / 1000:.1f} cm³")
    if "leme" in d:
        leme, cubo = pecas_giro(d)
        cx, cy = d["centro"]
        for n, malha in (("leme_amarelo", leme), ("cubo_preto", cubo)):
            # para imprimir: deitado com a face de baixo em z = 0
            imp = malha.copy()
            imp.apply_translation((0, 0, -imp.bounds[0][2]))
            imp.export(os.path.join(pasta, f"{n.split('_')[0]}_{n.split('_')[1]}.stl"))
            r = malha.copy()
            r.apply_transform(m)
            r.export(os.path.join(render, f"{n}.stl"))
            todas.append(r)
            linhas.append(f"{n}: fechada={malha.is_watertight}, {malha.volume / 1000:.1f} cm³")
            # vista explodida: cada peça afastada para trás
            ex = malha.copy()
            ex.apply_translation((0, 0, -40 if n.startswith("leme") else -80))
            ex.apply_transform(m)
            extra[n] = ex
        base_toda = cc.une(list(ped.values()))
        pior, zmin = checar_giro(leme, m, base_toda, cx, cy)
        extra_info = {"giro_vol": pior, "giro_zmin": zmin, "topo_base": A}
        exp = os.path.join(pasta, "explodida_so_para_render")
        os.makedirs(exp, exist_ok=True)
        for f in os.listdir(exp):
            os.remove(os.path.join(exp, f))
        for n, malha in extra.items():
            malha.export(os.path.join(exp, f"{n}.stl"))
        for f in os.listdir(render):
            if not (f.startswith("leme") or f.startswith("cubo")):
                trimesh.load(os.path.join(render, f)).export(os.path.join(exp, f))
    else:
        extra_info = {}
    vol = sum(x.volume for x in todas)
    cm = sum(x.center_mass * x.volume for x in todas) / vol
    b = np.vstack([x.bounds for x in todas])
    x0, y0, x1, y1 = d["borda"].bounds
    if "leme" in d:
        lx0, ly0, lx1, ly1 = d["leme"].bounds
        x0, y0, x1, y1 = min(x0, lx0), min(y0, ly0), max(x1, lx1), max(y1, ly1)
    info = {"frente_mm": (x1 - x0, y1 - y0), "altura_total": b[:, 2].max(), "tag": d["tag"],
            "plastico_tag": frente_tag, "cm": cm, "P": P,
            "tomba": (math.degrees(math.atan((P - cm[1]) / cm[2])), math.degrees(math.atan(cm[1] / cm[2]))),
            **extra_info}
    perdas = []
    for nome_c, cor, g, h in d["camadas"]:
        a, k = pm.some_no_bico(g)
        perdas.append(f"{nome_c} ({cor}): some {a:.2f} mm² numa linha de 0,42 mm ({k} pedaços > 0,05 mm²)")
    return info, linhas, perdas


def main():
    os.makedirs(SAIDA, exist_ok=True)
    pecas = cc.pecas_logo()
    md = ["# Rodada 4: medidas conferidas", "", "Gerado por `clientes/manjar_do_porto/rodada4.py`.", ""]
    for nome, fn in CONCEITOS.items():
        info, linhas, perdas = gerar(nome, fn, pecas)
        w, h = info["frente_mm"]
        bloco = [f"## {nome}", "",
                 f"- Frente: {w:.0f} x {h:.0f} mm (com o contorno); de pé no pedestal, {info['altura_total']:.0f} mm de altura.",
                 f"- Tag: centro em x = {info['tag'][0]:.1f}, y = {info['tag'][1]:.1f} mm; bolso de {tf.BOLSO[0]} a "
                 f"{tf.BOLSO[1]} mm, pausa no começo da camada de {tf.PAUSA:.1f} mm; plástico na frente da tag: até "
                 f"{info['plastico_tag']:.1f} mm.",
                 f"- Centro de massa: y = {info['cm'][1]:.1f} (apoio de 0 a {info['P']}), z = {info['cm'][2]:.1f} mm. "
                 f"Tomba com a mesa inclinada {info['tomba'][0]:.0f}° para trás ou {info['tomba'][1]:.0f}° para a frente."]
        if "giro_vol" in info:
            bloco.append(f"- Leme girando de 0 a 45° de 3 em 3: volume que entra na base = {info['giro_vol']:.3f} mm³; "
                         f"ponto mais baixo do leme a {info['giro_zmin']:.1f} mm do chão (topo da base a {info['topo_base']:.0f} mm).")
        bloco += ["- Traços finos:"] + [f"  - {p}" for p in perdas] + ["- Malhas:"] + [f"  - {x}" for x in linhas] + [""]
        md += bloco
        print("\n".join(bloco), flush=True)
    with open(os.path.join(SAIDA, "medidas.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))


if __name__ == "__main__":
    main()
