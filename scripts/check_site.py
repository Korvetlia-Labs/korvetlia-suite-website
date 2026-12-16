#!/usr/bin/env python3
"""Valida o site estatico: estrutura, links locais, acessibilidade basica.

Sem dependencias externas. Roda no CI e localmente:

    python3 scripts/check_site.py
"""
from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PAGINAS = ["index.html", "privacidade.html", "404.html"]
EXTERNOS_PERMITIDOS = ("https://github.com/Korvetlia-Labs",)

erros: list[str] = []


class Coletor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.titulo = ""
        self._em_titulo = False
        self.metas: dict[str, str] = {}
        self.ids: list[str] = []
        self.links: list[tuple[str, str]] = []  # (tag, url)
        self.imgs: list[tuple[str | None, str | None]] = []
        self.scripts: list[str] = []
        self.lang: str | None = None
        self.h1 = 0
        self._em_h1 = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "title":
            self._em_titulo = True
        if tag == "h1":
            self.h1 += 1
        if a.get("id"):
            self.ids.append(a["id"])
        if tag in ("a", "link") and a.get("href"):
            self.links.append((tag, a["href"]))
        if tag in ("img", "script") and a.get("src"):
            self.links.append((tag, a["src"]))
        if tag == "img":
            self.imgs.append((a.get("src"), a.get("alt")))
        if tag == "script":
            self.scripts.append(a.get("src", ""))
        if tag == "meta" and a.get("name") and a.get("content"):
            self.metas[a["name"]] = a["content"]
        if tag == "meta" and a.get("property") and a.get("content"):
            self.metas[a["property"]] = a["content"]

    def handle_endtag(self, tag):
        if tag == "title":
            self._em_titulo = False

    def handle_data(self, data):
        if self._em_titulo:
            self.titulo += data


def local_de(url: str) -> Path | None:
    if url.startswith(("#", "mailto:", "tel:", "javascript:")):
        return None
    if re.match(r"^[a-z]+://", url):
        return None
    caminho = url.split("#", 1)[0].split("?", 1)[0]
    if not caminho:
        return None
    return (RAIZ / caminho).resolve()


for nome in PAGINAS:
    arquivo = RAIZ / nome
    if not arquivo.exists():
        erros.append(f"{nome}: arquivo nao existe")
        continue
    coletor = Coletor()
    coletor.feed(arquivo.read_text(encoding="utf-8"))
    coletor.close()

    if not coletor.lang:
        erros.append(f"{nome}: <html> sem lang")
    if not coletor.titulo.strip():
        erros.append(f"{nome}: sem <title>")
    if "description" not in coletor.metas:
        erros.append(f"{nome}: sem meta description")
    if coletor.h1 != 1:
        erros.append(f"{nome}: esperado exatamente 1 <h1>, encontrado {coletor.h1}")
    duplicados = {i for i in coletor.ids if coletor.ids.count(i) > 1}
    if duplicados:
        erros.append(f"{nome}: ids duplicados: {sorted(duplicados)}")

    for src, alt in coletor.imgs:
        if alt is None:
            erros.append(f"{nome}: imagem sem atributo alt ({src})")

    for tag, url in coletor.links:
        destino = local_de(url)
        if destino is None:
            continue
        if not destino.exists():
            erros.append(f"{nome}: link local quebrado <{tag}> -> {url}")
        if destino.suffix == ".html" and "#" in url:
            alvo = url.split("#", 1)[1]
            if alvo:
                texto = destino.read_text(encoding="utf-8")
                if f'id="{alvo}"' not in texto:
                    erros.append(f"{nome}: ancora inexistente #{alvo} em {url}")

    for src in coletor.scripts:
        if re.match(r"^[a-z]+://", src or ""):
            erros.append(f"{nome}: script externo nao permitido: {src}")

# Arquivos auxiliares
for aux in ["robots.txt", "sitemap.xml", "site.webmanifest", ".nojekyll"]:
    if not (RAIZ / aux).exists():
        erros.append(f"arquivo auxiliar ausente: {aux}")

try:
    json.loads((RAIZ / "site.webmanifest").read_text(encoding="utf-8"))
except (FileNotFoundError, json.JSONDecodeError) as exc:
    erros.append(f"site.webmanifest invalido: {exc}")

# Nenhum segredo/chave deve ser publicado no site
padroes_proibidos = [
    re.compile(r"BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
]
for arquivo in RAIZ.rglob("*"):
    if not arquivo.is_file() or ".git" in arquivo.parts:
        continue
    if arquivo.suffix.lower() in {".png", ".ico"}:
        continue
    try:
        texto = arquivo.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        continue
    for padrao in padroes_proibidos:
        if padrao.search(texto):
            erros.append(f"{arquivo.relative_to(RAIZ)}: possivel segredo ({padrao.pattern})")

if erros:
    print("FALHOU:")
    for erro in erros:
        print(f" - {erro}")
    sys.exit(1)

print(f"OK: {len(PAGINAS)} paginas, links locais, acessibilidade basica e segredos verificados.")
