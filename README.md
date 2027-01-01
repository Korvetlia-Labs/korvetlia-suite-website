# KORVETLIA SUITE — Website institucional

Site institucional estático em português do Brasil para o **KORVETLIA SUITE**, software empresarial de gestão integrada baseado em planilhas eletrônicas (CRM, ERP, BI, dashboards, financeiro, comercial, estoque, 45 calculadoras empresariais e operação offline first).

- **Titularidade comercial:** Korvetlia
- **Contato oficial:** jonathandebritolabs@gmail.com
- **Aviso de licença:** `PROPRIETARY SOFTWARE — ALL RIGHTS RESERVED.`
- **Tecnologia:** HTML5 semântico + CSS + JavaScript vanilla, sem build, sem Node.js, sem dependências externas, sem CDN, sem telemetria.

> **Estado deste repositório:** site completo em conteúdo, publicado no GitHub Pages (https://korvetlia-labs.github.io/korvetlia-suite-website/) e atualizado para a release `v0.6.0`, com capturas reais do Dashboard 0.6.0 (Minha Licença, exportação e Ajuda integrada), do workbook e do License Manager. Permanecem externas a definição de domínio próprio e a revisão jurídica profissional das minutas.

---

## 1. Páginas

Todas as páginas ficam na raiz, em pt-BR, com conteúdo real e links relativos (funcionam via `file://` e em subdiretório):

| Página | Conteúdo |
|---|---|
| `index.html` | Página inicial: proposta de valor, módulos, integração, offline first, formatos, licenciamento, público e FAQ resumido |
| `sobre.html` | O que é o produto, princípios, escopo (o que é / o que não é), titularidade e contato |
| `funcionalidades.html` | Mapa das áreas cobertas, integrações, tabelas derivadas e limites de escopo |
| `crm.html` | CRM: relacionamento, oportunidades e conversão em pedidos |
| `erp.html` | ERP: operação integrada e fluxos entre áreas |
| `financeiro.html` | Financeiro: receber, pagar, fluxo de caixa, DRE, comissões e limites fiscais |
| `comercial.html` | Comercial e vendas: pedidos, itens, condições de pagamento e comissões |
| `estoque.html` | Estoque: compras, vendas, produção, ajustes e `EST_SALDOS` |
| `dashboards.html` | Dashboards e BI: dimensões, funcionamento e limites gerenciais |
| `calculadoras.html` | 45 calculadoras empresariais: finalidade, integração e escopo |
| `compatibilidade.html` | Formatos oficiais, matriz de ambientes e modo de compatibilidade simplificado |
| `offline.html` | Offline First / Local First: privacidade, dados locais, backups e licença |
| `licenciamento.html` | Licenciamento proprietário offline UOL: fluxo, regras, comandos e limites honestos |
| `faq.html` | Perguntas frequentes (24 itens em `<details>/<summary>`) |
| `documentacao.html` | Conteúdo documental do pacote comercial e como solicitá-lo |
| `suporte.html` | Atendimento pelo e-mail oficial, o que enviar, substituição de dispositivo e limites |
| `privacidade.html` | Política de Privacidade (minuta informativa, site estático sem rastreamento) |
| `termos.html` | Termos de Uso do site e remissão ao EULA do produto (minuta informativa) |
| `404.html` | Página de erro com atalhos de navegação (`noindex`) |

Arquivos de apoio: `robots.txt`, `site.webmanifest`, `.nojekyll`, `assets/` e `docs/`.

---

## 2. Estrutura do repositório

```text
.
├── index.html, sobre.html, funcionalidades.html, crm.html, erp.html,
│   financeiro.html, comercial.html, estoque.html, dashboards.html,
│   calculadoras.html, compatibilidade.html, offline.html, licenciamento.html,
│   faq.html, documentacao.html, suporte.html, privacidade.html, termos.html,
│   404.html                         # 19 páginas estáticas
├── assets/
│   ├── css/styles.css               # design system completo (tokens, componentes, responsivo)
│   ├── js/main.js                   # menu acessível, submenu, ano, revelação no scroll
│   └── img/
│       ├── brand/                   # logos oficiais originais + tokens.json (NÃO ALTERAR)
│       ├── favicon.ico, favicon.png, apple-touch-icon.png, icon-192.png, icon-512.png
│       └── screenshots/             # capturas reais do workbook (demonstração) e do License Manager
├── docs/
│   ├── IDENTIDADE-VISUAL.md         # identidade oficial + implementação do design system
│   ├── CONTEUDO-E-COMPLIANCE.md     # política de alegações, o que não é afirmado, pendências
│   └── PLANEJAMENTO.md              # decisões, capturas reais incorporadas, domínio/sitemap, publicação
├── scripts/check_site.py            # validador estático (somente biblioteca padrão)
├── .github/workflows/validate.yml   # CI: valida e publica no GitHub Pages em push na main
├── robots.txt, site.webmanifest, .nojekyll, .gitignore
├── README.md, CHANGELOG.md, ROADMAP.md, LICENSE-PROPRIETARIA.md
```

Não há etapa de build. Os arquivos HTML são o artefato final.

---

## 3. Pré-visualização local

Qualquer servidor estático simples funciona. A partir da raiz do repositório:

```bash
python3 -m http.server 8000
# abra http://localhost:8000/index.html
```

Também é possível abrir `index.html` diretamente no navegador (`file://`): todos os links, imagens, CSS e JS são relativos e locais.

Para conferir o layout em tamanhos de tela diferentes, use as ferramentas de dispositivo do navegador (por exemplo, 390 px e 1440 px de largura) e teste o menu móvel pelo botão hambúrguer, com teclado (Tab, Enter, Escape e seta para baixo no submenu "Módulos").

---

## 4. Validação e integração contínua

```bash
python3 scripts/check_site.py
```

O script usa **apenas a biblioteca padrão do Python** (sem `pip`, sem Node.js) e deve terminar com código de saída `0`. Ele verifica:

1. Existência das 19 páginas obrigatórias, dos documentos e dos assets; ausência de arquivos antigos (`pages.yml`, `CNAME`, `assets/css/style.css`).
2. `<title>` e `meta description` únicos, `lang="pt-BR"`, viewport, `theme-color #0A0B0E`, Open Graph com logotipo local, ausência de `canonical`/`og:url` (domínio ainda não definido).
3. Landmarks (`header`, `nav`, `main#conteudo`, `footer`), skip link, botão do menu com ARIA, links obrigatórios de navegação e rodapé, aviso de licença, e-mail oficial e marca em todas as páginas.
4. Links internos e âncoras resolvidos para arquivos existentes, imagens com `alt` não vazio e dimensões, ausência de recursos externos (CDN, fontes, scripts, imagens).
5. Conteúdo: sem lorem ipsum, sem marcadores de rascunho, sem alegações proibidas (clientes, prêmios, certificações, depoimentos, preços/planos inventados) e sem domínio inventado.
6. Blocos `<!-- SCREENSHOTS:START -->` … `<!-- SCREENSHOTS:END -->` em `index.html`, `funcionalidades.html`, `dashboards.html` e `licenciamento.html`, cada um com pelo menos uma captura real referenciada em `assets/img/screenshots/` e existente no repositório.
7. Acessibilidade estática: um único `<h1>`, hierarquia de títulos sem saltos, nomes acessíveis em links e botões, formulários rotulados, referências ARIA existentes, tabelas com `<th>` e `<caption>`.
8. Segurança: sem `<style>` inline, sem atributos `style`, sem handlers `on*`, sem `javascript:`, sem script inline (exceto JSON-LD), sem iframes/objetos, sem padrões de rede/rastreamento em `main.js`.
9. Tokens oficiais da marca presentes em `styles.css` com os valores de `assets/img/brand/tokens.json`, `prefers-reduced-motion`, `:focus-visible`, ausência de `@import`/`@font-face`/URLs externas em CSS e JS.
10. `robots.txt`, `site.webmanifest`, `sitemap.xml` (ausente ou válido com URLs absolutas) e `.github/workflows/validate.yml` (apenas validação, `permissions: contents: read`, sem termos de publicação).
11. Documentos `docs/CONTEUDO-E-COMPLIANCE.md`, `docs/PLANEJAMENTO.md`, `CHANGELOG.md`, `ROADMAP.md`, `LICENSE-PROPRIETARIA.md` e o próprio validador (imports somente da biblioteca padrão, via AST).

O workflow `.github/workflows/validate.yml` roda `python3 scripts/check_site.py` em `push` para `main`, `pull_request` e `workflow_dispatch`. Em todo push na `main` (sem filtros de caminho), o job `deploy` publica automaticamente no GitHub Pages com `actions/configure-pages`, `actions/upload-pages-artifact` e `actions/deploy-pages`, usando `permissions: pages: write` + `id-token: write` no environment `github-pages`. Deploy autorizado pelo proprietário em 30/12/2026; essa autorização não inclui releases comerciais do produto, tags ou alteração de visibilidade.

---

## 5. Capturas de tela (screenshots)

- Os mockups atuais são **composições ilustrativas em CSS**, construídas a partir de recursos reais do produto, marcadas visualmente com o selo “Ilustrativo” e `aria-hidden="true"`. Eles não representam dados de clientes nem se passam por capturas de tela.
- As capturas reais foram inseridas nos pontos marcados com:

  ```html
  <!-- SCREENSHOTS:START
       instruções...
  -->
  <!-- SCREENSHOTS:END -->
  ```

  presentes em `index.html`, `funcionalidades.html`, `dashboards.html` e `licenciamento.html`.
- Regras: somente capturas reais (workbook de demonstração e License Manager, ambos com dados fictícios claramente identificados nas legendas), salvas em `assets/img/screenshots/`, com `alt` descritivo, `width`/`height` explícitos e `loading="lazy"`. Nunca usar imagens geradas por IA, mockups ou dados fictícios como se fossem capturas reais. As capturas atuais são: `workbook-capa.png`, `workbook-dashboard-executivo.png`, `workbook-dashboard-financeiro.png`, `workbook-calculadora-markup.png`, `license-manager-visao-geral.png`, `license-manager-licencas.png` e `license-manager-login.png`.
- Ao inserir capturas, rode `python3 scripts/check_site.py` novamente (o validador cobra que toda imagem exista e tenha `alt`).

---

## 6. Política de publicação

- **Publicação no GitHub Pages autorizada pelo proprietário em 30/12/2026**, exclusivamente via workflow oficial em push na `main`. Provedores alternativos (Netlify, Vercel, Cloudflare Pages etc.) e releases comerciais do produto continuam dependendo de autorização expressa.
- O workflow de publicação automática do site antigo (`.github/workflows/pages.yml`) foi removido. Não recriar workflows de deploy, `CNAME` ou `gh-pages`. O único workflow permitido é o de validação.
- Quando houver autorização de publicação, o domínio oficial deverá ser definido previamente para gerar `sitemap.xml` e metadados absolutos.

### Domínio e sitemap (pendente)

- O domínio oficial ainda não foi definido. Por isso **não há `sitemap.xml`**, nem `canonical`, `og:url` ou domínio em `robots.txt` — nada foi inventado.
- Quando o domínio for definido (ex.: `https://www.exemplo-oficial.com.br/`):
  1. gerar `sitemap.xml` com URLs absolutas para as 18 páginas indexáveis (excluir `404.html`);
  2. adicionar `Sitemap: https://<domínio>/sitemap.xml` em `robots.txt`;
  3. adicionar `<link rel="canonical">` e `og:url` absolutos em cada página;
  4. atualizar `og:image` para URL absoluta;
  5. rodar `python3 scripts/check_site.py` (o validador já aceita `sitemap.xml` quando válido e absolute).

---

## 7. Identidade visual e acessibilidade (resumo)

- Paleta oficial grafite/preto + aço escovado/prata/cromado de `assets/img/brand/tokens.json`; cores semânticas apenas em estados funcionais discretos. Sem verde, azul ou roxo institucionais.
- Fontes: pilha local (`"Segoe UI", "Inter", "Helvetica Neue", Arial, sans-serif`) e monoespaçada local para códigos. Nenhum download de fonte.
- Logotipos originais preservados sem redesenho, distorção, recorte ou troca de cores:
  - cabeçalho compacto: símbolo oficial + wordmark tipográfico em texto;
  - hero da página inicial, seção Sobre e rodapé: logotipo completo com tipografia;
  - favicon, apple-touch-icon e ícones do manifest: derivados do símbolo oficial com PIL, mantendo a proporção quadrada.
- Acessibilidade: HTML semântico, skip link, foco visível (`:focus-visible`), contraste AA, menu móvel operável por teclado (ARIA + Escape), FAQ nativa em `<details>/<summary>`, `prefers-reduced-motion` respeitado. O conteúdo nunca depende de JS para aparecer.
- O site não carrega cookies, analytics, pixels, fontes ou scripts de terceiros. O contato é feito exclusivamente por `mailto:`.

Detalhes em [`docs/IDENTIDADE-VISUAL.md`](docs/IDENTIDADE-VISUAL.md) e [`docs/CONTEUDO-E-COMPLIANCE.md`](docs/CONTEUDO-E-COMPLIANCE.md).

---

## 8. Pendências conhecidas

1. **Domínio oficial** para `sitemap.xml`, `robots.txt`, `canonical`, `og:url` e `og:image` absolutos.
2. **Revisão jurídica profissional** de `privacidade.html`, `termos.html` e `LICENSE-PROPRIETARIA.md`.
3. Validação visual em Excel desktop (Windows) e LibreOffice Calc (Windows/Linux) reais antes de afirmar qualquer detalhe adicional de compatibilidade — o site já declara a matriz conforme o contrato do produto.
4. Publicação: somente com autorização expressa (ver seção 6).

---

## 9. Contato e licença

- **Korvetlia** — KORVETLIA SUITE
- E-mail oficial: **jonathandebritolabs@gmail.com**
- `PROPRIETARY SOFTWARE — ALL RIGHTS RESERVED.`

Consulte [`LICENSE-PROPRIETARIA.md`](LICENSE-PROPRIETARIA.md). Os logotipos e a identidade visual são de titularidade da Korvetlia e não podem ser redesenhados, alterados ou reutilizados sem autorização.

---

## Atualização do Prompt Zero (29/12/2026)

- **Frase comercial obrigatória** no rodapé de todas as páginas e nos CTAs principais: “Preço e condições comerciais definidos mediante negociação. Solicite uma proposta personalizada.” Não há preço, plano ou condição comercial fixa publicada.
- **Licença compartilhada entre interfaces** explicitada em `licenciamento.html`: a licença é do produto `korvetlia-suite` e abrange planilhas, CLI e Dashboard no Dispositivo licenciado, sem nova compra por interface.
- **Privacidade/LGPD**: `privacidade.html` atualizada com identificação do controlador e do Encarregado (DPO) como `[PREENCHER — DADO NÃO INFORMADO]` (canal provisório pelo e-mail oficial), dados locais do Dashboard, identificador app-scoped no mobile, transferência internacional (provedores de e-mail/hospedagem e GitHub) e retenção em definição.
- **Termos**: `termos.html` com a frase comercial, placeholders de controlador/DPO e remissão às minutas.
- **Documentos legais**: `documentacao.html` ganhou a seção “Documentos legais, privacidade e propriedade intelectual”, listando as famílias de minutas (privacidade, termos/licenciamento, comercial, PI/SBOM, segurança) sem afirmar aprovação ou registro de marca/software.
- **Validador** `scripts/check_site.py`: nova seção 12 verifica a frase comercial no rodapé e no conteúdo principal, ausência de símbolo ® e de afirmação de registro, termos de LGPD/DPO e a seção de documentos legais. Nenhum recurso externo, cookie ou script de terceiros foi adicionado.
- **Pendências mantidas**: revisão jurídica profissional, dados cadastrais, domínio oficial/sitemap e autorização expressa para publicação/deploy.

---

## Atualização — Condição comercial oficial: pagamento único e licença vitalícia (29/12/2026)

- **Pagamento único + licença vitalícia:** o cliente realiza um único pagamento pelo licenciamento contratado e recebe licença de uso vitalícia, sem prazo de expiração, respeitados os limites acordados. Não há mensalidade, anuidade, renovação periódica obrigatória nem cobrança recorrente para continuar utilizando a licença.
- **Frase comercial obrigatória no site:** “Preço e condições comerciais definidos mediante negociação. Solicite uma proposta personalizada.” aplicada no rodapé das 19 páginas e nos conteúdos principais de `index.html`, `licenciamento.html`, `faq.html` e `sobre.html`.
- **Política de preços:** não há preço público fixo nem tabela obrigatória; o valor total exato e as condições de pagamento são informados na proposta antes da aceitação e registrados no contrato. A ausência de tabela pública não significa ausência de preço na contratação.
- **Direitos vitalícios x serviços:** `licenciamento.html` e `faq.html` documentam separadamente direito vitalício de utilização, atualizações do produto, correções de segurança, novas funcionalidades, grandes atualizações de versão, suporte técnico, manutenção, compatibilidade com novos sistemas operacionais e disponibilidade dos downloads/procedimentos de recuperação. A licença vitalícia não cria obrigação automática de suporte/manutenção/novas funcionalidades para sempre; o que for incluído na oferta aceita não pode ser reduzido, restringido ou retirado unilateralmente.
- **Removido o termo “perpétua/temporária”** das páginas do site; a modalidade vigente é licença vitalícia sem expiração.
- **Validador (`scripts/check_site.py`):** seção 12 ampliada para 206 verificações, incluindo a nova frase, ausência da frase antiga e de termos de licença temporária/perpétua, pagamento único/licença vitalícia e os nove itens de direitos/serviços. Resultado: **19 páginas, 17.490 verificações, 0 falhas**.
- **Pendências mantidas:** valor de cada proposta definido individualmente pelo proprietário; revisão jurídica; dados cadastrais; domínio/sitemap; autorização expressa para deploy.

---

## Atualização — Atualizações vitalícias e gratuitas do mesmo produto (29/12/2026)

- **Regra vinculante:** durante toda a vigência da licença, o licenciado tem direito vitalício e gratuito a **todas as atualizações e novas releases oficiais do mesmo KORVETLIA SUITE efetivamente desenvolvidas e oficialmente disponibilizadas**, sem pagamento adicional — incluindo correções e atualizações de segurança, melhorias e novas funcionalidades, novas releases e versões principais, evoluções das planilhas ODS/XLSX, do Dashboard desktop/mobile e dos demais componentes oficiais.
- **Mesmo produto:** mudança de numeração, arquitetura, interface ou tecnologia não é considerada automaticamente um produto novo; produtos independentes que não sejam evoluções do KORVETLIA SUITE não estão automaticamente incluídos.
- **Sem obrigação de desenvolvimento/periodicidade:** não há periodicidade ou quantidade mínima de atualizações; a Korvetlia não assume obrigação de desenvolver novas funcionalidades ou lançar versões continuamente. Sem novas atualizações, o cliente continua podendo usar a última versão licenciada, sem expiração da licença pelo decurso do tempo.
- **Serviços separados:** o direito às atualizações não implica contratação automática de suporte técnico personalizado, consultoria, treinamento ou desenvolvimento sob encomenda; manutenção contratada também não é automática.
- **Páginas atualizadas:** `licenciamento.html` (nova seção de atualizações vitalícias e gratuitas e cards de direitos/serviços), `faq.html`, `index.html`, `termos.html`, `sobre.html`, `documentacao.html` e CTAs. O validador (`scripts/check_site.py`, seção 12) foi ampliado para 224 verificações na seção. **Resultado: 19 páginas, 17.508 verificações, 0 falhas.**
- **Pendências mantidas:** valor de cada proposta, revisão jurídica, dados cadastrais, domínio/sitemap e autorização de deploy.
