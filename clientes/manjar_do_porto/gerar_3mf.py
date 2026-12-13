"""
Gera os 3MF da placa Manjar do Porto para o Bambu Studio (A1 com AMS lite), no mesmo formato do
3MF da Bíblia NFC (producao/gerar_3mf_bambu.py): um objeto com uma parte por cor, cada parte já
ligada ao filamento.

Filamentos: 1 = preto, 2 = branco, 3 = amarelo, 4 = cinza.
- placa_manjar_frente.3mf: a frente, de face para a mesa (placa texturizada).
- placa_manjar_base.3mf: a base, só preto. Fica em arquivo separado de propósito: na mesma mesa,
  o AMS trocaria de cor em toda camada da base.

Rodar depois de placa_manjar.py: python3 clientes/manjar_do_porto/gerar_3mf.py
"""
import os
import sys
import zipfile
from datetime import date

import numpy as np
import trimesh

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "producao"))
from gerar_3mf_bambu import VERSAO_DECLARADA, CENTRO_MESA, objeto_malha, conferir  # noqa: E402

STL = os.path.join(AQUI, "stl")
ARQUIVOS = {
    "placa_manjar_frente.3mf": [("frente_preto", "frente preto", 1),
                                ("frente_branco_face", "frente branco (face)", 2),
                                ("frente_branco_miolo", "frente branco (miolo)", 2),
                                ("frente_amarelo", "frente amarelo", 3),
                                ("frente_cinza", "frente cinza", 4)],
    "placa_manjar_base.3mf": [("base_preto", "base preto", 1)],
}


def malha(nome):
    m = trimesh.load(os.path.join(STL, f"{nome}.stl"), process=True)
    m.merge_vertices()
    if not m.is_watertight:
        raise SystemExit(f"malha aberta: {nome}")
    return np.asarray(m.vertices), np.asarray(m.faces)


def gerar(saida, partes, titulo):
    malhas = [malha(n) for n, _, _ in partes]
    todos = np.vstack([v for v, _ in malhas])
    minimo, maximo = todos.min(0), todos.max(0)
    centro = (minimo + maximo) / 2
    dx, dy, dz = CENTRO_MESA[0] - centro[0], CENTRO_MESA[1] - centro[1], -minimo[2]
    id_montagem = len(partes) + 1
    hoje = date.today().isoformat()
    cab = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
           'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021">',
           f' <metadata name="Application">BambuStudio-{VERSAO_DECLARADA}</metadata>',
           ' <metadata name="BambuStudio:3mfVersion">1</metadata>',
           f' <metadata name="Title">{titulo}</metadata>',
           f' <metadata name="CreationDate">{hoje}</metadata>',
           f' <metadata name="ModificationDate">{hoje}</metadata>',
           ' <resources>']
    corpo = "".join(objeto_malha(i + 1, v, f) for i, (v, f) in enumerate(malhas))
    comps = "".join(f'    <component objectid="{i + 1}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n' for i in range(len(partes)))
    montagem = f'  <object id="{id_montagem}" type="model">\n   <components>\n{comps}   </components>\n  </object>\n'
    item = f"1 0 0 0 1 0 0 0 1 {dx:.4f} {dy:.4f} {dz:.4f}"
    fim = [' </resources>', ' <build>', f'  <item objectid="{id_montagem}" transform="{item}" printable="1"/>',
           ' </build>', '</model>', '']
    modelo = "\n".join(cab) + "\n" + corpo + montagem + "\n".join(fim)

    cfg = ['<?xml version="1.0" encoding="UTF-8"?>', '<config>', f'  <object id="{id_montagem}">',
           f'    <metadata key="name" value="{titulo}"/>', '    <metadata key="extruder" value="1"/>',
           f'    <metadata face_count="{sum(len(f) for _, f in malhas)}"/>']
    for i, ((_, rotulo, ext), (_, f)) in enumerate(zip(partes, malhas)):
        cfg += [f'    <part id="{i + 1}" subtype="normal_part">', f'      <metadata key="name" value="{rotulo}"/>',
                '      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>',
                f'      <metadata key="extruder" value="{ext}"/>',
                f'      <mesh_stat face_count="{len(f)}" edges_fixed="0" degenerate_facets="0" facets_removed="0" '
                'facets_reversed="0" backwards_edges="0"/>', '    </part>']
    cfg += ['  </object>', '  <plate>', '    <metadata key="plater_id" value="1"/>',
            '    <metadata key="plater_name" value=""/>', '    <metadata key="locked" value="false"/>',
            '    <model_instance>', f'      <metadata key="object_id" value="{id_montagem}"/>',
            '      <metadata key="instance_id" value="0"/>', '      <metadata key="identify_id" value="101"/>',
            '    </model_instance>', '  </plate>', '  <assemble>',
            f'   <assemble_item object_id="{id_montagem}" instance_id="0" transform="{item}" offset="0 0 0" />',
            '  </assemble>', '</config>', '']
    tipos = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
             ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
             ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
             ' <Default Extension="png" ContentType="image/png"/>\n</Types>\n')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
            ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n</Relationships>\n')
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", tipos)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", modelo)
        z.writestr("Metadata/model_settings.config", "\n".join(cfg))
    return maximo - minimo


if __name__ == "__main__":
    for nome, partes in ARQUIVOS.items():
        caminho = os.path.join(AQUI, nome)
        tam = gerar(caminho, partes, nome.replace(".3mf", ""))
        print(caminho, f"{os.path.getsize(caminho) / 1e6:.1f} MB", "tamanho", np.round(tam, 1))
        for n, ext, tri in conferir(caminho):
            print(f"  {n:24s} filamento {ext}  {tri} triângulos")
