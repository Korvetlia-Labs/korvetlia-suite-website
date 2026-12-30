# Correção do deploy no GitHub Pages (30/12/2026)

## Causa-raiz do erro `HttpError: Not Found`

O workflow antigo `Publicar site (GitHub Pages)` falhava em
`actions/configure-pages` com `Get Pages site failed — 404 Not Found`
(run `50360096032`) porque o GitHub Pages **não estava habilitado** no
repositório (`GET /repos/Korvetlia-Labs/korvetlia-suite-website/pages` retornava
404 e `has_pages=false`). Além disso, o repositório estava com o workflow
`validate.yml` apenas de validação (`contents: read`, sem `pages: write` /
`id-token: write`), sem job de deploy nem environment `github-pages` sendo usado.

## Correção aplicada

1. **Habilitação do Pages** via API, com build por GitHub Actions:
   `POST /repos/Korvetlia-Labs/korvetlia-suite-website/pages` com
   `build_type=workflow` (resultado: `html_url=https://korvetlia-labs.github.io/korvetlia-suite-website/`,
   `https_enforced=true`).
2. **Workflow `.github/workflows/validate.yml`** agora tem dois jobs:
   - `validate`: roda `python3 scripts/check_site.py` em todo `push` e
     `pull_request` (e `workflow_dispatch`);
   - `deploy`: em todo push na `main` (sem filtros `paths`), após `validate`,
     com `permissions: pages: write` + `id-token: write`, environment
     `github-pages` (branch policy `main`), usando ações oficiais:
     `actions/configure-pages@v6` (`enablement: true`),
     `actions/upload-pages-artifact@v5` e `actions/deploy-pages@v5`.
   - O conteúdo é preparado em `_site/` (HTML, assets, `.nojekyll`, `404.html`;
     sem `.git`, `.github`, `scripts`, `docs`, markdown).
3. **Validador `scripts/check_site.py`** atualizado: a seção 10 passou a exigir
   o workflow de validação + deploy (disparo em `main`, sem filtro `paths`,
   permissões mínimas, `enablement: true`, environment `github-pages` e bloqueio
   de deploy em PR), mantendo a proibição de provedores terceiros.
4. **Primeiro deploy:** a versão inicial falhou porque `deploy-pages@v4`
   consultou o artefato imediatamente após o upload (`Found 0 artifact(s)`).
   Corrigido com as versões atuais das ações oficiais e uma pausa curta de
   consistência antes do deploy (`sleep 8`).

## Evidências

- Run de deploy bem-sucedida: `52801836316` (workflow `validate-site`, branch
  `main`) — jobs **Validar site estático = success** e **Publicar no GitHub
  Pages = success**.
- URL pública: <https://korvetlia-labs.github.io/korvetlia-suite-website/> —
  HTTP 200 (50.965 bytes no `index.html`).
- `licenciamento.html` pública: HTTP 200, contém “139 abas”, “todos os
  dispositivos do titular”, “um único serial do titular” e
  `uol-any-device-v1`.
- Imagem pública `assets/img/screenshots/dashboard-minha-licenca.png`: HTTP 200
  (459.708 bytes, PNG 1440×1502).
- `check_site.py` local e no CI: **19 páginas, 17.523 verificações, 0 falhas**.
- O repositório continua **público**; o License Manager continua privado; nenhum
  release comercial/tag do produto foi criado.

Autorização de deploy: concedida expressamente pelo proprietário em 30/12/2026,
exclusivamente para o GitHub Pages do site institucional.
