"""
Gera o 3MF de produção da Bíblia NFC para o Bambu Studio (A1 com AMS lite).

O arquivo traz um objeto com 7 partes, cada uma já ligada a um filamento:
  filamento 1 = preto (capa, páginas e moldura do verso)
  filamento 2 = dourado (moldura, título e cruz da frente; símbolo NFC do verso)
A peça já vem de frente para a mesa (placa texturizada).

O que o arquivo NÃO traz: perfil de impressora/processo e a pausa da tag. O Bambu Studio só
aplica a pausa salva no 3MF quando o arquivo traz o perfil completo (Plater.cpp: sem config, carrega
"geometry data only"), e um perfil escrito à mão aqui teria mais chance de dar erro do que ajudar.
A pausa é posta na mão em 10 segundos (guia de impressão, passo 4).

Formato seguido: exportador e importador do Bambu Studio (src/libslic3r/Format/bbs_3mf.cpp):
objeto de montagem com <components>, uma malha por parte, e Metadata/model_settings.config com
<part id=... subtype="normal_part"> e a chave "extruder" por parte.

Rodar: python3 producao/gerar_3mf_bambu.py [--paginas-douradas] [--copias N] [--detalhe-branco]
  --copias N: N peças lado a lado na mesa, cada uma um objeto próprio (com as mesmas 7 partes).
  --detalhe-branco: só muda o nome das partes de "dourado" para "branco"; a cor vem do rolo no slot 2.
"""
import os
import sys
import zipfile
from datetime import date

import numpy as np
import trimesh

AQUI = os.path.dirname(os.path.abspath(__file__))
STL = os.path.join(AQUI, "..", "modelos", "biblia_final")

# nome no arquivo -> (nome que aparece no Bambu Studio, filamento)
PARTES = [
    ("corpo", "capa (preto)", 1),
    ("paginas", "paginas (preto)", 1),
    ("frente_moldura", "frente moldura (dourado)", 2),
    ("frente_titulo", "frente BIBLIA SAGRADA (dourado)", 2),
    ("frente_cruz", "frente cruz (dourado)", 2),
    ("verso_moldura", "verso moldura (preto)", 1),
    ("verso_nfc", "verso simbolo NFC (dourado)", 2),
]
# Versão declarada: antiga de propósito. Com versão mais nova que a instalada, o Bambu Studio abre
# o aviso de "arquivo de versão mais nova"; com uma antiga, carrega geometria e cores com um aviso curto.
VERSAO_DECLARADA = "01.09.00.00"
CENTRO_MESA = (128.0, 128.0)   # A1: mesa de 256 x 256


def malha(nome):
    m = trimesh.load(os.path.join(STL, f"biblia_{nome}.stl"), process=True)
    m.merge_vertices()
    if not m.is_watertight:
        raise SystemExit(f"malha aberta: {nome}")
    return np.asarray(m.vertices), np.asarray(m.faces)


def objeto_malha(oid, v, f):
    vs = "".join(f'<vertex x="{a:.6f}" y="{b:.6f}" z="{c:.6f}"/>' for a, b, c in v)
    ts = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in f)
    return (f'  <object id="{oid}" type="model">\n   <mesh>\n    <vertices>{vs}</vertices>\n'
            f'    <triangles>{ts}</triangles>\n   </mesh>\n  </object>\n')


def gerar(saida, paginas_douradas=False, copias=1, detalhe="dourado", vao=12.0):
    partes = [(n, rot.replace("(preto)", "(dourado)"), 2) if (paginas_douradas and n == "paginas") else (n, rot, ext)
              for n, rot, ext in PARTES]
    partes = [(n, rot.replace("(dourado)", f"({detalhe})"), ext) for n, rot, ext in partes]
    malhas = [malha(n) for n, _, _ in partes]
    todos = np.vstack([v for v, _ in malhas])
    minimo, maximo = todos.min(0), todos.max(0)
    centro = (minimo + maximo) / 2
    dx, dy = CENTRO_MESA[0] - centro[0], CENTRO_MESA[1] - centro[1]
    hoje = date.today().isoformat()

    modelo = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
              'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021">',
              f' <metadata name="Application">BambuStudio-{VERSAO_DECLARADA}</metadata>',
              ' <metadata name="BambuStudio:3mfVersion">1</metadata>',
              ' <metadata name="Title">Biblia NFC chaveiro</metadata>',
              f' <metadata name="CreationDate">{hoje}</metadata>',
              f' <metadata name="ModificationDate">{hoje}</metadata>',
              ' <resources>']
    n_p = len(partes)
    passo = (maximo[0] - minimo[0]) + vao
    desloc = [(k - (copias - 1) / 2) * passo for k in range(copias)]
    # cada cópia tem as próprias malhas e o próprio objeto de montagem, como o Bambu Studio salva
    corpo_xml, montagem, ids, comps_de = "", "", [], []
    for k in range(copias):
        base = k * (n_p + 1)
        corpo_xml += "".join(objeto_malha(base + i + 1, v, f) for i, (v, f) in enumerate(malhas))
        oid = base + n_p + 1
        cs = [base + i + 1 for i in range(n_p)]
        comps = "".join(f'    <component objectid="{c}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n' for c in cs)
        montagem += f'  <object id="{oid}" type="model">\n   <components>\n{comps}   </components>\n  </object>\n'
        ids.append(oid)
        comps_de.append(cs)
    itens = [f"1 0 0 0 1 0 0 0 1 {dx + d:.4f} {dy:.4f} 0" for d in desloc]
    fim = [' </resources>', ' <build>'] + \
          [f'  <item objectid="{oid}" transform="{it}" printable="1"/>' for oid, it in zip(ids, itens)] + \
          [' </build>', '</model>', '']
    texto_modelo = "\n".join(modelo) + "\n" + corpo_xml + montagem + "\n".join(fim)

    cfg = ['<?xml version="1.0" encoding="UTF-8"?>', '<config>']
    for k, oid in enumerate(ids):
        nome_obj = "biblia_nfc" if copias == 1 else f"biblia_nfc_{k + 1}"
        cfg += [f'  <object id="{oid}">',
                f'    <metadata key="name" value="{nome_obj}"/>',
                '    <metadata key="extruder" value="1"/>',
                f'    <metadata face_count="{sum(len(f) for _, f in malhas)}"/>']
        for i, ((nome, rotulo, ext), (v, f)) in enumerate(zip(partes, malhas)):
            cfg += [f'    <part id="{comps_de[k][i]}" subtype="normal_part">',
                    f'      <metadata key="name" value="{rotulo}"/>',
                    '      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>',
                    f'      <metadata key="extruder" value="{ext}"/>',
                    f'      <mesh_stat face_count="{len(f)}" edges_fixed="0" degenerate_facets="0" facets_removed="0" '
                    'facets_reversed="0" backwards_edges="0"/>',
                    '    </part>']
        cfg += ['  </object>']
    cfg += ['  <plate>',
            '    <metadata key="plater_id" value="1"/>',
            '    <metadata key="plater_name" value=""/>',
            '    <metadata key="locked" value="false"/>']
    for k, oid in enumerate(ids):
        cfg += ['    <model_instance>',
                f'      <metadata key="object_id" value="{oid}"/>',
                '      <metadata key="instance_id" value="0"/>',
                f'      <metadata key="identify_id" value="{101 + k}"/>',
                '    </model_instance>']
    cfg += ['  </plate>', '  <assemble>']
    cfg += [f'   <assemble_item object_id="{oid}" instance_id="0" transform="{it}" offset="0 0 0" />'
            for oid, it in zip(ids, itens)]
    cfg += ['  </assemble>', '</config>', '']

    tipos = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
             ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
             ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
             ' <Default Extension="png" ContentType="image/png"/>\n'
             '</Types>\n')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
            ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
            '</Relationships>\n')
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", tipos)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", texto_modelo)
        z.writestr("Metadata/model_settings.config", "\n".join(cfg))
    return saida, [(rot, ext) for _, rot, ext in partes], (maximo - minimo)


def conferir(caminho):
    """Relê o arquivo como o importador faria: componentes -> partes -> filamento."""
    import xml.etree.ElementTree as ET
    ns = {"m": "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"}
    with zipfile.ZipFile(caminho) as z:
        modelo = ET.fromstring(z.read("3D/3dmodel.model"))
        cfg = ET.fromstring(z.read("Metadata/model_settings.config"))
    objs = {o.get("id"): o for o in modelo.find("m:resources", ns).findall("m:object", ns)}
    itens = modelo.find("m:build", ns).findall("m:item", ns)
    obj_cfgs = {o.get("id"): o for o in cfg.findall("object")}
    saida = []
    for item in itens:
        montagem = objs[item.get("objectid")]
        comps = [c.get("objectid") for c in montagem.find("m:components", ns).findall("m:component", ns)]
        obj_cfg = obj_cfgs.get(item.get("objectid"))
        assert obj_cfg is not None, "objeto do build sem config"
        for c, part in zip(comps, obj_cfg.findall("part")):
            assert part.get("id") == c, "parte fora de ordem"
            malha_xml = objs[c].find("m:mesh", ns)
            n_tri = len(malha_xml.find("m:triangles", ns))
            meta = {m.get("key"): m.get("value") for m in part.findall("metadata")}
            assert int(part.find("mesh_stat").get("face_count")) == n_tri
            if item is itens[0]:
                saida.append((meta["name"], meta["extruder"], n_tri))
    assert len(cfg.find("plate").findall("model_instance")) == len(itens), "placa sem todas as cópias"
    return saida


if __name__ == "__main__":
    dourada = "--paginas-douradas" in sys.argv
    copias = int(sys.argv[sys.argv.index("--copias") + 1]) if "--copias" in sys.argv else 1
    detalhe = "branco" if "--detalhe-branco" in sys.argv else "dourado"
    nome = "biblia_nfc_A1_paginas_douradas" if dourada else "biblia_nfc_A1"
    if copias > 1:
        nome += f"_{copias}x"
    if detalhe == "branco":
        nome += "_preto_branco"
    caminho, partes, tamanho = gerar(os.path.join(AQUI, nome + ".3mf"), paginas_douradas=dourada,
                                     copias=copias, detalhe=detalhe)
    print(caminho, f"{os.path.getsize(caminho) / 1e6:.1f} MB", "peça", np.round(tamanho, 2), f"{copias} cópia(s)")
    for nome_p, ext, n in conferir(caminho):
        print(f"  {nome_p:38s} filamento {ext}  {n} triângulos")
