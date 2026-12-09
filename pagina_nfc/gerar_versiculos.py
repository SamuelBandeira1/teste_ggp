"""
Gera pagina_nfc/versiculos.json, o banco da "Palavra de hoje".

Texto: Bíblia Livre (BLIVRE), © Diego Santos, Mario Sérgio e Marco Teles, 2018.
Licença Creative Commons Atribuição 3.0 Brasil (http://creativecommons.org/licenses/by/3.0/br/):
pode usar, inclusive para vender, desde que cite fonte e autores. A página mostra o crédito no rodapé.

Fonte do arquivo: https://ebible.org/find/details.php?id=porbr2018 (porbr2018_vpl.zip, um versículo por linha).
Rodar: python3 -I pagina_nfc/gerar_versiculos.py caminho/porbr2018_vpl.txt

O que a limpeza faz (e o crédito avisa que o texto foi adaptado):
- tira o título do salmo antes do versículo 1 ("Salmo de Davi: ...");
- tira os colchetes das palavras acrescentadas pelos tradutores ("[vem ]" vira "vem");
- tira aspa solta, que sobra quando a fala começa ou termina em outro versículo;
- corrige dois erros de digitação do arquivo ("todas a vossas", "nem a chamas").
"""
import json
import os
import re
import sys

NOMES = {"JOS": "Josué", "DEU": "Deuteronômio", "NUM": "Números", "PSA": "Salmos", "PRO": "Provérbios",
         "ISA": "Isaías", "JER": "Jeremias", "LAM": "Lamentações", "ZEP": "Sofonias", "MIC": "Miqueias",
         "MAT": "Mateus", "MAR": "Marcos", "LUK": "Lucas", "JOH": "João", "ROM": "Romanos",
         "1CO": "1 Coríntios", "2CO": "2 Coríntios", "GAL": "Gálatas", "PHI": "Filipenses", "COL": "Colossenses",
         "1TH": "1 Tessalonicenses", "2TI": "2 Timóteo", "HEB": "Hebreus", "JAM": "Tiago", "1JO": "1 João",
         "REV": "Apocalipse"}

# Versículos conhecidos, de ânimo e confiança, que fazem sentido sozinhos (frase completa).
REFS = """JOS 1:9; DEU 31:8; NUM 6:24-26; PSA 4:8; PSA 16:11; PSA 23:1; PSA 27:1; PSA 30:5; PSA 34:8; PSA 46:1;
PSA 55:22; PSA 56:3; PSA 91:1; PSA 103:2; PSA 118:24; PSA 119:105; PSA 121:1-2; PSA 136:1; PSA 145:18;
PRO 3:5-6; PRO 16:3; ISA 26:3; ISA 40:31; ISA 41:10; ISA 43:2; JER 29:11; LAM 3:22-23; ZEP 3:17; MIC 6:8;
MAT 5:9; MAT 5:14; MAT 6:33; MAT 6:34; MAT 11:28; MAR 9:23; LUK 1:37; JOH 3:16; JOH 8:12; JOH 14:6;
JOH 14:27; JOH 15:12; JOH 16:33; ROM 8:28; ROM 8:31; ROM 12:12; ROM 15:13; 1CO 13:13; 1CO 16:14;
2CO 12:9; GAL 6:9; PHI 4:6-7; PHI 4:13; PHI 4:19; COL 3:23; 1TH 5:16-18; 2TI 1:7; HEB 11:1; HEB 13:8;
JAM 1:5; 1JO 4:19; REV 21:4"""

# erros de digitação do arquivo original, corrigidos (o crédito avisa que o texto foi adaptado)
ERROS_DE_DIGITACAO = {"todas a vossas": "todas as vossas", "nem a chamas": "nem as chamas"}

TITULO_SALMO = re.compile(r"^(Salmo|Para o regente|Cântico|Oração|Masquil|Mictã|Hino|Canção|Salmo e cântico)[^:]{0,140}:\s+")


def limpar(t, livro, cap, ver):
    t = re.sub(r"^\[\([^\]]*\)\s*\]\s*:\s*", "", t)                 # marca do acróstico: "[(Nun) ] : "
    if livro == "PSA" and ver == 1:
        t = TITULO_SALMO.sub("", t)
    t = re.sub(r"\[([^\]]*?)\s*\]", r"\1", t)                         # palavras acrescentadas
    t = re.sub(r"\s+([,.;:!?])", r"\1", t)
    t = re.sub(r"\s{2,}", " ", t).strip()
    if t.count("”") > t.count("“"):                                   # fala que começou no versículo anterior
        i = t.rfind("”")
        t = t[:i] + t[i + 1:]
    if t.count("“") > t.count("”"):                                   # fala que continua no versículo seguinte
        t = t.replace("“", "", 1)
    t = t.replace("“ ", "“").replace(" ”", "”")
    for errado, certo in ERROS_DE_DIGITACAO.items():
        t = t.replace(errado, certo)
    return t


def main():
    vpl = sys.argv[1]
    texto = {}
    with open(vpl, encoding="utf-8") as f:
        for linha in f:
            m = re.match(r"^(\S+) (\d+):(\d+) (.*)$", linha.rstrip("\n"))
            if m:
                texto[(m.group(1), int(m.group(2)), int(m.group(3)))] = m.group(4)
    banco = []
    for r in REFS.replace("\n", " ").split(";"):
        livro, resto = r.strip().split(" ")
        cap, vs = resto.split(":")
        a, b = (vs.split("-") if "-" in vs else (vs, vs))
        partes = [limpar(texto[(livro, int(cap), v)], livro, int(cap), v) for v in range(int(a), int(b) + 1)]
        t = " ".join(partes)
        if t[-1] not in ".!?”" or not t[0].isupper():
            raise SystemExit(f"{r}: frase incompleta, tire do banco: {t}")
        ref = f"{NOMES[livro]} {cap}:{a}" + (f"-{b}" if b != a else "")
        banco.append({"ref": ref, "texto": t})
    destino = os.path.join(os.path.dirname(os.path.abspath(__file__)), "versiculos.json")
    with open(destino, "w", encoding="utf-8") as f:
        json.dump(banco, f, ensure_ascii=False, indent=0)
    print(f"{len(banco)} versículos em {destino}")


if __name__ == "__main__":
    main()
