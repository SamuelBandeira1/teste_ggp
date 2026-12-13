"""
Custo de material e tempo de máquina dos troféus da rodada 3, com o mesmo fatiamento e as mesmas
premissas de fatiar_conceitos.py.

Rodar depois de trofeus.py: python3 clientes/manjar_do_porto/fatiar_trofeus.py
Saída: clientes/manjar_do_porto/trofeus/custo.md
"""
import os

import fatiar_conceitos as fc

AQUI = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    fc.main({"louro e talheres": {"frente": ("trofeus/louro", None), "base": ("trofeus/louro", None)},
             "leme": {"frente": ("trofeus/leme", None), "base": ("trofeus/leme", None)}},
            os.path.join(AQUI, "trofeus", "custo.md"))
