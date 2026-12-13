"""
Placa do Manjar do Porto, rodada 3: peças de pé com cara de troféu, na linha das peças do grupo do
Samuel (emblema recortado, contorno de cor em volta de tudo, elementos saindo da forma, placa de texto
com pontas, pedestal em degraus com filete de cor).

Dois conceitos, os dois com a logo invertida sobre preto:
- louro: ramos de louro (folha de cozinha) dos dois lados do anel, garfo e colher cruzados atrás,
  o chapéu do chef saindo por cima do anel e uma placa "CARDÁPIO" com pontas chanfradas.
  Contorno e detalhes em amarelo.
- leme: leme de barco atrás do anel, com os pinos saindo em raio, faixa "CARDÁPIO" com as pontas
  dobradas e ondas embaixo. Contorno branco, leme amarelo.

Camadas da frente (impressa de costas para a mesa, relevo por cima, troca de cor por faixa de altura):
- 0 a 2,0 mm: contorno (a silhueta com 2,5 mm a mais), numa cor só;
- 2,0 a 4,0 mm: corpo preto, com o bolso da tag de 3,4 a 3,8 mm (pausa no começo da camada de 4,0 mm);
- 4,0 a 5,2 mm: detalhes (anéis, louro, leme, molduras, texto pequeno);
- 4,0 a 6,4 mm: o que fica mais alto ("Manjar", chapéu, "CARDÁPIO").
A tag fica atrás do ícone do celular: no máximo 0,2 mm de preto e 1,2 mm de ícone na frente dela.

Pedestal separado, preto, em dois degraus chanfrados, com um filete de cor na base de cada degrau.
O filete é uma fatia inteira da peça, então custa só duas trocas de cor cada.

Rodar: python3 clientes/manjar_do_porto/trofeus.py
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
from stl_limpo import exportar_stl  # noqa: E402
from tipografia import engrossa_so_fino, palavra  # noqa: E402

SAIDA = os.path.join(AQUI, "trofeus")
FONTE = pm.FONTE
Z1, Z2, Z3, Z4 = 0.0, 2.0, 4.0, 5.2     # contorno, corpo, detalhe, alto
H3, H4 = 1.2, 2.4                       # altura do detalhe e do alto, a partir de Z3
BORDA = 2.5                             # largura do contorno de cor em volta da silhueta
BOLSO = (3.4, 3.8)
PAUSA = 4.0
T = Z3                                  # espessura que entra no rasgo
TAG_D = 26.0
ENCAIXE = cc.ENCAIXE
SEP = 0.8                               # vão preto entre dois detalhes que se encostam


# ---------- desenhos ----------

def girar(g, ang, o=(0, 0)):
    return affinity.rotate(g, ang, origin=o)


def placa_chanfrada(cx, cy, w, h, ponta):
    """Placa com as pontas em bico, como as placas de campeonato."""
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    return Polygon([(x0 + ponta, y0), (x1 - ponta, y0), (x1, cy), (x1 - ponta, y1),
                    (x0 + ponta, y1), (x0, cy)])


def contorno_interno(g, de, ate):
    """Linha de moldura: faixa entre `de` e `ate` mm para dentro da borda de g."""
    return g.buffer(-de, join_style=2).difference(g.buffer(-ate, join_style=2))


def folha(c, comp, larg, ang):
    f = affinity.scale(Point(0, 0).buffer(1, quad_segs=24), larg / 2, comp / 2)
    # bico mais fino na ponta: corta com um losango
    f = f.intersection(Polygon([(0, comp / 2), (larg / 2, comp * 0.05), (0, -comp / 2), (-larg / 2, comp * 0.05)]).buffer(larg * 0.18))
    return affinity.translate(girar(f, ang), *c)


def ramo_louro(cx, cy, r, a0, a1, lado):
    """Ramo de louro seguindo um arco de raio r, de a0 a a1 graus. lado = +1 (direita) ou -1."""
    angs = np.linspace(a0, a1, 160)
    caule = LineString([(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in angs]).buffer(1.6)
    folhas = []
    n = 6
    for i in range(n):
        a = a0 + (a1 - a0) * (i + 0.6) / (n + 0.4)
        ar = math.radians(a)
        px, py = cx + r * math.cos(ar), cy + r * math.sin(ar)
        tang = a + 90 * (1 if a1 > a0 else -1)               # direção do crescimento
        tam = 21 - 5 * i / n
        for s in (1, -1):                                    # folha para fora e para dentro
            off = 34 * s
            ang_f = tang + off - 90
            d = tam * 0.45
            fx = px + d * math.cos(math.radians(tang + off))
            fy = py + d * math.sin(math.radians(tang + off))
            folhas.append(folha((fx, fy), tam, tam * 0.34, ang_f))
    ponta = folha((cx + r * math.cos(math.radians(a1)) + 9 * math.cos(math.radians(a1 + 90 * (1 if a1 > a0 else -1))),
                   cy + r * math.sin(math.radians(a1)) + 9 * math.sin(math.radians(a1 + 90 * (1 if a1 > a0 else -1)))),
                  16, 7, a1 + (0 if a1 > a0 else 180))
    return unary_union([caule] + folhas + [ponta])


def colher(comp=200):
    cabo = LineString([(0, -comp * 0.48), (0, comp * 0.22)]).buffer(4.2)
    ponta = Point(0, -comp * 0.48).buffer(6.5)
    pescoco = Polygon([(-3.2, comp * 0.2), (3.2, comp * 0.2), (5, comp * 0.28), (-5, comp * 0.28)])
    concha = affinity.scale(Point(0, comp * 0.37).buffer(1, quad_segs=32), 15, 22)
    return unary_union([cabo, ponta, pescoco, concha])


def garfo(comp=200):
    cabo = LineString([(0, -comp * 0.48), (0, comp * 0.22)]).buffer(4.2)
    ponta = Point(0, -comp * 0.48).buffer(6.5)
    pescoco = Polygon([(-3.2, comp * 0.2), (3.2, comp * 0.2), (13, comp * 0.3), (-13, comp * 0.3)])
    base = box(-13, comp * 0.28, 13, comp * 0.33).buffer(2.0)
    dentes = [LineString([(x, comp * 0.31), (x, comp * 0.47)]).buffer(2.1) for x in (-10, -3.4, 3.4, 10)]
    return unary_union([cabo, ponta, pescoco, base] + dentes)


def leme(cx, cy, r_aro, n=8, giro=22.5):
    aro = Point(cx, cy).buffer(r_aro + 5).difference(Point(cx, cy).buffer(r_aro - 4))
    pecas = [aro]
    for k in range(n):
        a = math.radians(giro + 360 * k / n)
        u = (math.cos(a), math.sin(a))
        raio = LineString([(cx + 30 * u[0], cy + 30 * u[1]), (cx + (r_aro + 12) * u[0], cy + (r_aro + 12) * u[1])]).buffer(3.6)
        cabo = unary_union([Point(cx + (r_aro + 13) * u[0], cy + (r_aro + 13) * u[1]).buffer(3.4),
                            Point(cx + (r_aro + 23) * u[0], cy + (r_aro + 23) * u[1]).buffer(5.2)]).convex_hull
        pecas += [raio, cabo]
    return unary_union(pecas)


def faixa(cy, larg, alt, curva, cauda):
    """Faixa curva (sorriso) com as pontas dobradas para trás. Devolve (frente, caudas, eixo y(x))."""
    k = curva / (larg / 2) ** 2
    xs = np.linspace(-larg / 2, larg / 2, 80)
    cima = [(x, cy + k * x * x + alt / 2) for x in xs]
    baixo = [(x, cy + k * x * x - alt / 2) for x in xs[::-1]]
    frente = Polygon(cima + baixo)
    caudas = []
    for s in (-1, 1):
        xe = s * (larg / 2 - 8)
        ye = cy + k * xe * xe - 7
        xf = s * (larg / 2 + cauda)
        caudas.append(Polygon([(xe, ye + alt / 2 - 3), (xf, ye + alt / 2 - 3), (xf - s * 9, ye),
                               (xf, ye - alt / 2 + 3), (xe, ye - alt / 2 + 3)]))
    return frente, unary_union(caudas), (lambda x: cy + k * x * x)


def curvar(g, eixo, x0=0.0):
    """Sobe cada pedaço do desenho (letra) pela curva da faixa."""
    return unary_union([affinity.translate(p, yoff=eixo(p.centroid.x) - eixo(x0)) for p in getattr(g, "geoms", [g])])


def texto(txt, cap, espaco=0.3):
    ref = txt.replace("Á", "A").replace("Í", "I")
    return engrossa_so_fino(palavra(txt, FONTE, cap, espaco=espaco, ref=ref), 0.5)


# ---------- conceitos ----------

def emblema(pecas, R, yc, chapeu_fora=False):
    """Logo invertida dentro de um disco preto de raio R. Devolve (disco, detalhes, altos)."""
    if chapeu_fora:
        pecas = dict(pecas)
        gs = sorted(pecas["grande"].geoms, key=lambda q: -q.centroid.y)
        chapeu, resto = gs[0], gs[1:]
        x0, y0, x1, y1 = chapeu.bounds
        chapeu = affinity.scale(chapeu, 1.5, 1.5, origin=((x0 + x1) / 2, y0))
        chapeu = affinity.translate(chapeu, 0, (pecas["r_fora"] + 9) - chapeu.bounds[3])
        pecas["grande"] = unary_union(resto + [chapeu])
    logo, s = cc.logo_em(pecas, R - 3.0, yc)
    disco = Point(0, yc).buffer(R, quad_segs=96)
    detalhe = {"branco": unary_union([logo["anel_fora"], logo["anel_dentro"], logo["pequeno"]]),
               "amarelo": unary_union([logo["anel_amarelo"], logo["risco"]])}
    alto = {"branco": logo["grande"]}
    extra = logo["grande"].buffer(2.5) if chapeu_fora else None
    return disco, detalhe, alto, extra


def louro(pecas):
    R, yc = 62.0, 103.0
    disco, det, alto, chapeu_sil = emblema(pecas, R, yc, chapeu_fora=True)
    ramos = unary_union([ramo_louro(0, yc, R + 9, 250, 140, -1), ramo_louro(0, yc, R + 9, -70, 40, 1)])
    cruz_c = (0, yc + 8)
    talheres = unary_union([affinity.translate(girar(colher(205), 38), *cruz_c),
                            affinity.translate(girar(garfo(205), -38), *cruz_c)])
    placa = placa_chanfrada(0, yc - 72, 172, 42, 13)
    aba = box(-35, 0, 35, yc - 72)
    sil = unary_union([disco, ramos, talheres, placa, aba, chapeu_sil]).buffer(1.0).buffer(-1.0)
    eixo = lambda x: yc - 72  # noqa: E731
    return montar(sil, disco, placa, eixo, det, alto,
                  amarelo_extra=[(ramos, 0.9), (talheres, 1.6)],
                  moldura=contorno_interno(placa, 2.0, 3.6),
                  cor_borda="amarelo", nome_cor_texto="branco",
                  icone_x=-58, txt_cx=12)


def leme_conceito(pecas):
    R, yc = 62.0, 113.0
    disco, det, alto, _ = emblema(pecas, R, yc)
    roda = leme(0, yc, R + 12)
    frente, caudas, eixo = faixa(yc - 66, 162, 34, 12, 15)
    ondas = unary_union([cc.onda(-84, 84, yc - 98 + 6 * i, amp=2.6, passo=22, linha=3.2) for i in range(2)])
    aba = box(-35, 0, 35, yc - 90)
    sil = unary_union([disco, roda, frente, caudas, ondas.buffer(2.0), aba]).buffer(1.0).buffer(-1.0)
    return montar(sil, disco, frente, eixo, det, alto,
                  amarelo_extra=[(roda, 1.6), (caudas, 1.6), (ondas, 0.0)],
                  moldura=contorno_interno(frente, 2.0, 3.6),
                  cor_borda="branco", nome_cor_texto="branco",
                  icone_x=-56, txt_cx=12)


def montar(sil, disco, placa, eixo, det, alto, amarelo_extra, moldura, cor_borda, nome_cor_texto, icone_x, txt_cx):
    """Junta tudo em camadas, com prioridade: o que vem antes fica por cima."""
    yb = eixo(0)
    t1 = curvar(affinity.translate(texto("CARDÁPIO", 11.0, 0.6), txt_cx, yb - 3.0), eixo, txt_cx)
    t2 = curvar(affinity.translate(texto("APROXIME O CELULAR", 3.6, 0.25), txt_cx, yb - 11.5), eixo, txt_cx)
    yi = eixo(icone_x)
    icone = affinity.scale(pm.icone_nfc(0, 0), 1.15, 1.15, origin=(0, 0))
    icone = affinity.translate(icone, icone_x, yi)
    na_frente = placa.buffer(1.2)
    # o que fica alto tampa o que passa por dentro dele (o anel não atravessa o chapéu)
    qs = list(getattr(alto["branco"], "geoms", [alto["branco"]]))
    topo = max(qs, key=lambda q: q.centroid.y)          # o chapéu: o traço dele não fecha, usa o envoltório
    cheio = unary_union([Polygon(q.exterior) for q in qs] + [topo.convex_hull])
    det = {c: g.difference(cheio.buffer(SEP)) for c, g in det.items()}
    camadas = [  # (nome, cor, geometria, altura)
        ("texto_alto", nome_cor_texto, t1, H4),
        ("logo_alto", "branco", alto["branco"].difference(na_frente), H4),
        ("texto", nome_cor_texto, unary_union([t2, icone]), H3),
        ("moldura", "amarelo", moldura, H3),
        ("logo_branco", "branco", det["branco"].difference(na_frente), H3),
        ("logo_amarelo", "amarelo", det["amarelo"].difference(na_frente), H3),
    ]
    fora = unary_union([disco.buffer(1.4), na_frente])
    for g, recuo in amarelo_extra:
        camadas.append(("enfeite", "amarelo", g.buffer(-recuo, join_style=1).difference(fora), H3))
    feitas, saida = [], []
    for nome, cor, g, h in camadas:
        g = g.intersection(sil.buffer(-1.2)).buffer(0)
        if feitas:
            g = g.difference(unary_union(feitas).buffer(SEP, quad_segs=8))
        g = cc.limpa(g)
        if not g.is_empty:
            saida.append((nome, cor, g, h))
            feitas.append(g)
    borda = sil.buffer(BORDA, quad_segs=24).intersection(box(-500, 0, 500, 1000))
    return {"sil": sil, "borda": borda, "cor_borda": cor_borda, "camadas": saida, "tag": (icone_x, yi),
            "icone": icone}


# ---------- sólidos ----------

def frente(d):
    tx, ty = d["tag"]
    malhas = {}
    borda = cc.extruda(d["borda"], Z1, Z2 - Z1)
    corpo = cc.tira(cc.extruda(d["sil"], Z2, Z3 - Z2), cc.cilindro(tx, ty, TAG_D, BOLSO[0], BOLSO[1]))
    malhas[f"contorno_{d['cor_borda']}"] = borda
    malhas["corpo_preto"] = corpo
    por_cor = {}
    for nome, cor, g, h in d["camadas"]:
        por_cor.setdefault((cor, h), []).append(g)
    for (cor, h), gs in por_cor.items():
        nivel = "alto" if h == H4 else "relevo"
        malhas[f"{nivel}_{cor}"] = cc.extruda(unary_union(gs), Z3, h)
    # plástico na frente da tag: o que existe acima do bolso dentro do círculo da tag
    disco_tag = Point(tx, ty).buffer(TAG_D / 2)
    altura_max = Z3 - BOLSO[1]
    for nome, cor, g, h in d["camadas"]:
        if g.intersects(disco_tag) and g.intersection(disco_tag).area > 0.5:
            altura_max = max(altura_max, Z3 + h - BOLSO[1])
    return malhas, altura_max


def pedestal(cor_filete, L=184, P=86, h1=15, L2=150, P2=62, h2=14, filete=1.6):
    """Dois degraus chanfrados; filete de cor na base de cada degrau (fatia inteira)."""
    d1 = (cq.Workplane("XY").box(L, P, h1, centered=(True, True, False))
          .edges("|Z").fillet(6).faces(">Z").edges().chamfer(5))
    d2 = (cq.Workplane("XY").workplane(offset=h1).box(L2, P2, h2, centered=(True, True, False))
          .edges("|Z").fillet(5).faces(">Z").edges().chamfer(4))
    tmp = os.path.join(SAIDA, "_ped.stl")
    exportar_stl(d1.union(d2), tmp)
    corpo = trimesh.load(tmp)
    os.remove(tmp)
    corpo.apply_translation((0, P / 2, 0))          # frente em y = 0
    return corpo, h1 + h2, P, (h1, filete)


def montar_pedestal(sil, cor_filete):
    corpo, A, P, (h1, fil) = pedestal(cor_filete)
    rasgo_y = P / 2 - 4
    dentro = sil.intersection(box(-500, -1, 500, ENCAIXE))
    x0, _, x1, _ = dentro.bounds
    rasgo = cc.extruda(box(x0 - 0.5, -cc.FOLGA, x1 + 0.5, ENCAIXE + 60), -cc.FOLGA, T + 2 * cc.FOLGA)
    m = cc.montagem(T, A, rasgo_y)
    rasgo.apply_transform(m)
    corpo = cc.tira(corpo, rasgo)
    faixas = [cc.extruda(box(-300, -300, 300, 300), 0, fil), cc.extruda(box(-300, -300, 300, 300), h1, fil)]
    filetes = trimesh.boolean.intersection([corpo, cc.une(faixas)], engine="manifold")
    preto = cc.tira(corpo, cc.une(faixas))
    return {"preto": preto, cor_filete: filetes}, m, A, P


CONCEITOS = {"louro": louro, "leme": leme_conceito}


def gerar(nome, fn, pecas):
    pasta = os.path.join(SAIDA, nome)
    render = os.path.join(pasta, "montada_so_para_render")
    os.makedirs(render, exist_ok=True)
    for f in os.listdir(pasta):
        if f.endswith(".stl"):
            os.remove(os.path.join(pasta, f))
    d = fn(pecas)
    malhas, frente_tag = frente(d)
    ped, m, A, P = montar_pedestal(d["sil"], "amarelo" if d["cor_borda"] == "amarelo" else "branco")
    linhas, todas = [], []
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
    vol = sum(x.volume for x in todas)
    cm = sum(x.center_mass * x.volume for x in todas) / vol
    b = np.vstack([x.bounds for x in todas])
    x0, y0, x1, y1 = d["borda"].bounds
    info = {"frente_mm": (x1 - x0, y1 - y0), "altura_total": b[:, 2].max(), "tag": d["tag"],
            "plastico_tag": frente_tag, "cm": cm, "P": P,
            "tomba": (math.degrees(math.atan((P - cm[1]) / cm[2])), math.degrees(math.atan(cm[1] / cm[2])))}
    perdas = []
    for nome_c, cor, g, h in d["camadas"]:
        a, k = pm.some_no_bico(g)
        perdas.append(f"{nome_c} ({cor}): some {a:.2f} mm² numa linha de 0,42 mm ({k} pedaços > 0,05 mm²)")
    return info, linhas, perdas


def main():
    os.makedirs(SAIDA, exist_ok=True)
    pecas = cc.pecas_logo()
    md = ["# Rodada 3 (troféu): medidas conferidas", "", "Gerado por `clientes/manjar_do_porto/trofeus.py`.", ""]
    for nome, fn in CONCEITOS.items():
        info, linhas, perdas = gerar(nome, fn, pecas)
        w, h = info["frente_mm"]
        bloco = [f"## {nome}", "",
                 f"- Frente: {w:.0f} x {h:.0f} mm (com o contorno); de pé no pedestal, {info['altura_total']:.0f} mm de altura.",
                 f"- Camadas: contorno 0 a 2,0 mm; corpo preto 2,0 a 4,0; relevo até 5,2; alto até 6,4.",
                 f"- Tag: centro em x = {info['tag'][0]:.1f}, y = {info['tag'][1]:.1f} mm; bolso de {BOLSO[0]} a {BOLSO[1]} mm, "
                 f"pausa no começo da camada de {PAUSA:.1f} mm; plástico na frente da tag: até {info['plastico_tag']:.1f} mm.",
                 f"- Centro de massa: y = {info['cm'][1]:.1f} (apoio de 0 a {info['P']}), z = {info['cm'][2]:.1f} mm. "
                 f"Tomba com a mesa inclinada {info['tomba'][0]:.0f}° para trás ou {info['tomba'][1]:.0f}° para a frente.",
                 "- Traços finos:"] + [f"  - {p}" for p in perdas] + ["- Malhas:"] + [f"  - {x}" for x in linhas] + [""]
        md += bloco
        print("\n".join(bloco), flush=True)
    with open(os.path.join(SAIDA, "medidas.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))


if __name__ == "__main__":
    main()
