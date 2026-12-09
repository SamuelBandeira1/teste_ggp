"""
Checagem de traços finos da Bíblia final.

Pega o desenho de cada cor (frente embutida e relevo do verso), passa para polígonos e faz
uma "abertura": encolhe e cresce de novo por meia largura de linha. O que some nessa conta é
mais fino que a linha e o fatiador não desenha direito. Faz o mesmo com o preto entre os
detalhes dourados (miolo das letras, vãos), porque o preto também precisa caber numa linha.

Larguras testadas: 0,42 mm (linha normal do bico 0,4) e 0,50 mm (linha da 1ª camada no
perfil padrão do A1). Resultado em tracos_finos.md e uma imagem de conferência.

Rodar: python3 analise/tracos_finos.py
"""
import os
import sys

from PIL import Image, ImageDraw
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "modelos"))
import biblia_final as bf  # noqa: E402

LARGURAS = (0.42, 0.50)
MINIMO_AREA = 0.004          # mm²: abaixo disso é ruído da triangulação


def poligono_da_face(solido, seletor):
    tris = []
    for face in solido.faces(seletor).vals():
        verts, idx = face.tessellate(0.002, 0.05)
        for a, b, c in idx:
            p = Polygon([(verts[a].x, verts[a].y), (verts[b].x, verts[b].y), (verts[c].x, verts[c].y)])
            if p.area > 1e-9:
                tris.append(p.buffer(1e-6))
    return unary_union(tris).buffer(-1e-6)


def perdas(geom, largura):
    r = largura / 2
    aberto = geom.buffer(-r, quad_segs=16).buffer(r, quad_segs=16)
    perdido = geom.difference(aberto)
    # descarta fiapos numéricos: só conta o pedaço que tem pelo menos 0,05 mm de espessura em algum ponto
    partes = [g for g in getattr(perdido, "geoms", [perdido])
              if g.area > MINIMO_AREA and not g.buffer(-0.025).is_empty]
    return aberto, partes


def descreve(partes):
    if not partes:
        return "nada some"
    area = sum(p.area for p in partes)
    maior = max(partes, key=lambda p: p.area)
    c = maior.centroid
    return f"{len(partes)} pedaço(s), {area:.3f} mm² no total; maior {maior.area:.3f} mm² perto de x={c.x:.1f}, y={c.y:.1f}"


def main():
    frente = bf.arte_frente()
    verso = bf.arte_verso()
    linhas = ["# Traços finos da Bíblia final", "",
              "Gerado por `analise/tracos_finos.py`. Abertura morfológica: o que some é mais fino que a linha.",
              "Coordenadas em mm na capa vista de frente (frente) ou de trás espelhada (verso).", "",
              "| Cor | Largura testada | Resultado |", "|---|---|---|"]
    geoms = {}
    for nome, s in frente.items():
        geoms[nome] = poligono_da_face(s, ">Z")
    for nome, s in verso.items():
        geoms[nome] = poligono_da_face(s, "<Z")
    ouro_frente = unary_union([geoms[n] for n in frente])
    # preto entre os detalhes da frente: dentro da área da capa, fora do dourado
    preto = box(bf.CH + 0.3, bf.CH + 0.3, bf.W - bf.CH - 0.3, bf.H - bf.CH - 0.3).difference(ouro_frente)
    geoms["frente_preto_entre_detalhes"] = preto
    relevo = unary_union([geoms[n] for n in verso])
    geoms["verso_vaos_entre_relevos"] = box(bf.CH + 0.3, bf.CH + 0.3, bf.W - bf.CH - 0.3,
                                            bf.H - bf.CH - 0.3).difference(relevo)
    resultado = {}
    for nome, g in geoms.items():
        for larg in LARGURAS:
            _, partes = perdas(g, larg)
            resultado[(nome, larg)] = partes
            linhas.append(f"| {nome} | {larg:.2f} mm | {descreve(partes)} |")

    # imagem de conferência: dourado, preto; vermelho = some já a 0,42 mm; laranja = só some a 0,50 mm
    esc = 40
    img = Image.new("RGB", (int(bf.W * esc * 2 + 60), int(bf.H * esc + 40)), (245, 241, 234))
    d = ImageDraw.Draw(img)

    def desenha(geom, cor, dx):
        # cada polígono numa máscara própria (furo apaga só o próprio polígono), depois pinta
        for g in getattr(geom, "geoms", [geom]):
            if g.is_empty or g.geom_type != "Polygon":
                continue
            m = Image.new("L", img.size, 0)
            dm = ImageDraw.Draw(m)
            dm.polygon([(dx + x * esc, 20 + (bf.H - y) * esc) for x, y in g.exterior.coords], fill=255)
            for anel in g.interiors:
                dm.polygon([(dx + x * esc, 20 + (bf.H - y) * esc) for x, y in anel.coords], fill=0)
            img.paste(Image.new("RGB", img.size, cor), (0, 0), m)

    for dx, ouro, nomes_cor, vaos in ((20, ouro_frente, list(frente), "frente_preto_entre_detalhes"),
                                      (40 + bf.W * esc, relevo, list(verso), "verso_vaos_entre_relevos")):
        d.rectangle([dx, 20, dx + bf.W * esc, 20 + bf.H * esc], fill=(24, 24, 26))
        desenha(ouro, (216, 178, 90), dx)
        for n in nomes_cor + [vaos]:
            for p in resultado[(n, 0.50)]:
                desenha(p, (240, 140, 30), dx)
            for p in resultado[(n, 0.42)]:
                desenha(p, (220, 30, 30), dx)
    saida_img = os.path.join(AQUI, "tracos_finos.png")
    img.save(saida_img)

    linhas += ["", "Imagem: `analise/tracos_finos.png` (esquerda: frente; direita: verso visto de trás, espelhado). "
               "Vermelho = some já com linha de 0,42 mm; laranja = só some com linha de 0,50 mm.", ""]
    with open(os.path.join(AQUI, "tracos_finos.md"), "w") as f:
        f.write("\n".join(linhas) + "\n")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
