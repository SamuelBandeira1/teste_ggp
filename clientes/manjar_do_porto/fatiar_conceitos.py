"""
Fatia os conceitos da placa Manjar do Porto (e a placa atual, para comparar) no PrusaSlicer 2.7,
com o perfil próximo do A1 usado em analise/fatiar_prusa.py, e monta o custo de filamento.

Cada peça é fatiada duas vezes:
- toda numa cor só: dá gramas e tempo da peça sem nenhuma troca;
- com as cores de verdade: dá o número de trocas de cor.
A purga e o tempo de cada troca no A1 com AMS lite não saem do PrusaSlicer (ele simula outro
sistema). Entram como premissa, até o Ricardo passar o número do Bambu Studio.

Rodar depois de conceitos.py: python3 clientes/manjar_do_porto/fatiar_conceitos.py
Saída: clientes/manjar_do_porto/conceitos/custo.md
"""
import os
import re
import subprocess
import sys
import zipfile

import numpy as np
import trimesh

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, "..", "..")
sys.path.insert(0, os.path.join(RAIZ, "analise"))
sys.path.insert(0, os.path.join(RAIZ, "modelos"))
from fatiar_prusa import CONFIG  # noqa: E402

TMP = os.environ.get("FATIAR_TMP", "/tmp/fatiar_manjar")
CONC = os.path.join(AQUI, "conceitos")
EXTRUSORA = {"preto": 1, "branco": 2, "amarelo": 3, "cinza": 4, "azul": 4}   # cinza e azul nunca vão juntos

# premissas (as mesmas de analise/piso_custo.py onde existem)
KG = (100.0, 150.0)            # R$ por kg de PLA: premissa até o Ricardo passar o preço do rolo
TAG = 239.90 / 100             # NTAG213 de 25 mm, pacote de 100 na Kabum (consulta de 09/12/2026)
PURGA_G = (0.2, 0.7)           # g por troca de cor no A1: premissa, confirmar no Bambu Studio
TROCA_MIN = (0.75, 1.5)        # min por troca de cor no A1 com AMS lite: premissa, confirmar

PECAS = {
    "placa atual (rodada 1)": {
        "frente": ("stl", ["frente_preto", "frente_branco_face", "frente_branco_miolo", "frente_amarelo", "frente_cinza"]),
        "base": ("stl", ["base_preto"]),
    },
    "arco padrão": {"frente": ("conceitos/arco_padrao", None), "base": ("conceitos/arco_padrao", None)},
    "arco premium": {"frente": ("conceitos/arco_premium", None), "base": ("conceitos/arco_premium", None)},
    "medalhão": {"frente": ("conceitos/medalhao", None), "base": ("conceitos/medalhao", None)},
}


def config_4():
    linhas = []
    for ln in CONFIG.strip().splitlines():
        k, _, v = ln.partition(" = ")
        v = v.strip()
        if k == "wiping_volumes_matrix":
            v = ",".join("0" if i == j else "70" for i in range(4) for j in range(4))
        elif k == "wiping_volumes_extruders":
            v = ",".join(["70"] * 8)
        elif "," in v and len(set(v.split(","))) == 1 and len(v.split(",")) == 2 and "x" not in v:
            v = ",".join([v.split(",")[0]] * 4)
        linhas.append(f"{k} = {v}")
    return "\n".join(linhas) + "\n"


def partes_de(pasta, nomes, prefixo):
    pasta = os.path.join(AQUI, pasta)
    if nomes is None:
        nomes = sorted(f[:-4] for f in os.listdir(pasta) if f.startswith(prefixo + "_") and f.endswith(".stl"))
    else:
        nomes = [n for n in nomes if n.startswith(prefixo + "_")]
    saida = []
    for n in nomes:
        cor = next(c for c in EXTRUSORA if c in n)
        saida.append((os.path.join(pasta, n + ".stl"), n, EXTRUSORA[cor]))
    return saida


def escrever_3mf(caminho, partes, uma_cor):
    verts, tris, vols = [], [], []
    bv = bt = 0
    for arq, nome, ext in partes:
        m = trimesh.load(arq, process=True)
        m.merge_vertices()
        verts.append(np.asarray(m.vertices))
        tris.append(np.asarray(m.faces) + bv)
        vols.append((nome, bt, bt + len(m.faces) - 1, 1 if uma_cor else ext))
        bv += len(m.vertices)
        bt += len(m.faces)
    v, t = np.vstack(verts), np.vstack(tris)
    c = (v.min(0) + v.max(0)) / 2
    lv = "".join(f'<vertex x="{a:.5f}" y="{b:.5f}" z="{z:.5f}"/>' for a, b, z in v)
    lt = "".join(f'<triangle v1="{a}" v2="{b}" v3="{z}"/>' for a, b, z in t)
    modelo = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" '
              'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
              'xmlns:slic3rpe="http://schemas.slic3r.org/3mf/2017/06">\n'
              '<metadata name="slic3rpe:Version3mf">1</metadata>\n'
              f'<resources><object id="1" type="model"><mesh><vertices>{lv}</vertices>'
              f'<triangles>{lt}</triangles></mesh></object></resources>\n'
              f'<build><item objectid="1" transform="1 0 0 0 1 0 0 0 1 {128 - c[0]:.3f} {118 - c[1]:.3f} {-v.min(0)[2]:.3f}" '
              'printable="1"/></build>\n</model>\n')
    cfg = ['<?xml version="1.0" encoding="UTF-8"?>', "<config>", '<object id="1" instances_count="1">',
           '<metadata type="object" key="name" value="peca"/>']
    for nome, t0, t1, ext in vols:
        cfg += [f'<volume firstid="{t0}" lastid="{t1}">', f'<metadata type="volume" key="name" value="{nome}"/>',
                '<metadata type="volume" key="volume_type" value="ModelPart"/>',
                f'<metadata type="volume" key="extruder" value="{ext}"/>', "</volume>"]
    cfg += ["</object>", "</config>"]
    tipos = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
             '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
             '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>\n')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel-1" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>\n')
    with zipfile.ZipFile(caminho, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", tipos)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", modelo)
        z.writestr("Metadata/Slic3r_PE_model.config", "\n".join(cfg) + "\n")


def tempo_min(txt):
    t = 0.0
    for n, u in re.findall(r"(\d+)([dhms])", txt):
        t += int(n) * {"d": 1440, "h": 60, "m": 1, "s": 1 / 60}[u]
    return t


def fatiar(rotulo, partes, uma_cor):
    os.makedirs(TMP, exist_ok=True)
    ini = os.path.join(TMP, "a1_4.ini")
    with open(ini, "w") as f:
        f.write(config_4())
    base = re.sub(r"\W+", "_", rotulo) + ("_1cor" if uma_cor else "_cores")
    arq = os.path.join(TMP, base + ".3mf")
    escrever_3mf(arq, partes, uma_cor)
    gc = os.path.join(TMP, base + ".gcode")
    r = subprocess.run(["prusa-slicer", "--export-gcode", "--load", ini, "--output", gc, arq],
                       capture_output=True, text=True, timeout=3600)
    if r.returncode != 0 or not os.path.exists(gc):
        print(r.stdout[-2000:], r.stderr[-2000:])
        raise SystemExit(f"falhou: {rotulo}")
    trocas, ferr, comecou, rodape = 0, None, False, {}
    with open(gc) as f:
        for ln in f:
            if ln.startswith(";Z:"):
                comecou = True
            elif re.match(r"^T\d+\s*$", ln):
                n = int(ln[1:])
                if comecou and ferr is not None and n != ferr:
                    trocas += 1
                ferr = n
            elif ln.startswith("; ") and " = " in ln:
                k, _, v = ln[2:].partition(" = ")
                rodape[k.strip()] = v.strip()
    total = float(rodape.get("total filament used [g]", "0"))
    torre = float(rodape.get("total filament used for wipe tower [g]", "0") or 0)
    return {"g": total - torre, "min": tempo_min(rodape.get("estimated printing time (normal mode)", "")),
            "trocas": trocas}


def real(v):
    return f"R$ {v:.2f}".replace(".", ",")


def faixa(a, b, fmt="{:.0f}"):
    return (fmt.format(a) + " a " + fmt.format(b)).replace(".", ",")


def hm(m):
    m = int(round(m))
    return f"{m // 60}h{m % 60:02d}"


def main(pecas=None, saida=None, titulo="dos conceitos", gerador="fatiar_conceitos.py"):
    global PECAS
    PECAS = pecas or PECAS
    linhas = [f"# Custo de filamento e tempo de impressão {titulo}", "",
              f"Gerado por `clientes/manjar_do_porto/{gerador}` com o PrusaSlicer 2.7 (perfil próximo do "
              "0,20 mm Standard do A1: 2 paredes, 15% de preenchimento). Gramas e tempo são ordem de grandeza; "
              "o número que vale é o do Bambu Studio.", "",
              "Premissas, até o Ricardo passar os números dele:",
              f"- PLA de R$ {KG[0]:.0f} a R$ {KG[1]:.0f} o kg (a mesma de `analise/piso_custo.py`).",
              f"- Cada troca de cor no A1 com AMS lite: {faixa(*PURGA_G, '{:.1f}')} g de purga e "
              f"{faixa(*TROCA_MIN, '{:.2f}')} min.",
              f"- Tag NTAG213: {real(TAG)}.", "",
              "| Peça | Parte | Gramas sem purga | Tempo sem trocas | Trocas de cor |",
              "|---|---|---|---|---|"]
    resumo = []
    for rotulo, cfg in PECAS.items():
        tot = {"g": 0, "min": 0, "trocas": 0}
        for parte in cfg:
            pasta, nomes = cfg[parte]
            ps = partes_de(pasta, nomes, parte)
            r1 = fatiar(f"{rotulo} {parte}", ps, True)
            cores = len({e for _, _, e in ps})
            rc = fatiar(f"{rotulo} {parte}", ps, False) if cores > 1 else {"trocas": 0}
            linhas.append(f"| {rotulo} | {parte} | {r1['g']:.0f} g | {hm(r1['min'])} | {rc['trocas']} |")
            print(rotulo, parte, r1, rc["trocas"], flush=True)
            tot["g"] += r1["g"]
            tot["min"] += r1["min"]
            tot["trocas"] += rc["trocas"]
        resumo.append((rotulo, tot))
    linhas += ["", "## Por conjunto (todas as partes)", "",
               "| Peça | Filamento com purga | Custo do filamento | + tag | Tempo de máquina |",
               "|---|---|---|---|---|"]
    for rotulo, t in resumo:
        g0, g1 = t["g"] + t["trocas"] * PURGA_G[0], t["g"] + t["trocas"] * PURGA_G[1]
        c0, c1 = g0 * KG[0] / 1000, g1 * KG[1] / 1000
        m0, m1 = t["min"] + t["trocas"] * TROCA_MIN[0], t["min"] + t["trocas"] * TROCA_MIN[1]
        linhas.append(f"| {rotulo} | {faixa(g0, g1)} g | {real(c0)} a {real(c1)} | {real(c0 + TAG)} a {real(c1 + TAG)} "
                      f"| {hm(m0)} a {hm(m1)} |")
    linhas += ["", "Fora da conta: energia, peça perdida, mão de obra, embalagem, frete, imposto e margem. "
               "O custo aqui é o piso de material, não o preço.", ""]
    with open(saida or os.path.join(CONC, "custo.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(linhas))
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
