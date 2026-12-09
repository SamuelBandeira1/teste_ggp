"""
Fatiamento de conferência da Bíblia final no PrusaSlicer 2.7 (linha de comando).

Por que o PrusaSlicer: o Bambu Studio não roda neste ambiente. O PrusaSlicer usa o mesmo gerador
de paredes (Arachne) e a mesma lógica de troca de cor por camada, então serve para conferir a
geometria. Tempo e gramas aqui são ordem de grandeza: o número que vale é o do Bambu Studio.

O que o script faz:
1. Monta um 3MF do PrusaSlicer com as partes da peça (uma cor por extrusora) e a pausa da tag.
2. Fatia três cenários: tudo preto (base), preto + dourado, e preto + dourado com páginas douradas.
   Cada cenário com 1 peça e com uma placa cheia, para ver que as trocas são por placa, não por peça.
3. Lê o G-code: trocas de cor, gramas por cor, tempo, camada da pausa, ponte sobre o bolso,
   saliências, e desenha os caminhos da 1ª camada (a frente) e do topo (o verso).

Rodar: python3 analise/fatiar_prusa.py
Saída: analise/fatiamento.md e analise/fatiamento_*.png
"""
import os
import re
import subprocess
import sys
import zipfile

import numpy as np
import trimesh
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, "..")
STL = os.path.join(RAIZ, "modelos", "biblia_final")
TMP = os.environ.get("FATIAR_TMP", "/tmp/fatiar_biblia")
sys.path.insert(0, os.path.join(RAIZ, "modelos"))
import biblia_final as bf  # noqa: E402

PARTES = ["corpo", "paginas", "frente_moldura", "frente_titulo", "frente_cruz", "verso_moldura", "verso_nfc"]
PAUSA_GCODE = "M400 U1"
PECAS_PLACA = 12

# extrusora por parte em cada cenário (1 = preto, 2 = dourado)
CENARIOS = {
    "so_preto": {p: 1 for p in PARTES},
    "preto_dourado": {"corpo": 1, "paginas": 1, "frente_moldura": 2, "frente_titulo": 2, "frente_cruz": 2,
                      "verso_moldura": 1, "verso_nfc": 2},
    "paginas_douradas": {"corpo": 1, "paginas": 2, "frente_moldura": 2, "frente_titulo": 2, "frente_cruz": 2,
                         "verso_moldura": 1, "verso_nfc": 2},
}

# Perfil próximo do "0.20mm Standard @BBL A1" com bico 0,4 (valores do Bambu Studio, onde houver
# equivalente). Velocidades e acelerações só mexem no tempo estimado.
CONFIG = """
bed_shape = 0x0,256x0,256x256,0x256
max_print_height = 256
gcode_flavor = marlin2
use_relative_e_distances = 1
nozzle_diameter = 0.4,0.4
single_extruder_multi_material = 1
filament_diameter = 1.75,1.75
filament_density = 1.24,1.24
extrusion_multiplier = 0.98,0.98
temperature = 220,220
first_layer_temperature = 220,220
bed_temperature = 65,65
first_layer_bed_temperature = 65,65
retract_length = 0.8,0.8
retract_speed = 30,30
machine_max_acceleration_extruding = 10000,10000
machine_max_acceleration_retracting = 5000,5000
machine_max_acceleration_travel = 10000,10000
machine_max_acceleration_x = 12000,12000
machine_max_acceleration_y = 12000,12000
machine_max_feedrate_x = 500,500
machine_max_feedrate_y = 500,500
machine_max_feedrate_z = 30,30
machine_max_jerk_x = 9,9
machine_max_jerk_y = 9,9
layer_height = 0.2
first_layer_height = 0.2
perimeters = 2
top_solid_layers = 5
bottom_solid_layers = 3
fill_density = 15%
fill_pattern = grid
top_fill_pattern = monotonic
bottom_fill_pattern = monotonic
perimeter_generator = arachne
min_bead_width = 85%
min_feature_size = 25%
extrusion_width = 0.42
first_layer_extrusion_width = 0.5
perimeter_extrusion_width = 0.45
external_perimeter_extrusion_width = 0.42
infill_extrusion_width = 0.45
solid_infill_extrusion_width = 0.42
top_infill_extrusion_width = 0.42
thick_bridges = 0
external_perimeters_first = 0
seam_position = aligned
perimeter_speed = 200
external_perimeter_speed = 150
infill_speed = 250
solid_infill_speed = 200
top_solid_infill_speed = 150
gap_fill_speed = 150
bridge_speed = 50
first_layer_speed = 50
travel_speed = 500
default_acceleration = 6000
first_layer_acceleration = 500
skirts = 0
brim_width = 0
wipe_tower = 1
wipe_tower_x = 200
wipe_tower_y = 190
wipe_tower_width = 35
wipe_tower_no_sparse_layers = 0
wiping_volumes_matrix = 0,600,250,0
wiping_volumes_extruders = 70,70,70,70
pause_print_gcode = M400 U1
layer_gcode = G92 E0
start_gcode = G28\\nG1 Z5 F5000
end_gcode = M104 S0\\nM140 S0
"""


def ler_partes(extrusoras):
    """Junta as malhas num objeto só, cada parte uma faixa de triângulos com sua extrusora."""
    verts, tris, volumes = [], [], []
    base_v, base_t = 0, 0
    for nome in PARTES:
        m = trimesh.load(os.path.join(STL, f"biblia_{nome}.stl"), process=True)
        m.merge_vertices()
        verts.append(np.asarray(m.vertices))
        tris.append(np.asarray(m.faces) + base_v)
        volumes.append((nome, base_t, base_t + len(m.faces) - 1, extrusoras[nome]))
        base_v += len(m.vertices)
        base_t += len(m.faces)
    return np.vstack(verts), np.vstack(tris), volumes


def escrever_3mf(caminho, extrusoras, pausa_z):
    v, t, volumes = ler_partes(extrusoras)
    linhas_v = "".join(f'<vertex x="{a:.5f}" y="{b:.5f}" z="{c:.5f}"/>' for a, b, c in v)
    linhas_t = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in t)
    modelo = ('<?xml version="1.0" encoding="UTF-8"?>\n'
              '<model unit="millimeter" xml:lang="en-US" '
              'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
              'xmlns:slic3rpe="http://schemas.slic3r.org/3mf/2017/06">\n'
              '<metadata name="slic3rpe:Version3mf">1</metadata>\n'
              '<resources><object id="1" type="model"><mesh>'
              f'<vertices>{linhas_v}</vertices><triangles>{linhas_t}</triangles>'
              '</mesh></object></resources>\n'
              '<build><item objectid="1" transform="1 0 0 0 1 0 0 0 1 100 100 0" printable="1"/></build>\n'
              '</model>\n')
    cfg = ['<?xml version="1.0" encoding="UTF-8"?>', "<config>", '<object id="1" instances_count="1">',
           '<metadata type="object" key="name" value="biblia"/>']
    for nome, t0, t1, ext in volumes:
        cfg += [f'<volume firstid="{t0}" lastid="{t1}">',
                f'<metadata type="volume" key="name" value="{nome}"/>',
                '<metadata type="volume" key="volume_type" value="ModelPart"/>',
                f'<metadata type="volume" key="extruder" value="{ext}"/>',
                '</volume>']
    cfg += ["</object>", "</config>"]
    pausa = ('<?xml version="1.0" encoding="utf-8"?>\n<custom_gcodes_per_print_z>\n'
             f'<code print_z="{pausa_z:.2f}" type="1" extruder="1" color="" extra="Coloque a tag NFC" '
             f'gcode="{PAUSA_GCODE}"/>\n<mode value="MultiAsSingle"/>\n</custom_gcodes_per_print_z>\n')
    tipos = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
             '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
             '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
             '</Types>\n')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel-1" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>\n')
    with zipfile.ZipFile(caminho, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", tipos)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", modelo)
        z.writestr("Metadata/Slic3r_PE_model.config", "\n".join(cfg) + "\n")
        z.writestr("Metadata/Prusa_Slicer_custom_gcode_per_print_z.xml", pausa)


def fatiar(nome, extrusoras, copias):
    os.makedirs(TMP, exist_ok=True)
    arq3mf = os.path.join(TMP, f"{nome}.3mf")
    ini = os.path.join(TMP, "a1.ini")
    with open(ini, "w") as f:
        f.write(CONFIG)
    escrever_3mf(arq3mf, extrusoras, bf.PAUSA_Z)
    saida = os.path.join(TMP, f"{nome}_{copias}.gcode")
    cmd = ["prusa-slicer", "--export-gcode", "--load", ini, "--output", saida]
    if copias > 1:
        cmd += ["--duplicate", str(copias)]
    cmd.append(arq3mf)
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
    if r.returncode != 0 or not os.path.exists(saida):
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit(f"falhou: {nome} x{copias}")
    return saida


def ler_gcode(caminho):
    """Uma passada pelo G-code: camadas, trocas, pausa, tipos de extrusão e caminhos por camada."""
    info = {"trocas": 0, "trocas_por_camada": {}, "pausa_z": None, "tipos_por_z": {}, "caminhos": {},
            "rodape": {}}
    z, ferramenta, largura, tipo = 0.0, 0, 0.45, ""
    x = y = 0.0
    comecou = False
    with open(caminho) as f:
        for linha in f:
            if linha.startswith(";Z:"):
                z = round(float(linha[3:]), 2)
                comecou = True
                continue
            if linha.startswith(";TYPE:"):
                tipo = linha[6:].strip()
                info["tipos_por_z"].setdefault(tipo, set()).add(z)
                continue
            if linha.startswith(";WIDTH:"):
                largura = float(linha[7:])
                continue
            if re.match(r"^T\d+\s*$", linha):
                nova = int(linha[1:])
                if comecou and nova != ferramenta:
                    info["trocas"] += 1
                    info["trocas_por_camada"][z] = info["trocas_por_camada"].get(z, 0) + 1
                ferramenta = nova
                continue
            if linha.startswith(PAUSA_GCODE):
                info["pausa_z"] = z
                continue
            if linha.startswith("; ") and "=" in linha:
                k, _, val = linha[2:].partition("=")
                info["rodape"][k.strip()] = val.strip()
                continue
            if linha.startswith("G1 ") or linha.startswith("G0 "):
                m = dict(re.findall(r"([XYZEF])(-?[\d.]+)", linha))
                nx = float(m.get("X", x))
                ny = float(m.get("Y", y))
                e = float(m.get("E", 0))
                if e > 0 and (nx != x or ny != y) and tipo != "Wipe tower":
                    info["caminhos"].setdefault(z, []).append((x, y, nx, ny, largura, ferramenta, tipo))
                x, y = nx, ny
    return info


CORES_FERR = {0: (34, 34, 38), 1: (214, 172, 82)}


def desenhar_camada(caminhos, arquivo, espelhar, titulo_px=0, esc=24):
    xs = [c[0] for c in caminhos] + [c[2] for c in caminhos]
    ys = [c[1] for c in caminhos] + [c[3] for c in caminhos]
    x0, x1, y0, y1 = min(xs) - 1, max(xs) + 1, min(ys) - 1, max(ys) + 1
    larg, alt = int((x1 - x0) * esc), int((y1 - y0) * esc)
    img = Image.new("RGB", (larg, alt), (120, 120, 128))
    d = ImageDraw.Draw(img)

    def px(px_, py_):
        u = (x1 - px_) if espelhar else (px_ - x0)
        return u * esc, (y1 - py_) * esc

    for xa, ya, xb, yb, w, ferr, _ in caminhos:
        d.line([px(xa, ya), px(xb, yb)], fill=CORES_FERR.get(ferr, (200, 60, 60)),
               width=max(1, int(round(w * esc))))
        r = w * esc / 2
        for (u, v) in (px(xa, ya), px(xb, yb)):
            d.ellipse([u - r, v - r, u + r, v + r], fill=CORES_FERR.get(ferr, (200, 60, 60)))
    img.save(arquivo)
    return img.size


def tempo_seg(txt):
    s = 0
    for n, u in re.findall(r"(\d+)([dhms])", txt or ""):
        s += int(n) * {"d": 86400, "h": 3600, "m": 60, "s": 1}[u]
    return s


def main():
    resultados = {}
    for nome, ext in CENARIOS.items():
        for copias in (1, PECAS_PLACA):
            g = fatiar(nome, ext, copias)
            resultados[(nome, copias)] = ler_gcode(g)
            print("fatiado:", nome, copias)

    linhas = ["# Fatiamento de conferência da Bíblia final", "",
              "Gerado por `analise/fatiar_prusa.py` com o PrusaSlicer 2.7.2 (linha de comando), perfil "
              "próximo do 0,20 mm Standard do A1: bico 0,4, camada 0,2, paredes Arachne, 2 paredes, "
              "15% de preenchimento, 1ª camada com linha de 0,5 mm.", "",
              "O Bambu Studio não roda aqui. Tempo e gramas são ordem de grandeza; o número que vale é "
              "o que o Bambu Studio mostrar. As trocas de cor e a camada da pausa não dependem do fatiador.", "",
              "| Cenário | Trocas de cor na placa com 1 peça | Trocas na placa com 12 peças |", "|---|---|---|"]
    for nome in CENARIOS:
        um, placa = resultados[(nome, 1)], resultados[(nome, PECAS_PLACA)]
        linhas.append(f"| {nome} | {um['trocas']} | {placa['trocas']} |")
    g1 = float(resultados[("so_preto", 1)]["rodape"].get("total filament used [g]", "0"))
    g12 = float(resultados[("so_preto", PECAS_PLACA)]["rodape"].get("total filament used [g]", "0")) / PECAS_PLACA
    linhas += ["", f"Filamento por peça (sem purga): {min(g1, g12):.1f} a {max(g1, g12):.1f} g. A cor não muda o peso "
               "da peça; muda só a purga das trocas, que fica por conta da placa."]
    t_base = tempo_seg(resultados[("so_preto", PECAS_PLACA)]["rodape"].get("estimated printing time (normal mode)"))
    linhas += ["", f"Tempo da placa de {PECAS_PLACA} só em preto (sem nenhuma troca): {t_base // 3600}h{(t_base % 3600) // 60:02d} "
               f"no PrusaSlicer, uns {t_base / PECAS_PLACA / 60:.0f} min por peça. O tempo e a purga de cada troca no A1 "
               "saem do Bambu Studio (o PrusaSlicer simula outro sistema de troca e erra feio nisso).",
               "",
               "As trocas acontecem por camada, então valem para a placa inteira: 12 peças trocam de cor tantas vezes "
               "quanto 1 peça. Quanto mais peças na placa, menor a purga por peça.", ""]

    base = resultados[("preto_dourado", 1)]
    linhas += ["", "## Pausa da tag", "",
               f"- Pausa (`{PAUSA_GCODE}`) caiu no começo da camada de z = {base['pausa_z']} mm "
               f"(esperado {bf.PAUSA_Z:.2f} mm: primeira camada por cima do bolso, que vai de "
               f"{bf.BOLSO_Z_IMP:.1f} a {bf.BOLSO_Z_IMP + bf.BOLSO_H:.1f} mm)."]
    ponte = sorted(base["tipos_por_z"].get("Bridge infill", []))
    linhas.append(f"- Camadas com ponte (Bridge infill): {ponte}")
    sal = sorted(base["tipos_por_z"].get("Overhang perimeter", []))
    # o que é cada ponte, conferido pela posição dos caminhos no G-code (x, y na peça)
    o_que_e = {
        1.2: "ponte interna: a camada volta a ser maciça por cima do preenchimento esparso, embaixo do canal "
             "da argola, no canto da lombada com a cabeça. Fica escondida.",
        1.6: "teto do bolso da tag: ponte de uns 26 mm por cima da tag, logo depois da pausa.",
        6.4: "fecha a ponta de cima do canal e das bocas da argola (a ponta da gota), no canto.",
        6.8: "ponte interna onde a capa do verso começa por cima do preenchimento das páginas.",
    }
    # posição de cada ponte na peça (x, y de impressão: x = 0 na borda das páginas, y = 0 no pé do livro)
    todos = [c for cs in base["caminhos"].values() for c in cs]
    x0 = min(min(c[0], c[2]) for c in todos) - 0.2
    y0 = min(min(c[1], c[3]) for c in todos) - 0.2
    for z in ponte:
        cs = [c for c in base["caminhos"].get(z, []) if c[6] == "Bridge infill"]
        onde = ""
        if cs:
            xs = [v - x0 for c in cs for v in (c[0], c[2])]
            ys = [v - y0 for c in cs for v in (c[1], c[3])]
            onde = f" (x {min(xs):.1f} a {max(xs):.1f}, y {min(ys):.1f} a {max(ys):.1f} mm)"
        if z in o_que_e:
            linhas.append(f"  - z {z}{onde}: {o_que_e[z]}")
        else:
            linhas.append(f"  - z {z}{onde}: ponte não explicada; conferir antes de imprimir.")
    linhas.append(f"- Camadas com parede em balanço (Overhang perimeter): {sal if sal else 'nenhuma'}")
    for z in sal:
        cs = [c for c in base["caminhos"].get(z, []) if c[6] == "Overhang perimeter"]
        xs = [v - x0 for c in cs for v in (c[0], c[2])]
        ys = [v - y0 for c in cs for v in (c[1], c[3])]
        if cs:
            linhas.append(f"  - z {z} (x {min(xs):.1f} a {max(xs):.1f}, y {min(ys):.1f} a {max(ys):.1f} mm)")
    if sal:
        linhas.append("  - Ficam todas no canto da argola (x 24 a 30, y 34 a 42): é o teto de 45° do canal e das bocas, "
                      "parede curta que imprime sem suporte.")
    linhas += ["", "## Trocas de cor por camada (preto + dourado, 1 peça)", "",
               ", ".join(f"z {k}: {v}" for k, v in sorted(base["trocas_por_camada"].items()))]
    pd = resultados[("paginas_douradas", 1)]
    linhas += ["", "## Trocas de cor por camada (páginas douradas, 1 peça)", "",
               ", ".join(f"z {k}: {v}" for k, v in sorted(pd["trocas_por_camada"].items()))]

    # caminhos: 1ª camada (frente, vista de frente = espelhada) e topo (verso)
    zs = sorted(base["caminhos"])
    desenhar_camada(base["caminhos"][zs[0]], os.path.join(AQUI, "fatiamento_1a_camada.png"), espelhar=True)
    topo = [z for z in zs if z > bf.T]
    for i, z in enumerate(topo):
        desenhar_camada(base["caminhos"][z], os.path.join(AQUI, f"fatiamento_topo_{i + 1}.png"), espelhar=False)
    linhas += ["", "## Imagens", "",
               "- `analise/fatiamento_1a_camada.png`: caminhos da 1ª camada vistos de frente (como a capa "
               "fica depois de tirar da mesa). Preto e dourado como saem do bico.",
               f"- `analise/fatiamento_topo_*.png`: as camadas do relevo do verso (z {topo})."]
    with open(os.path.join(AQUI, "fatiamento.md"), "w") as f:
        f.write("\n".join(linhas) + "\n")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
