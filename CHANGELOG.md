# Changelog — Website KORVETLIA SUITE

Formato inspirado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). Datas no padrão AAAA-MM-DD.

## [Não lançado] — pendências de publicação

- Capturas de tela reais do produto incorporadas em `index.html`, `funcionalidades.html`, `dashboards.html` e `licenciamento.html` (workbook de demonstração e License Manager, com dados fictícios identificados).
- Definição do domínio oficial e geração de `sitemap.xml`, `canonical`, `og:url` e `Sitemap:` em `robots.txt`.
- Revisão jurídica profissional de `privacidade.html`, `termos.html` e `LICENSE-PROPRIETARIA.md`.
- Publicação somente mediante autorização expressa do proprietário do projeto.

## [2026-12-29] — Novo site institucional (não publicado)

### Adicionado

- **19 páginas estáticas em pt-BR** na raiz: `index.html`, `sobre.html`, `funcionalidades.html`, `crm.html`, `erp.html`, `financeiro.html`, `comercial.html`, `estoque.html`, `dashboards.html`, `calculadoras.html`, `compatibilidade.html`, `offline.html`, `licenciamento.html`, `faq.html`, `documentacao.html`, `suporte.html`, `privacidade.html`, `termos.html` e `404.html`, com conteúdo real e sem lorem ipsum.
- **Design system proprietário** em `assets/css/styles.css`: tokens oficiais de `assets/img/brand/tokens.json` (grafite/preto, aço escovado, prata, cromado), tipografia local, texturas metálicas sutis, componentes (header, mega menu de módulos, hero, cards, tabelas, steps, FAQ nativa, callouts, mockups ilustrativos em CSS, rodapé) e responsividade mobile-first com `prefers-reduced-motion`.
- **Interações leves** em `assets/js/main.js` (vanilla, sem dependências): menu móvel acessível com `aria-expanded` e fechamento por Escape, submenu de módulos com teclado, sombra do cabeçalho ao rolar, ano corrente e revelação progressiva opcional.
- **Logotipos oficiais preservados** (`assets/img/brand/logo-com-tipografia.png` e `logo-sem-tipografia.png`): lockup completo no hero, na página Sobre e no rodapé; símbolo + wordmark no cabeçalho compacto.
- **Favicons e ícones derivados do símbolo oficial com PIL** (proporção quadrada preservada): `favicon.ico`, `favicon.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` e `site.webmanifest`.
- **SEO local sem domínio inventado**: títulos e descrições únicos, Open Graph com logotipo local, JSON-LD `Organization` + `WebSite` + `SoftwareApplication` sem ofertas nem avaliações, `robots.txt`, `site.webmanifest`. Sem `canonical`/`og:url` e sem `sitemap.xml` enquanto o domínio oficial não for definido.
- **Validador estático** `scripts/check_site.py` (somente biblioteca padrão): estrutura, metadados, links, imagens, conteúdo, alegações proibidas, placeholders de capturas, acessibilidade, segurança, tokens CSS, manifest, sitemap, JSON-LD e workflow.
- **CI de validação** `.github/workflows/validate.yml` (somente `python3 scripts/check_site.py`, `permissions: contents: read`, sem deploy).
- **Documentação do projeto**: `README.md`, `CHANGELOG.md`, `ROADMAP.md`, `LICENSE-PROPRIETARIA.md`, `docs/CONTEUDO-E-COMPLIANCE.md`, `docs/PLANEJAMENTO.md` e ampliação de `docs/IDENTIDADE-VISUAL.md` com a implementação do design system.
- **Minutas legais** `privacidade.html` e `termos.html`, marcadas como sujeitas a revisão jurídica profissional.

### Removido

- Arquivos do site anterior (`index.html`, `privacidade.html`, `404.html`, `assets/css/style.css`, `assets/js/main.js`, imagens antigas, `scripts/check_site.py` antigo, `README.md` antigo).
- Workflow de publicação automática `.github/workflows/pages.yml`.
- `sitemap.xml` antigo (será regenerado somente com o domínio oficial definido).
- Ícones e imagens antigas que não correspondiam ao design system atual.

### Segurança e privacidade

- Nenhum script, estilo, fonte, imagem ou CDN de terceiros.
- Nenhum cookie, analytics, pixel, formulário ou rastreamento.
- Nenhum JavaScript inline (somente JSON-LD no `index.html`).
- Nenhum push, publicação ou alteração de remotos nesta entrega.
