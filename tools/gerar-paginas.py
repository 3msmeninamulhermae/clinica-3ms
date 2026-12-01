#!/usr/bin/env python3
"""
Gera as páginas próprias de especialidade (ex.: /terapia-de-casal/) a partir do index.html.

Cada página é uma cópia do index.html que:
  - abre directamente na secção da especialidade;
  - tem título, descrição e endereço canónico próprios (para o Google);
  - tem como único <h1> o título dessa especialidade.

Sempre que o index.html mudar, correr na raiz do repositório:
    python3 tools/gerar-paginas.py
e publicar as pastas geradas juntamente com o index.html.
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SITE = "https://clinica3ms.pt"

PAGINAS = [
    {
        "id": "esp-casal",
        "slug": "terapia-de-casal",
        "titulo": "Terapia de Casal em Odivelas | Clínica 3m's",
        "descricao": "Terapia de casal em Odivelas (Ramada) e online, com psicólogas clínicas OPP. Comunicação, conflitos, crises e fases de mudança. Marque a primeira consulta.",
    },
    {
        "id": "esp-crianca",
        "slug": "psicologia-infantil-e-adolescentes",
        "titulo": "Psicologia Infantil e de Adolescentes em Odivelas | Clínica 3m's",
        "descricao": "Psicologia clínica da criança e do adolescente em Odivelas (Ramada). Emoções, comportamento, ansiedade, escola e família, com psicólogas clínicas OPP.",
    },
    {
        "id": "esp-aval-tdah",
        "slug": "avaliacao-phda",
        "titulo": "Avaliação de PHDA em Odivelas | Clínica 3m's",
        "descricao": "Avaliação psicológica de PHDA (hiperactividade e défice de atenção) em Odivelas: entrevista clínica, escalas e testes específicos, e orientações para a família e a escola.",
    },
    {
        "id": "esp-parental",
        "slug": "aconselhamento-parental",
        "titulo": "Aconselhamento Parental em Odivelas | Clínica 3m's",
        "descricao": "Aconselhamento psicológico parental em Odivelas (Ramada) e online. Apoio a mães e pais nos desafios da educação, das birras à adolescência.",
    },
]


def subst(texto, antigo, novo, n=1):
    if texto.count(antigo) < n:
        raise SystemExit(f"Não encontrei: {antigo[:80]!r}")
    return texto.replace(antigo, novo, n)


def gerar(base: str, p: dict) -> str:
    url = f"{SITE}/{p['slug']}/"
    h = base
    # Endereços relativos (images/…) continuam a funcionar a partir de uma subpasta
    h = subst(h, "<head>", '<head>\n  <base href="/">')
    h = re.sub(r"<title>.*?</title>", f"<title>{p['titulo']}</title>", h, count=1)
    h = re.sub(r'(<meta name="description" content=")[^"]*(")', rf"\g<1>{p['descricao']}\2", h, count=1)
    h = subst(h, f'<link rel="canonical" href="{SITE}/">', f'<link rel="canonical" href="{url}">')
    h = re.sub(r'(<meta property="og:url" content=")[^"]*(")', rf"\g<1>{url}\2", h, count=1)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*(")', rf"\g<1>{p['titulo']}\2", h, count=1)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*(")', rf"\g<1>{p['descricao']}\2", h, count=1)
    h = re.sub(r'(<meta name="twitter:title" content=")[^"]*(")', rf"\g<1>{p['titulo']}\2", h, count=1)
    h = re.sub(r'(<meta name="twitter:description" content=")[^"]*(")', rf"\g<1>{p['descricao']}\2", h, count=1)

    # A página da especialidade fica activa logo no HTML
    h = subst(h, '<div id="page-home" class="page active">', '<div id="page-home" class="page">')
    h = subst(h, f'<div id="page-{p["id"]}" class="page">', f'<div id="page-{p["id"]}" class="page active">')

    # Único <h1>: o título da especialidade (o da página inicial passa a h2 com o mesmo aspecto)
    h = re.sub(r"<h1([^>]*)>(.*?)</h1>", r"<h2 data-hx\1>\2</h2>", h, count=1, flags=re.S)
    i = h.index(f'id="page-{p["id"]}"')
    j = h.index("<h2 data-hx", i)
    k = h.index("</h2>", j)
    h = h[:j] + "<h1" + h[j + len("<h2 data-hx"):k] + "</h1>" + h[k + len("</h2>"):]

    # Indica ao JavaScript qual a secção inicial
    h = subst(h, "</head>", f'<script>window.__paginaInicial="{p["id"]}";</script>\n</head>')
    return h


def main():
    base = (RAIZ / "index.html").read_text(encoding="utf-8")
    for p in PAGINAS:
        pasta = RAIZ / p["slug"]
        pasta.mkdir(exist_ok=True)
        (pasta / "index.html").write_text(gerar(base, p), encoding="utf-8")
        print(f"/{p['slug']}/  ->  {p['id']}")


if __name__ == "__main__":
    main()
