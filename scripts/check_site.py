#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validação estática do site institucional KORVETLIA SUITE.

Somente biblioteca padrão do Python (sem pip, sem Node).
Uso:
    python3 scripts/check_site.py

Verifica:
  1. Arquivos e páginas obrigatórias do repositório
  2. Estrutura de cada página (lang, viewport, SEO, Open Graph, landmarks)
  3. Títulos e descrições únicos
  4. Links internos, âncoras, imagens e recursos locais (sem CDN/terceiros)
  5. Navegação, rodapé, aviso de licença, e-mail oficial e marca
  6. Conteúdo: sem lorem ipsum, sem alegações falsas, sem preços inventados
  7. Placeholders de capturas de tela reais (SCREENSHOTS:START/END)
  8. Acessibilidade estática (h1 único, hierarquia de títulos, nomes acessíveis, skip link)
  9. Segurança (sem JS inline, sem handlers inline, sem URLs javascript:, CSP-friendly)
 10. Tokens da marca no CSS, ausência de recursos externos em CSS/JS
 11. robots.txt, site.webmanifest, sitemap.xml (ausente ou válido) e JSON-LD
 12. Workflow de validação e deploy automático no GitHub Pages (push main) e remoção de artefatos antigos
"""
from __future__ import annotations

import ast
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

EMAIL = "jonathandebritolabs@gmail.com"
LICENSE_NOTICE = "PROPRIETARY SOFTWARE — ALL RIGHTS RESERVED."
BRAND = "KORVETLIA SUITE"
COMMERCIAL_PHRASE = "Preço e condições comerciais definidos mediante negociação. Solicite uma proposta personalizada."
OLD_COMMERCIAL_PHRASE = "Licenciamento e condições comerciais definidos mediante negociação. Solicite uma proposta comercial."

REQUIRED_PAGES = [
    "index.html", "sobre.html", "funcionalidades.html", "crm.html", "erp.html",
    "financeiro.html", "comercial.html", "estoque.html", "dashboards.html",
    "calculadoras.html", "compatibilidade.html", "offline.html", "licenciamento.html",
    "faq.html", "documentacao.html", "suporte.html", "privacidade.html", "termos.html",
    "404.html",
]
CORE_PAGES = [p for p in REQUIRED_PAGES if p != "404.html"]
SCREENSHOT_PAGES = ["index.html", "funcionalidades.html", "dashboards.html", "licenciamento.html"]
MODULE_PAGES = ["crm.html", "erp.html", "financeiro.html", "comercial.html", "estoque.html", "dashboards.html", "calculadoras.html"]

HEADER_REQUIRED_LINKS = [
    "index.html", "funcionalidades.html", "compatibilidade.html", "licenciamento.html",
    "documentacao.html", "suporte.html",
] + MODULE_PAGES

FOOTER_REQUIRED_LINKS = CORE_PAGES

REQUIRED_REPO_FILES = [
    "README.md", "CHANGELOG.md", "ROADMAP.md", "LICENSE-PROPRIETARIA.md", ".gitignore", ".nojekyll",
    "robots.txt", "site.webmanifest", "index.html", "404.html",
    "assets/css/styles.css", "assets/js/main.js",
    "assets/img/favicon.ico", "assets/img/favicon.png", "assets/img/apple-touch-icon.png",
    "assets/img/icon-192.png", "assets/img/icon-512.png",
    "assets/img/brand/logo-com-tipografia.png", "assets/img/brand/logo-sem-tipografia.png",
    "assets/img/brand/tokens.json",
    "docs/IDENTIDADE-VISUAL.md", "docs/CONTEUDO-E-COMPLIANCE.md", "docs/PLANEJAMENTO.md",
    ".github/workflows/validate.yml", "scripts/check_site.py",
]

FORBIDDEN_REPO_PATHS = [
    ".github/workflows/pages.yml", ".github/workflows/deploy.yml", ".github/workflows/gh-pages.yml",
    "CNAME", "assets/css/style.css",
]

LOCAL_EXTS = (".html", ".css", ".js", ".png", ".jpg", ".jpeg", ".webp", ".svg", ".ico", ".json", ".webmanifest", ".txt", ".xml", ".md", ".pdf")

FAKE_CLAIMS = [
    r"milhares de clientes", r"milh[õo]es de clientes", r"l[íi]der de mercado", r"l[íi]der mundial",
    r"certificad[oa]s?", r"certifica[çc][ãa]o", r"premiad[oa]s?", r"pr[êe]mios?", r"depoimentos?",
    r"5 estrelas", r"nota 5", r"n[ºo°]\s*1\b", r"n[úu]mero 1\b", r"melhor do mercado",
    r"garantia de resultado", r"100% seguro", r"aprovado por", r"parceiro oficial", r"iso 9001",
    r"impulsionado por ia", r"intelig[êe]ncia artificial", r"clientes ativos", r"empresas atendidas",
    r"usu[áa]rios ativos", r"recomendado por", r"top \d+", r"empresa l[íi]der", r"l[íi]der em",
]

LOREM_PATTERNS = [r"lorem ipsum", r"dolor sit amet", r"consectetur adipiscing", r"sed do eiusmod"]

PLACEHOLDER_PATTERNS = [r"\bTODO\b", r"\bTBD\b", r"\bFIXME\b", r"lorem ipsum", r"texto de exemplo", r"insira aqui"]

VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
EXTERNAL_RE = re.compile(r"^(?:https?:)?//", re.I)
# Únicos links externos permitidos: assets oficiais da GitHub Release do produto
# (downloads reais/hashes verificáveis). Scripts, imagens, CSS e outros domínios
# continuam proibidos.
ALLOWED_EXTERNAL_LINK_PREFIXES = (
    "https://github.com/Korvetlia-Labs/korvetlia-suite/releases/tag/",
    "https://github.com/Korvetlia-Labs/korvetlia-suite/releases/download/",
    "https://github.com/Korvetlia-Labs/korvetlia-suite",
)
JS_BAD_PATTERNS = [
    r"\bfetch\s*\(", r"XMLHttpRequest", r"sendBeacon", r"document\.cookie", r"localStorage", r"sessionStorage",
    r"indexedDB", r"WebSocket", r"EventSource", r"eval\s*\(", r"innerHTML", r"outerHTML", r"document\.write",
    r"https?://", r"google-analytics", r"googletagmanager", r"gtag\s*\(", r"\bfbq\s*\(", r"hotjar", r"clarity",
    r"plausible", r"matomo", r"segment\.", r"mixpanel", r"amplitude", r"posthog",
]


# ---------------------------------------------------------------------------
# Mini DOM em Python puro
# ---------------------------------------------------------------------------
class Node:
    __slots__ = ("tag", "attrs", "children", "parent", "line")

    def __init__(self, tag, attrs=None, parent=None, line=0):
        self.tag = tag
        self.attrs = dict(attrs or {})
        self.children = []
        self.parent = parent
        self.line = line

    def elements(self):
        for child in self.children:
            if isinstance(child, Node):
                yield child
                yield from child.elements()

    def find_all(self, tag=None, **attrs):
        result = []
        for el in self.elements():
            if tag is not None and el.tag != tag:
                continue
            ok = True
            for key, value in attrs.items():
                key = key.rstrip("_").replace("_", "-")
                if key == "class":
                    if value not in el.attrs.get("class", "").split():
                        ok = False
                        break
                elif el.attrs.get(key) != value:
                    ok = False
                    break
            if ok:
                result.append(el)
        return result

    def find(self, tag=None, **attrs):
        found = self.find_all(tag, **attrs)
        return found[0] if found else None

    def text(self):
        parts = []
        for child in self.children:
            if isinstance(child, str):
                parts.append(child)
            elif child.tag not in ("script", "style", "template"):
                parts.append(" " + child.text() + " ")
        return " ".join("".join(parts).split())

    def visible_text(self):
        """Texto visível para pessoas: ignora subárvores aria-hidden, scripts e estilos."""
        parts = []

        def walk(node):
            if node.attrs.get("aria-hidden") == "true":
                return
            if node.tag in ("script", "style", "template", "noscript"):
                return
            for child in node.children:
                if isinstance(child, str):
                    parts.append(child)
                else:
                    walk(child)

        walk(self)
        return " ".join("".join(parts).split())

    def raw_text(self):
        parts = []
        for child in self.children:
            if isinstance(child, str):
                parts.append(child)
            else:
                parts.append(child.raw_text())
        return "".join(parts)


class DomParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.doc = Node("#document")
        self.stack = [self.doc]

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        node = Node(tag, [(k.lower(), v if v is not None else "") for k, v in attrs], self.stack[-1], self.getpos()[0])
        self.stack[-1].children.append(node)
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        tag = tag.lower()
        node = Node(tag, [(k.lower(), v if v is not None else "") for k, v in attrs], self.stack[-1], self.getpos()[0])
        self.stack[-1].children.append(node)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in VOID_TAGS:
            return
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def parse_html(text):
    parser = DomParser()
    parser.feed(text)
    parser.close()
    return parser.doc


def accessible_name(node, doc):
    for attr in ("aria-label", "title"):
        value = (node.attrs.get(attr) or "").strip()
        if value:
            return value
    labelledby = (node.attrs.get("aria-labelledby") or "").strip()
    if labelledby:
        chunks = []
        for ident in labelledby.split():
            target = None
            for el in doc.elements():
                if el.attrs.get("id") == ident:
                    target = el
                    break
            if target is not None:
                chunks.append(target.text())
        name = " ".join(chunks).strip()
        if name:
            return name

    parts = []

    def walk(n):
        if n.attrs.get("aria-hidden") == "true":
            return
        if n.tag in ("script", "style", "template"):
            return
        if n.tag == "img":
            parts.append(n.attrs.get("alt", ""))
            return
        if n.tag == "svg":
            title = n.find("title")
            if title is not None:
                parts.append(title.text())
            return
        for child in n.children:
            if isinstance(child, str):
                parts.append(child)
            else:
                walk(child)

    for child in node.children:
        if isinstance(child, str):
            parts.append(child)
        else:
            walk(child)
    return " ".join("".join(parts).split())


# ---------------------------------------------------------------------------
# Relatório
# ---------------------------------------------------------------------------
class Report:
    def __init__(self):
        self.sections = []
        self.current = None
        self.failures = []

    def start(self, title):
        self.current = {"title": title, "checks": 0, "fails": 0}
        self.sections.append(self.current)

    def check(self, condition, ok_msg=None, fail_msg=None):
        self.current["checks"] += 1
        if condition:
            return True
        self.current["fails"] += 1
        self.failures.append(f"[{self.current['title']}] {fail_msg or ok_msg or 'falha'}")
        return False

    @property
    def total_checks(self):
        return sum(s["checks"] for s in self.sections)

    @property
    def total_fails(self):
        return sum(s["fails"] for s in self.sections)


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        return {"__error__": str(exc)}


def main():
    rep = Report()
    html_files = sorted(ROOT.glob("*.html"))
    raw = {p.name: p.read_text(encoding="utf-8") for p in html_files}
    doms = {name: parse_html(text) for name, text in raw.items()}

    print("KORVETLIA SUITE — validação do site institucional estático")
    print(f"Diretório: {ROOT}")
    print(f"Páginas HTML encontradas: {len(raw)}")
    print(f"Páginas obrigatórias: {len(REQUIRED_PAGES)}")

    # ------------------------------------------------------------------
    rep.start("1. Estrutura e arquivos do repositório")
    for rel in REQUIRED_PAGES:
        rep.check((ROOT / rel).is_file(), fail_msg=f"página obrigatória ausente: {rel}")
    for rel in REQUIRED_REPO_FILES:
        rep.check((ROOT / rel).is_file(), fail_msg=f"arquivo obrigatório ausente: {rel}")
    for rel in FORBIDDEN_REPO_PATHS:
        rep.check(not (ROOT / rel).exists(), fail_msg=f"arquivo antigo/proibido ainda presente: {rel}")
    extra_html = sorted(set(raw) - set(REQUIRED_PAGES))
    rep.check(not extra_html, fail_msg=f"páginas HTML não previstas: {', '.join(extra_html)}")
    for rel in ("docs/CONTEUDO-E-COMPLIANCE.md", "docs/PLANEJAMENTO.md", "README.md", "CHANGELOG.md", "ROADMAP.md", "LICENSE-PROPRIETARIA.md"):
        path = ROOT / rel
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        rep.check(len(text.strip()) >= 400, fail_msg=f"documento ausente ou raso demais ({len(text)} caracteres): {rel}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8").lower() if (ROOT / "README.md").is_file() else ""
    for term in ("python3 -m http.server", "python3 scripts/check_site.py", "screenshots:start", "sitemap", "proprietary software", "jonathandebritolabs@gmail.com"):
        rep.check(term in readme, fail_msg=f"README.md não menciona: {term}")

    # ------------------------------------------------------------------
    rep.start("2. Head, SEO e metadados por página")
    titles = {}
    descs = {}
    for name in sorted(raw):
        doc = doms[name]
        html_el = doc.find("html")
        head = doc.find("head")
        rep.check(html_el is not None and html_el.attrs.get("lang") == "pt-BR", fail_msg=f"{name}: lang='pt-BR' ausente")
        title_el = doc.find("title")
        title = title_el.text() if title_el is not None else ""
        titles.setdefault(title.strip().lower(), []).append(name)
        rep.check(len(title.strip()) >= 15, fail_msg=f"{name}: title ausente ou curto demais")
        desc_el = head.find("meta", name="description") if head else None
        desc = (desc_el.attrs.get("content", "") if desc_el else "").strip()
        descs.setdefault(desc.lower(), []).append(name)
        rep.check(55 <= len(desc) <= 170, fail_msg=f"{name}: meta description com {len(desc)} caracteres (esperado 55–170)")
        vp = head.find("meta", name="viewport") if head else None
        rep.check(vp is not None and "width=device-width" in vp.attrs.get("content", "") and "initial-scale=1" in vp.attrs.get("content", ""), fail_msg=f"{name}: meta viewport ausente/incorreto")
        rep.check(head is not None and head.find("meta", charset="utf-8") is not None, fail_msg=f"{name}: meta charset utf-8 ausente")
        tc = head.find("meta", name="theme-color") if head else None
        rep.check(tc is not None and tc.attrs.get("content", "").upper() == "#0A0B0E", fail_msg=f"{name}: theme-color #0A0B0E ausente")
        for prop in ("og:type", "og:locale", "og:site_name", "og:title", "og:description", "og:image"):
            m = head.find("meta", property=prop) if head else None
            rep.check(m is not None and bool(m.attrs.get("content", "").strip()), fail_msg=f"{name}: {prop} ausente")
        og_locale = head.find("meta", property="og:locale") if head else None
        rep.check(og_locale is not None and og_locale.attrs.get("content") == "pt_BR", fail_msg=f"{name}: og:locale deve ser pt_BR")
        og_img = head.find("meta", property="og:image") if head else None
        og_img_src = og_img.attrs.get("content", "") if og_img is not None else ""
        rep.check(bool(og_img_src) and not EXTERNAL_RE.match(og_img_src) and (ROOT / og_img_src).is_file(), fail_msg=f"{name}: og:image deve ser logotipo local existente")
        # Sem domínio inventado / canonical externo
        for m in head.find_all("meta") if head else []:
            prop = m.attrs.get("property", "") + m.attrs.get("name", "")
            if prop in ("og:url", "canonical"):
                rep.check(False, fail_msg=f"{name}: {prop} não deve ser definido sem domínio oficial")
        for l in head.find_all("link") if head else []:
            rep.check(l.attrs.get("rel") != "canonical", fail_msg=f"{name}: link canonical não deve existir sem domínio oficial")
        # Recursos locais obrigatórios
        rep.check(any(l.attrs.get("href") == "assets/css/styles.css" for l in (head.find_all("link") if head else [])), fail_msg=f"{name}: não referencia assets/css/styles.css")
        rep.check(any(s.attrs.get("src") == "assets/js/main.js" for s in (head.find_all("script") if head else [])), fail_msg=f"{name}: não referencia assets/js/main.js")
        rep.check(head is not None and any(l.attrs.get("rel") == "icon" and "favicon" in l.attrs.get("href", "") for l in head.find_all("link")), fail_msg=f"{name}: favicon ausente no head")
        rep.check(head is not None and any(l.attrs.get("rel") == "apple-touch-icon" for l in head.find_all("link")), fail_msg=f"{name}: apple-touch-icon ausente no head")
        rep.check(head is not None and any(l.attrs.get("rel") == "manifest" for l in head.find_all("link")), fail_msg=f"{name}: manifest ausente no head")
    for title, names in titles.items():
        rep.check(len(names) == 1, fail_msg=f"title duplicado ({', '.join(names)}): {title[:60]}")
    for desc, names in descs.items():
        if desc:
            rep.check(len(names) == 1, fail_msg=f"meta description duplicada ({', '.join(names)})")
    rep.check(all(descs.keys()), fail_msg="há página sem meta description")

    # ------------------------------------------------------------------
    rep.start("3. Landmarks, navegação, rodapé e marca")
    for name in sorted(raw):
        doc = doms[name]
        body = doc.find("body")
        header = doc.find("header")
        footer = doc.find("footer")
        mains = doc.find_all("main")
        rep.check(header is not None and footer is not None, fail_msg=f"{name}: header/footer ausentes")
        rep.check(len(mains) == 1 and mains[0].attrs.get("id") == "conteudo", fail_msg=f"{name}: deve haver exatamente um <main id='conteudo'>")
        rep.check(len(doc.find_all("h1")) == 1, fail_msg=f"{name}: deve haver exatamente um <h1>")
        if not (body and header and footer and mains):
            continue

        # Skip link
        first_link = body.find("a")
        rep.check(first_link is not None and first_link.attrs.get("href") == "#conteudo" and "skip-link" in first_link.attrs.get("class", ""), fail_msg=f"{name}: skip link para #conteudo deve ser o primeiro link")
        rep.check("Pular para o conteúdo" in (first_link.text() if first_link is not None else ""), fail_msg=f"{name}: skip link sem texto compreensível")

        # Header: marca + menu + botão móvel
        nav = header.find("nav")
        rep.check(nav is not None and nav.attrs.get("id") == "menu-principal" and bool(nav.attrs.get("aria-label")), fail_msg=f"{name}: <nav id='menu-principal' aria-label> ausente no header")
        toggle = header.find("button", **{"class": "nav-toggle"})
        rep.check(toggle is not None and toggle.attrs.get("aria-controls") == "menu-principal" and toggle.attrs.get("aria-expanded") in ("true", "false") and bool(toggle.attrs.get("aria-label")), fail_msg=f"{name}: botão do menu móvel sem aria-controls/aria-expanded/aria-label")
        brand_links = [a for a in header.find_all("a") if "brand" in a.attrs.get("class", "").split()]
        rep.check(bool(brand_links) and any(a.attrs.get("href") == "index.html" for a in brand_links), fail_msg=f"{name}: link da marca para index.html ausente no header")
        brand_imgs = header.find_all("img")
        rep.check(bool(brand_imgs), fail_msg=f"{name}: logotipo ausente no header")

        header_hrefs = {a.attrs.get("href", "") for a in header.find_all("a")}
        missing_header = [h for h in HEADER_REQUIRED_LINKS if h not in header_hrefs]
        rep.check(not missing_header, fail_msg=f"{name}: links obrigatórios ausentes no header: {', '.join(missing_header)}")
        submenu = header.find("ul", id="submenu-modulos")
        rep.check(submenu is not None, fail_msg=f"{name}: submenu de módulos ausente")
        if submenu is not None:
            sub_hrefs = {a.attrs.get("href", "") for a in submenu.find_all("a")}
            missing_sub = [h for h in MODULE_PAGES if h not in sub_hrefs]
            rep.check(not missing_sub, fail_msg=f"{name}: módulos ausentes no submenu: {', '.join(missing_sub)}")

        # Rodapé: links, aviso de licença, e-mail oficial, marca
        footer_hrefs = {a.attrs.get("href", "") for a in footer.find_all("a")}
        missing_footer = [h for h in FOOTER_REQUIRED_LINKS if h not in footer_hrefs]
        rep.check(not missing_footer, fail_msg=f"{name}: links ausentes no rodapé: {', '.join(missing_footer)}")
        footer_text = footer.text()
        rep.check(LICENSE_NOTICE in footer_text, fail_msg=f"{name}: aviso de licença oficial ausente no rodapé")
        rep.check(EMAIL in footer_text, fail_msg=f"{name}: e-mail oficial ausente no rodapé")
        rep.check(BRAND in footer_text, fail_msg=f"{name}: nome oficial KORVETLIA SUITE ausente no rodapé")
        footer_imgs = footer.find_all("img")
        rep.check(any("logo-com-tipografia.png" in i.attrs.get("src", "") for i in footer_imgs), fail_msg=f"{name}: rodapé deve exibir o logotipo com tipografia")
        rep.check("data-year" in raw[name] and re.search(r"<span data-year>\d{4}</span>", raw[name]) is not None, fail_msg=f"{name}: ano corrente (data-year) ausente no rodapé")
        for target in ("privacidade.html", "termos.html", "suporte.html"):
            rep.check(target in footer_hrefs, fail_msg=f"{name}: rodapé sem link para {target}")
        rep.check(any(a.attrs.get("href", "").startswith("mailto:" + EMAIL) for a in mains[0].find_all("a")) or EMAIL in mains[0].text(), fail_msg=f"{name}: e-mail oficial ausente no conteúdo principal")

    # Página inicial: logotipo com tipografia no hero
    idx = doms.get("index.html")
    if idx is not None:
        hero_imgs = [i.attrs.get("src", "") for i in idx.find_all("img") if "hero-emblem" in (i.parent.attrs.get("class", "") if i.parent else "")]
        rep.check(any("logo-com-tipografia.png" in s for s in hero_imgs), fail_msg="index.html: hero deve exibir o logotipo oficial com tipografia")

    # ------------------------------------------------------------------
    rep.start("4. Links, âncoras, imagens e recursos locais")
    graph = {}
    for name in sorted(raw):
        doc = doms[name]
        page_dir = (ROOT / name).parent
        ids = [el.attrs["id"] for el in doc.elements() if el.attrs.get("id")]
        dup_ids = sorted({i for i in ids if ids.count(i) > 1})
        rep.check(not dup_ids, fail_msg=f"{name}: ids duplicados: {', '.join(dup_ids)}")
        id_set = set(ids)
        hrefs = set()
        for el in doc.elements():
            for attr in ("href", "src", "action", "poster", "data", "srcset"):
                value = el.attrs.get(attr)
                if value is None:
                    continue
                value = value.strip()
                lower = value.lower()
                # Handlers e esquemas perigosos
                rep.check(not any(k.startswith("on") for k in el.attrs), fail_msg=f"{name}: handler inline '{' '.join(k for k in el.attrs if k.startswith('on'))}' em <{el.tag}>")
                rep.check("javascript:" not in lower, fail_msg=f"{name}: URL javascript: em <{el.tag}>")
                if attr in ("srcset",):
                    rep.check(not value, fail_msg=f"{name}: srcset não esperado em <{el.tag}>")
                    continue
                if value == "" and attr in ("href",):
                    continue
                if lower.startswith(("mailto:", "tel:")):
                    rep.check(attr == "href" and el.tag == "a", fail_msg=f"{name}: {lower.split(':')[0]}: usado fora de <a href>")
                    continue
                if value.startswith("#"):
                    if len(value) > 1:
                        rep.check(value[1:] in id_set, fail_msg=f"{name}: âncora quebrada {value}")
                    continue
                is_external = bool(EXTERNAL_RE.match(value))
                allowed_external = is_external and attr == "href" and el.tag == "a" and value.startswith(ALLOWED_EXTERNAL_LINK_PREFIXES)
                rep.check((not is_external) or allowed_external, fail_msg=f"{name}: recurso/link externo não permitido em <{el.tag} {attr}='{value[:70]}'>")
                if is_external:
                    continue
                if el.tag == "a":
                    path_part = value.split("#", 1)[0].split("?", 1)[0]
                    fragment = value.split("#", 1)[1] if "#" in value else ""
                    if not path_part:
                        continue
                    decoded = unquote(path_part)
                    target = (page_dir / decoded).resolve()
                    exists = target.is_file() or ((target / "index.html").is_file() if target.is_dir() else False)
                    rep.check(exists, fail_msg=f"{name}: link interno quebrado -> {value}")
                    if exists and fragment and target.suffix == ".html":
                        target_text = raw.get(target.name)
                        if target_text is not None:
                            rep.check(f'id="{fragment}"' in target_text, fail_msg=f"{name}: âncora {fragment} não existe em {target.name}")
                    if exists and target.suffix == ".html":
                        hrefs.add(target.name)
                elif el.tag in ("link", "script", "img", "source", "iframe", "embed"):
                    path_part = value.split("#", 1)[0].split("?", 1)[0]
                    if not path_part:
                        continue
                    target = (page_dir / unquote(path_part)).resolve()
                    rep.check(target.is_file(), fail_msg=f"{name}: recurso local não encontrado <{el.tag} {attr}='{value}'>")
        graph[name] = hrefs
        # Imagens: alt não vazio e dimensões explícitas
        for img in doc.find_all("img"):
            src = img.attrs.get("src", "")
            alt = img.attrs.get("alt", "").strip()
            rep.check(bool(src) and (page_dir / src).is_file(), fail_msg=f"{name}: <img> sem arquivo existente: {src or '(sem src)'}")
            rep.check(bool(alt), fail_msg=f"{name}: <img> sem alt não vazio: {src}")
            rep.check(bool(img.attrs.get("width")) and bool(img.attrs.get("height")), fail_msg=f"{name}: <img> sem width/height explícitos: {src}")
            rep.check(not re.search(r"\.(png|jpe?g|webp|svg|gif|ico)$", alt, re.I), fail_msg=f"{name}: alt parece nome de arquivo: {alt}")
            rep.check(not EXTERNAL_RE.match(src), fail_msg=f"{name}: imagem externa não permitida: {src}")
        # Imagens decorativas de mockups devem estar ocultas para tecnologias assistivas
        for box in doc.find_all(**{"class": "mock"}):
            rep.check(box.attrs.get("aria-hidden") == "true", fail_msg=f"{name}: composição .mock deve ter aria-hidden='true'")
        for box in doc.find_all(**{"class": "sheet-mock"}):
            rep.check(box.attrs.get("aria-hidden") == "true", fail_msg=f"{name}: composição .sheet-mock deve ter aria-hidden='true'")

    # Alcançabilidade a partir de index.html
    seen, queue = {"index.html"}, ["index.html"]
    while queue:
        cur = queue.pop(0)
        for nxt in graph.get(cur, ()):
            if nxt in graph and nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    unreachable = [p for p in CORE_PAGES if p not in seen]
    rep.check(not unreachable, fail_msg=f"páginas não alcançáveis a partir de index.html: {', '.join(unreachable)}")

    # ------------------------------------------------------------------
    rep.start("5. Conteúdo: sem lorem, sem alegações falsas, sem preços inventados")
    for name in sorted(raw):
        doc = doms[name]
        body = doc.find("body")
        if body is None:
            continue
        whole = raw[name].lower()
        visible = body.visible_text()
        visible_low = visible.lower()
        for pat in LOREM_PATTERNS:
            rep.check(re.search(pat, whole) is None, fail_msg=f"{name}: texto lorem ipsum detectado ({pat})")
        for pat in PLACEHOLDER_PATTERNS:
            rep.check(re.search(pat, raw[name]) is None, fail_msg=f"{name}: marcador de rascunho detectado ({pat})")
        for pat in FAKE_CLAIMS:
            m = re.search(pat, visible_low)
            rep.check(m is None, fail_msg=f"{name}: alegação proibida no texto visível: '{m.group(0) if m else pat}'")
        # Preços inventados no texto visível (mockups com aria-hidden são ignorados)
        m = re.search(r"R\$\s*\d", visible)
        rep.check(m is None, fail_msg=f"{name}: valor em R$ com número no texto visível (mockups devem ser aria-hidden): '{m.group(0) if m else ''}'")
        for pat in (r"a partir de r\$", r"por apenas", r"somente r\$", r"assinatura mensal", r"plano (b[áa]sico|starter|pro|enterprise|premium)"):
            rep.check(re.search(pat, visible_low) is None, fail_msg=f"{name}: indício de preço/plano inventado ({pat})")
        rep.check("lorem" not in whole and "ipsum" not in whole, fail_msg=f"{name}: lorem ipsum no HTML")
        # Conteúdo real mínimo
        rep.check(len(visible) >= 1200, fail_msg=f"{name}: conteúdo visível muito curto ({len(visible)} caracteres)")
        # Nenhum domínio inventado
        rep.check("korvetlia.com" not in whole and "www.korvetlia" not in whole, fail_msg=f"{name}: domínio inventado detectado")
        rep.check("{{" not in raw[name] and "{%" not in raw[name] and "{faq_item" not in raw[name] and "{icon(" not in raw[name], fail_msg=f"{name}: template não renderizado no HTML final")

    # Página 404
    if "404.html" in doms:
        d404 = doms["404.html"]
        robots = d404.find("meta", name="robots")
        rep.check(robots is not None and "noindex" in robots.attrs.get("content", ""), fail_msg="404.html: meta robots noindex ausente")
        rep.check("404" in d404.find("body").text(), fail_msg="404.html: conteúdo não identifica o erro 404")
        rep.check(any(a.attrs.get("href") == "index.html" for a in d404.find_all("a")), fail_msg="404.html: sem link para index.html")

    # FAQ com details/summary
    if "faq.html" in doms:
        faq = doms["faq.html"]
        details = faq.find_all("details")
        rep.check(len(details) >= 15, fail_msg=f"faq.html: esperado ao menos 15 itens em <details> (encontrado {len(details)})")
        for i, det in enumerate(details, 1):
            summ = det.find("summary")
            rep.check(summ is not None and len(summ.text()) >= 8, fail_msg=f"faq.html: item {i} sem <summary> descritivo")

    # ------------------------------------------------------------------
    rep.start("6. Placeholders de capturas reais (SCREENSHOTS)")
    for name in SCREENSHOT_PAGES:
        text = raw.get(name, "")
        s = text.find("<!-- SCREENSHOTS:START")
        e = text.find("<!-- SCREENSHOTS:END -->")
        rep.check(s != -1, fail_msg=f"{name}: marcador <!-- SCREENSHOTS:START ausente")
        rep.check(e != -1, fail_msg=f"{name}: marcador <!-- SCREENSHOTS:END --> ausente")
        rep.check(s != -1 and e != -1 and s < e, fail_msg=f"{name}: marcadores SCREENSHOTS fora de ordem")
        refs = re.findall(r'src="(assets/img/screenshots/[^"]+)"', text)
        rep.check(len(refs) >= 1, fail_msg=f"{name}: nenhuma captura real referenciada")
        for ref in refs:
            rep.check((ROOT / ref).is_file(), fail_msg=f"{name}: captura referenciada não existe: {ref}")
    for name in sorted(set(raw) - set(SCREENSHOT_PAGES)):
        rep.check("SCREENSHOTS:" not in raw[name], fail_msg=f"{name}: placeholder de captura em página não prevista")

    # ------------------------------------------------------------------
    rep.start("7. Acessibilidade estática")
    for name in sorted(raw):
        doc = doms[name]
        body = doc.find("body")
        if body is None:
            continue
        # Hierarquia de títulos
        levels = [int(h.tag[1]) for h in doc.elements() if h.tag in ("h1", "h2", "h3", "h4", "h5", "h6")]
        rep.check(bool(levels) and levels[0] == 1, fail_msg=f"{name}: primeiro título da página deve ser h1")
        jumps = [(levels[i], levels[i + 1]) for i in range(len(levels) - 1) if levels[i + 1] > levels[i] + 1]
        rep.check(not jumps, fail_msg=f"{name}: salto na hierarquia de títulos: {jumps}")
        # Nomes acessíveis de links e botões
        for el in doc.elements():
            if el.tag not in ("a", "button"):
                continue
            if el.attrs.get("aria-hidden") == "true":
                continue
            nm = accessible_name(el, doc)
            rep.check(bool(nm), fail_msg=f"{name}: <{el.tag}> sem nome acessível (linha {el.line})")
            if el.tag == "a" and el.attrs.get("href"):
                rep.check(nm.lower() not in ("clique aqui", "saiba mais", "leia mais", "aqui", "link"), fail_msg=f"{name}: link com texto genérico '{nm}' (linha {el.line})")
        # Botões com type
        for btn in doc.find_all("button"):
            rep.check(btn.attrs.get("type") == "button", fail_msg=f"{name}: <button> sem type='button' (linha {btn.line})")
        # Formulários: todo controle precisa de rótulo
        for ctrl in doc.find_all("input") + doc.find_all("select") + doc.find_all("textarea"):
            cid = ctrl.attrs.get("id", "")
            has_label = False
            if cid:
                for lab in doc.find_all("label"):
                    if lab.attrs.get("for") == cid:
                        has_label = True
            rep.check(has_label or bool(ctrl.attrs.get("aria-label")) or bool(ctrl.attrs.get("aria-labelledby")), fail_msg=f"{name}: controle de formulário sem rótulo (linha {ctrl.line})")
        # ARIA: referências existentes
        ids = {el.attrs["id"] for el in doc.elements() if el.attrs.get("id")}
        for el in doc.elements():
            for attr in ("aria-controls", "aria-labelledby", "aria-describedby"):
                val = el.attrs.get(attr)
                if val:
                    for ref in val.split():
                        rep.check(ref in ids, fail_msg=f"{name}: {attr}='{ref}' aponta para id inexistente")
        # Elementos interativos não aninhados
        interactive = [el for el in doc.elements() if el.tag in ("a", "button")]
        for el in interactive:
            parent = el.parent
            while parent is not None:
                rep.check(parent.tag not in ("a", "button"), fail_msg=f"{name}: elemento interativo aninhado em <{parent.tag}> (linha {el.line})")
                parent = parent.parent
        # Tabelas com cabeçalhos e caption
        for table in doc.find_all("table"):
            rep.check(table.find("th") is not None, fail_msg=f"{name}: tabela sem células de cabeçalho <th>")
            rep.check(table.find("caption") is not None, fail_msg=f"{name}: tabela sem <caption>")
        # iframes precisam de title (não usamos iframes)
        for ifr in doc.find_all("iframe"):
            rep.check(bool(ifr.attrs.get("title")), fail_msg=f"{name}: iframe sem title")

    # ------------------------------------------------------------------
    rep.start("8. Segurança e ausência de terceiros")
    for name in sorted(raw):
        doc = doms[name]
        text = raw[name]
        for el in doc.elements():
            if el.tag == "style":
                rep.check(False, fail_msg=f"{name}: tag <style> inline não permitida")
            if "style" in el.attrs:
                rep.check(False, fail_msg=f"{name}: atributo style inline não permitido (<{el.tag}>)")
            for key in el.attrs:
                if key.startswith("on"):
                    rep.check(False, fail_msg=f"{name}: atributo de evento inline '{key}'")
            if el.tag == "script":
                if el.attrs.get("src"):
                    rep.check(not EXTERNAL_RE.match(el.attrs["src"]), fail_msg=f"{name}: script externo: {el.attrs['src']}")
                    rep.check(el.attrs["src"] == "assets/js/main.js", fail_msg=f"{name}: script não previsto: {el.attrs['src']}")
                else:
                    rep.check(el.attrs.get("type") == "application/ld+json", fail_msg=f"{name}: script inline não permitido (apenas JSON-LD)")
            if el.tag in ("iframe", "object", "embed", "video", "audio"):
                rep.check(False, fail_msg=f"{name}: elemento incorporado não permitido: <{el.tag}>")
            if el.tag == "link":
                rel = el.attrs.get("rel", "")
                href = el.attrs.get("href", "")
                rep.check(not EXTERNAL_RE.match(href), fail_msg=f"{name}: link externo: {href}")
                rep.check(rel not in ("dns-prefetch", "preconnect", "preload", "prefetch"), fail_msg=f"{name}: link rel='{rel}' não permitido")
        for bad in ("googleapis", "gstatic", "cdnjs", "unpkg", "jsdelivr", "bootstrapcdn", "cloudflare", "google-analytics", "googletagmanager", "facebook.net", "hotjar", "clarity.ms", "fonts.google", "@import"):
            rep.check(bad not in text.lower(), fail_msg=f"{name}: referência a terceiro/CDN detectada: {bad}")
        # JSON-LD válido
        for script in doc.find_all("script"):
            if script.attrs.get("type") == "application/ld+json":
                try:
                    data = json.loads(script.raw_text())
                    rep.check(isinstance(data, dict) and "@context" in data, fail_msg=f"{name}: JSON-LD inválido")
                except Exception as exc:  # noqa: BLE001
                    rep.check(False, fail_msg=f"{name}: JSON-LD não é JSON válido: {exc}")

    # JSON-LD da página inicial
    if idx is not None:
        lds = [s for s in idx.find_all("script") if s.attrs.get("type") == "application/ld+json"]
        rep.check(len(lds) == 1, fail_msg="index.html: esperado exatamente um bloco JSON-LD")
        if lds:
            try:
                data = json.loads(lds[0].raw_text())
                blob = json.dumps(data, ensure_ascii=False)
                graph = data.get("@graph", [data])
                types = {g.get("@type") for g in graph if isinstance(g, dict)}
                rep.check("Organization" in types and "SoftwareApplication" in types, fail_msg="index.html: JSON-LD deve conter Organization e SoftwareApplication")
                app = next((g for g in graph if isinstance(g, dict) and g.get("@type") == "SoftwareApplication"), {})
                rep.check(app.get("applicationCategory") == "BusinessApplication", fail_msg="index.html: JSON-LD applicationCategory deve ser BusinessApplication")
                rep.check("Windows" in app.get("operatingSystem", "") and "Linux" in app.get("operatingSystem", ""), fail_msg="index.html: JSON-LD operatingSystem deve citar Windows e Linux")
                rep.check("aggregateRating" not in blob and "review" not in blob.lower(), fail_msg="index.html: JSON-LD não deve conter avaliações inventadas")
                rep.check('"offers"' not in blob and '"price"' not in blob, fail_msg="index.html: JSON-LD não deve conter ofertas/preços")
                rep.check("KORVETLIA SUITE" in blob and "Korvetlia" in blob, fail_msg="index.html: JSON-LD sem nome oficial")
            except Exception as exc:  # noqa: BLE001
                rep.check(False, fail_msg=f"index.html: JSON-LD inválido: {exc}")

    # CSS e JS
    css_path = ROOT / "assets/css/styles.css"
    js_path = ROOT / "assets/js/main.js"
    css = css_path.read_text(encoding="utf-8") if css_path.is_file() else ""
    js = js_path.read_text(encoding="utf-8") if js_path.is_file() else ""
    css_low = css.lower()
    rep.check("@import" not in css_low, fail_msg="styles.css: @import não permitido")
    rep.check("http://" not in css_low and "https://" not in css_low, fail_msg="styles.css: URL externa detectada")
    rep.check("@font-face" not in css_low and "fonts.googleapis" not in css_low, fail_msg="styles.css: fontes externas/@font-face não permitidas")
    rep.check("prefers-reduced-motion" in css_low, fail_msg="styles.css: não trata prefers-reduced-motion")
    rep.check(":focus-visible" in css_low, fail_msg="styles.css: estilos de foco (:focus-visible) ausentes")
    rep.check("skip-link" in css_low, fail_msg="styles.css: estilo do skip link ausente")
    rep.check(css_low.count("{") == css_low.count("}"), fail_msg="styles.css: chaves desbalanceadas")
    rep.check("font-family" in css_low and "segoe ui" in css_low, fail_msg="styles.css: pilha de fontes locais ausente")
    for pat in JS_BAD_PATTERNS:
        rep.check(re.search(pat, js, re.I) is None, fail_msg=f"main.js: padrão proibido detectado ({pat})")
    rep.check(js.count("{") == js.count("}"), fail_msg="main.js: chaves desbalanceadas")
    rep.check("aria-expanded" in js and "Escape" in js, fail_msg="main.js: não implementa menu acessível (aria-expanded/Escape)")
    rep.check("prefers-reduced-motion" in js, fail_msg="main.js: não respeita prefers-reduced-motion")
    rep.check(js.count("\n") >= 80, fail_msg="main.js: arquivo parece incompleto")

    # ------------------------------------------------------------------
    rep.start("9. Tokens oficiais da marca no CSS")
    tokens_path = ROOT / "assets/img/brand/tokens.json"
    tokens = read_json(tokens_path)
    rep.check("__error__" not in tokens, fail_msg="tokens.json inválido")
    if "__error__" not in tokens:
        colors = tokens.get("colors", {})
        for key, value in colors.items():
            var = "--kv-" + re.sub(r"([A-Z]|[0-9]+)", lambda m: "-" + m.group(1).lower(), key)
            pattern = re.compile(re.escape(var) + r"\s*:\s*" + re.escape(value.lower()) + r"\s*;", re.I)
            rep.check(pattern.search(css) is not None, fail_msg=f"styles.css: token ausente ou divergente {var}: {value}")
        rep.check(tokens.get("brand", {}).get("licenseNotice") == LICENSE_NOTICE, fail_msg="tokens.json: aviso de licença divergente")
        rep.check(tokens.get("brand", {}).get("email") == EMAIL, fail_msg="tokens.json: e-mail oficial divergente")
        rep.check("logo-com-tipografia.png" in raw.get("index.html", ""), fail_msg="index.html não usa o logotipo com tipografia")

    # ------------------------------------------------------------------
    rep.start("10. robots.txt, manifest, sitemap e workflow")
    robots_path = ROOT / "robots.txt"
    robots_txt = robots_path.read_text(encoding="utf-8") if robots_path.is_file() else ""
    rep.check("User-agent: *" in robots_txt and "Allow: /" in robots_txt, fail_msg="robots.txt: deve permitir todos os agentes")
    rep.check("Disallow: /" not in robots_txt.replace("Disallow:\n", ""), fail_msg="robots.txt: não deve bloquear o site")
    if (ROOT / "sitemap.xml").exists():
        rep.check("Sitemap:" in robots_txt, fail_msg="robots.txt: sitemap.xml existe mas não é referenciado")
    else:
        rep.check("Sitemap:" not in robots_txt, fail_msg="robots.txt: referencia sitemap.xml inexistente")
        print("  info: sitemap.xml ausente — permitido enquanto o domínio oficial não for definido (gerar depois com URLs absolutas)")

    manifest_path = ROOT / "site.webmanifest"
    manifest = read_json(manifest_path)
    rep.check("__error__" not in manifest, fail_msg="site.webmanifest: JSON inválido")
    if "__error__" not in manifest:
        rep.check(manifest.get("name") == BRAND, fail_msg="site.webmanifest: name deve ser KORVETLIA SUITE")
        rep.check(manifest.get("theme_color", "").upper() == "#0A0B0E" and manifest.get("background_color", "").upper() == "#0A0B0E", fail_msg="site.webmanifest: cores devem ser #0A0B0E")
        rep.check(manifest.get("lang") == "pt-BR", fail_msg="site.webmanifest: lang deve ser pt-BR")
        icons = manifest.get("icons", [])
        rep.check(len(icons) >= 2, fail_msg="site.webmanifest: ícones insuficientes")
        for ic in icons:
            rep.check((ROOT / ic.get("src", "")).is_file(), fail_msg=f"site.webmanifest: ícone inexistente {ic.get('src')}")

    sitemap_path = ROOT / "sitemap.xml"
    if sitemap_path.exists():
        try:
            tree = ET.parse(sitemap_path)
            ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            locs = [el.text.strip() for el in tree.getroot().findall(".//sm:loc", ns) if el.text]
            rep.check(bool(locs), fail_msg="sitemap.xml: sem URLs")
            bad_loc = [u for u in locs if not re.match(r"^https?://", u)]
            rep.check(not bad_loc, fail_msg=f"sitemap.xml: <loc> deve ser absoluto (domínio oficial pendente): {bad_loc[:2]}")
            # Todas as URLs devem corresponder a páginas existentes e ser únicas
            paths = [re.sub(r"^https?://[^/]+/?", "", u) or "index.html" for u in locs]
            rep.check(len(paths) == len(set(paths)), fail_msg="sitemap.xml: URLs duplicadas")
            for p in paths:
                rep.check((ROOT / p).is_file(), fail_msg=f"sitemap.xml: URL sem página correspondente: {p}")
            missing_sm = [p for p in CORE_PAGES if p not in paths]
            rep.check(not missing_sm, fail_msg=f"sitemap.xml: páginas ausentes: {', '.join(missing_sm)}")
            print(f"  info: sitemap.xml válido com {len(locs)} URLs")
        except Exception as exc:  # noqa: BLE001
            rep.check(False, fail_msg=f"sitemap.xml inválido: {exc}")

    wf = ROOT / ".github/workflows/validate.yml"
    wf_text = wf.read_text(encoding="utf-8") if wf.is_file() else ""
    wf_low = wf_text.lower()
    rep.check("python3 scripts/check_site.py" in wf_text, fail_msg="validate.yml: deve executar python3 scripts/check_site.py")
    rep.check("permissions:" in wf_low and "contents: read" in wf_low, fail_msg="validate.yml: deve declarar permissions com contents: read")
    # Publicação autorizada no GitHub Pages: o workflow deve validar e publicar
    # automaticamente em todo push na main, sem filtros de caminho, usando ações
    # oficiais e permissões mínimas (pages: write + id-token: write no job de deploy).
    rep.check("branches: [main]" in wf_low or ("branches:" in wf_low and "- main" in wf_low), fail_msg="validate.yml: deve disparar em push na branch main")
    rep.check("paths:" not in wf_low, fail_msg="validate.yml: não deve ter filtro paths que impeça deploy em pushes legítimos")
    rep.check("pull_request:" in wf_low, fail_msg="validate.yml: deve validar pull requests")
    rep.check("pages: write" in wf_low, fail_msg="validate.yml: job de deploy deve ter permissão pages: write")
    rep.check("id-token: write" in wf_low, fail_msg="validate.yml: job de deploy deve ter permissão id-token: write")
    rep.check("actions/configure-pages@" in wf_text, fail_msg="validate.yml: deve usar actions/configure-pages")
    rep.check("actions/upload-pages-artifact@" in wf_text, fail_msg="validate.yml: deve usar actions/upload-pages-artifact")
    rep.check("actions/deploy-pages@" in wf_text, fail_msg="validate.yml: deve usar actions/deploy-pages")
    rep.check("enablement: true" in wf_low, fail_msg="configure-pages: deve habilitar Pages automaticamente (enablement: true)")
    rep.check("environment:" in wf_low and "github-pages" in wf_low, fail_msg="validate.yml: job de deploy deve usar environment github-pages")
    rep.check("if:" in wf_low and "pull_request" in wf_low, fail_msg="validate.yml: deploy deve ser bloqueado em pull_request")
    for bad in ("gh-pages", "peaceiris", "cloudflare", "netlify", "vercel", "surge", "firebase", "push --force"):
        rep.check(bad not in wf_low, fail_msg=f"validate.yml: contém termo proibido de publicação: {bad}")
    workflows = sorted(p.name for p in (ROOT / ".github/workflows").glob("*")) if (ROOT / ".github/workflows").is_dir() else []
    rep.check(workflows == ["validate.yml"], fail_msg=f"workflows encontrados além do validador: {workflows}")
    rep.check(not (ROOT / "CNAME").exists(), fail_msg="CNAME não deve existir")

    # ------------------------------------------------------------------
    rep.start("11. Documentos e políticas do repositório")
    compliance = (ROOT / "docs/CONTEUDO-E-COMPLIANCE.md").read_text(encoding="utf-8") if (ROOT / "docs/CONTEUDO-E-COMPLIANCE.md").is_file() else ""
    plan = (ROOT / "docs/PLANEJAMENTO.md").read_text(encoding="utf-8") if (ROOT / "docs/PLANEJAMENTO.md").is_file() else ""
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8") if (ROOT / "CHANGELOG.md").is_file() else ""
    roadmap = (ROOT / "ROADMAP.md").read_text(encoding="utf-8") if (ROOT / "ROADMAP.md").is_file() else ""
    license_md = (ROOT / "LICENSE-PROPRIETARIA.md").read_text(encoding="utf-8") if (ROOT / "LICENSE-PROPRIETARIA.md").is_file() else ""
    for term in ("não afirma", "não emite", "folha de pagamento", "45 calculadoras", "revisão jurídica", "sitemap"):
        rep.check(term in compliance.lower(), fail_msg=f"docs/CONTEUDO-E-COMPLIANCE.md: deve abordar '{term}'")
    for term in ("capturas", "screenshots", "domínio", "sitemap", "pendên"):
        rep.check(term in plan.lower(), fail_msg=f"docs/PLANEJAMENTO.md: deve abordar '{term}'")
    rep.check(LICENSE_NOTICE in license_md and "Korvetlia" in license_md, fail_msg="LICENSE-PROPRIETARIA.md: aviso de licença/titularidade ausente")
    rep.check("website" in changelog.lower() or "site" in changelog.lower(), fail_msg="CHANGELOG.md: sem registro do site")
    rep.check("capturas" in roadmap.lower() or "screenshots" in roadmap.lower(), fail_msg="ROADMAP.md: deve mencionar capturas reais pendentes")
    rep.check(not (ROOT / "sitemap.xml").exists() or "sitemap" in roadmap.lower(), fail_msg="ROADMAP.md: deve mencionar sitemap")
    # O próprio validador não pode depender de pacotes externos (checagem via AST)
    script_text = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(script_text)
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    non_std = sorted(m for m in imported if m not in sys.stdlib_module_names)
    rep.check(not non_std, fail_msg=f"check_site.py: dependências fora da biblioteca padrão: {', '.join(non_std)}")

    # ------------------------------------------------------------------
    rep.start("12. Regras comerciais e jurídicas do Prompt Zero")
    for name in sorted(raw):
        doc = doms[name]
        footer = doc.find("footer")
        body = doc.find("body")
        if footer is None or body is None:
            continue
        rep.check(COMMERCIAL_PHRASE in footer.text(), fail_msg=f"{name}: frase comercial obrigatória ausente no rodapé")
        rep.check("®" not in body.visible_text(), fail_msg=f"{name}: uso de símbolo de marca registrada ® sem confirmação")
        rep.check(OLD_COMMERCIAL_PHRASE not in raw[name], fail_msg=f"{name}: frase comercial antiga ainda presente")
        vis_low = body.visible_text().lower()
        for bad in ("perpétua", "perpétuo", "modalidade temporária"):
            rep.check(bad not in vis_low, fail_msg=f"{name}: termo incompatível com a licença vitalícia vigente: '{bad}'")
    for name in ("index.html", "licenciamento.html", "faq.html", "sobre.html"):
        rep.check(COMMERCIAL_PHRASE in doms[name].find("main").text(), fail_msg=f"{name}: frase comercial obrigatória ausente no conteúdo principal")
    # Condição comercial oficial: pagamento único, licença vitalícia, sem recorrência, direitos e serviços separados
    lic_body = doms["licenciamento.html"].find("main").text().lower()
    for term in (
        "pagamento único", "licença vitalícia", "vitalícia, sem prazo de expiração",
        "mensalidade", "anuidade", "renovação", "cobrança recorrente",
        "não significa ausência de preço", "limites de utilização",
        "direito vitalício de utilização", "atualizações do produto", "correções de segurança",
        "novas funcionalidades", "grandes atualizações de versão", "suporte técnico",
        "manutenção", "compatibilidade com novos sistemas operacionais", "downloads e recuperação",
        "não pode ser reduzido, restringido ou retirado unilateralmente",
        "atualizações vitalícias e gratuitas", "sem pagamento adicional", "efetivamente desenvolvidas",
        "periodicidade ou quantidade mínima", "não assume obrigação de desenvolver",
        "mudança de numeração", "produtos independentes",
        "não implica contratação automática de suporte técnico personalizado",
        "consultoria, treinamento ou desenvolvimento sob encomenda",
    ):
        rep.check(term in lic_body, fail_msg=f"licenciamento.html: condição comercial/serviços sem o termo '{term}'")
    faq_body = doms["faq.html"].find("main").text().lower()
    for term in ("pagamento único", "vitalícia, sem prazo de expiração", "mensalidade", "anuidade", "renovação", "não significa ausência de preço", "valor total exato", "atualizações vitalícias e gratuitas", "sem pagamento adicional", "periodicidade ou quantidade mínima", "mudança de numeração", "produtos independentes", "suporte técnico personalizado"):
        rep.check(term in faq_body, fail_msg=f"faq.html: política comercial/licença sem o termo '{term}'")
    idx_body = doms["index.html"].find("main").text().lower()
    for term in ("pagamento único", "licença vitalícia", "sem mensalidade, anuidade ou renovação obrigatória", "atualizações vitalícias e gratuitas"):
        rep.check(term in idx_body, fail_msg=f"index.html: política comercial/licença sem o termo '{term}'")
    termos_body = doms["termos.html"].find("main").text().lower()
    for term in ("vitalícia", "pagamento único", "valor total negociado", "antes da aceitação", "atualizações vitalícias e gratuitas", "sem pagamento adicional"):
        rep.check(term in termos_body, fail_msg=f"termos.html: política comercial/licença sem o termo '{term}'")
    sobre_body = doms["sobre.html"].find("main").text().lower()
    rep.check("pagamento único" in sobre_body and "vitalícia" in sobre_body and "atualizações vitalícias" in sobre_body, fail_msg="sobre.html: não informa pagamento único/licença vitalícia/atualizações vitalícias")
    docu_body = doms["documentacao.html"].find("main").text().lower()
    rep.check("pagamento único" in docu_body and "vitalíc" in docu_body and "atualizações vitalícias" in docu_body, fail_msg="documentacao.html: não informa pagamento único/licença vitalícia/atualizações vitalícias")
    priv_text = doms["privacidade.html"].find("main").text()
    for term in ("LGPD", "Encarregado", "DADO NÃO INFORMADO", "cookies", "transferência internacional", "retenção"):
        rep.check(term.lower() in priv_text.lower(), fail_msg=f"privacidade.html: seção de privacidade/LGPD sem o termo '{term}'")
    termos_text = doms["termos.html"].find("main").text()
    for term in ("DADO NÃO INFORMADO", "Encarregado", "proposta"):
        rep.check(term.lower() in termos_text.lower(), fail_msg=f"termos.html: conteúdo sem o termo '{term}'")
    lic_text = doms["licenciamento.html"].find("main").text().lower()
    rep.check("compartilhada entre as interfaces" in lic_text, fail_msg="licenciamento.html: não explicita a licença compartilhada entre interfaces")
    docu_text = doms["documentacao.html"].find("main").text()
    for term in ("Documentos legais", "Política de Privacidade", "Termos de Uso", "Licenciamento", "minutas"):
        rep.check(term.lower() in docu_text.lower(), fail_msg=f"documentacao.html: seção de documentos legais sem '{term}'")
    # Nenhuma afirmação de registro de marca/software
    for name in sorted(raw):
        vis = doms[name].find("body").visible_text().lower()
        rep.check("marca registrada" not in vis, fail_msg=f"{name}: afirmação de marca registrada sem evidência")
        rep.check("registro de software" not in vis and "software registrado" not in vis, fail_msg=f"{name}: afirmação de registro de software sem evidência")

    # ------------------------------------------------------------------
    print("\nResumo por seção:")
    for sec in rep.sections:
        status = "OK" if sec["fails"] == 0 else "FALHA"
        print(f"  [{status}] {sec['title']} — {sec['checks']} verificações" + (f", {sec['fails']} falha(s)" if sec["fails"] else ""))

    print("")
    if rep.failures:
        print("Falhas encontradas:")
        for failure in rep.failures:
            print(f"  - {failure}")
        print(f"\nRESULTADO: FALHA — {rep.total_checks} verificações, {len(rep.failures)} falha(s).")
        return 1
    print(f"RESULTADO: OK — {len(raw)} páginas, {rep.total_checks} verificações, 0 falhas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
