"""Gera o PDF do currículo e portfólio a partir do index.html.

Imprime o site com o Microsoft Edge em modo headless: cada folha A4 vira uma
página (regras @media print do style.css), com a capa .print-cover na frente.
Os links do PDF apontam para o site publicado, não para arquivos locais.

Requer o pymupdf (pip install pymupdf), usado para comprimir as imagens.

Uso (na raiz do repositório), depois de mudar o index.html ou o style.css:
    py ferramentas/gerar-pdf-portfolio.py

Saída: documentos/aline-tsushima-menezes-curriculo-portfolio.pdf
"""

import re
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SITE = "https://territorio-lab.github.io/"
SAIDA = RAIZ / "documentos" / "aline-tsushima-menezes-curriculo-portfolio.pdf"
EDGE = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
]


def link_absoluto(m: re.Match) -> str:
    url = m.group(1)
    if re.match(r"^(https?:|mailto:|tel:)", url):
        return m.group(0)
    if url.startswith("#"):
        return m.group(0)  # âncoras internas continuam dentro do PDF
    return f'href="{SITE}{url}"'


def main() -> None:
    edge = next((p for p in EDGE if p.exists()), None)
    if edge is None:
        sys.exit("Microsoft Edge não encontrado.")

    html = (RAIZ / "index.html").read_text(encoding="utf-8")
    html = html.replace(' loading="lazy"', "")  # carrega todas as imagens
    html = re.sub(r'href="([^"]*)"', link_absoluto, html)
    html = html.replace('href="https://territorio-lab.github.io/style.css"', 'href="style.css"')

    # A cópia fica na raiz para as imagens e o style.css serem encontrados.
    temp = RAIZ / "_pdf-temp.html"
    temp.write_text(html, encoding="utf-8")
    try:
        with tempfile.TemporaryDirectory() as perfil:
            subprocess.run(
                [
                    str(edge),
                    "--headless=new",
                    "--disable-gpu",
                    "--run-all-compositor-stages-before-draw",
                    "--virtual-time-budget=15000",
                    f"--user-data-dir={perfil}",
                    "--no-pdf-header-footer",
                    f"--print-to-pdf={SAIDA}",
                    temp.as_uri(),
                ],
                check=True,
                capture_output=True,
            )
    finally:
        temp.unlink(missing_ok=True)

    # As imagens entram no tamanho original; reduz para 200 dpi em JPEG.
    import pymupdf

    doc = pymupdf.open(SAIDA)
    doc.rewrite_images(dpi_threshold=220, dpi_target=200, quality=82)
    doc.save(str(SAIDA) + ".tmp", garbage=4, deflate=True)
    doc.close()
    Path(str(SAIDA) + ".tmp").replace(SAIDA)

    print(f"{SAIDA.relative_to(RAIZ)}: {SAIDA.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
