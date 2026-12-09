"""Exporta STL pelo CadQuery e tira triângulos de área zero.

O CadQuery às vezes deixa um triângulo degenerado onde dois filetes se encontram.
O fatiador costuma consertar sozinho, mas a malha sai aberta. Se o trimesh estiver
instalado, este passo fecha a malha; se não estiver, fica o STL do CadQuery.
"""
import cadquery as cq


def exportar_stl(solido, caminho, tolerance=0.01, angularTolerance=0.08):
    cq.exporters.export(solido, caminho, tolerance=tolerance, angularTolerance=angularTolerance)
    try:
        import trimesh
    except ImportError:
        return None
    m = trimesh.load(caminho)
    m.update_faces(m.nondegenerate_faces())
    m.remove_unreferenced_vertices()
    m.merge_vertices()
    m.export(caminho)
    return m.is_watertight
