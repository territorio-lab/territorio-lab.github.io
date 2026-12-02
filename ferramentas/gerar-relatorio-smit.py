"""Converte o relatório da SMIT em imagens para o flip book (relatorio-smit.html).

Uso (na raiz do projeto; requer `pip install pymupdf`):
  python ferramentas/gerar-relatorio-smit.py "documentos/RELATORIO-DIAGNOSTICO (V.5).pdf" imagens/relatorio-smit > relatorio.json
Depois, cole o conteúdo de relatorio.json no <script id="flipbook-pages">
de relatorio-smit.html.

O PDF tem 56 páginas A4 deitadas, todas simples, diagramadas como livro:
capa sozinha à direita, páginas pares à esquerda e ímpares à direita,
contracapa sozinha. Por isso a sequência é o próprio PDF, sem páginas em
branco. Cada página vira um JPEG de PAGE_W px de largura.
"""
import json, sys, pathlib
import pymupdf

pdf_path, out_dir = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
PAGE_W = 1200                       # largura em px (texto do relatório é miúdo)
out_dir.mkdir(parents=True, exist_ok=True)

seq = []
for i, page in enumerate(pymupdf.open(pdf_path)):
    name = f"p{i + 1:03}.jpg"
    zoom = PAGE_W / page.rect.width
    page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False).save(out_dir / name, jpg_quality=80)
    seq.append(name)

print(json.dumps(seq))
