"""
Custo de material e tempo de máquina da rodada 4, com o mesmo fatiamento e as mesmas premissas de
fatiar_conceitos.py.

Rodar depois de rodada4.py: python3 clientes/manjar_do_porto/fatiar_rodada4.py
Saída: clientes/manjar_do_porto/rodada4/custo.md
"""
import os

import fatiar_conceitos as fc

AQUI = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    a, g = "rodada4/ancora", "rodada4/leme_gira"
    fc.main({"âncora e mar": {"frente": (a, None), "base": (a, None), "plaqueta": (a, None)},
             "leme que gira": {"frente": (g, None), "leme": (g, None), "cubo": (g, None),
                               "base": (g, None), "plaqueta": (g, None)}},
            os.path.join(AQUI, "rodada4", "custo.md"), titulo="da rodada 4", gerador="fatiar_rodada4.py")
