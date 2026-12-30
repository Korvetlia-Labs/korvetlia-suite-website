# Planejamento — Website KORVETLIA SUITE

Documento vivo com decisões de projeto, registro das capturas de tela reais incorporadas, política de publicação e registro de validação. Última atualização: 2026-12-29.

## 1. Contexto e objetivo

Construir o novo site institucional estático do KORVETLIA SUITE no repositório `korvetlia-suite-website`, substituindo o site anterior (arquivos removidos e workflow de publicação automática eliminado). O site é 100% estático (HTML + CSS + JS vanilla), em pt-BR, sem build, sem Node.js e sem dependências externas, e deve funcionar tanto via `file://` quanto em subdiretório.

Restrições históricas do planejamento inicial; em 30/12/2026 o proprietário autorizou o deploy automático no GitHub Pages (workflow `validate.yml`, push na `main`). Permanecem vedados inventar preços, clientes, depoimentos, certificações, dados societários ou domínio, bem como publicar releases comerciais/tags sem autorização.

## 2. Decisões de projeto

| # | Decisão | Justificativa |
|---|---|---|
| D1 | **Cabeçalho compacto com símbolo oficial + wordmark tipográfico em texto**; logotipo completo com tipografia no hero da home, na página Sobre e no rodapé (além de `og:image`). | O arquivo `logo-com-tipografia.png` é um lockup quadrado 1254×1254; em altura de cabeçalho (64–76 px) a tipografia interna fica ilegível ou o cabeçalho fica desproporcional. Teste visual com o lockup completo no cabeçalho confirmou a perda de legibilidade. O lockup oficial é usado em destaque no hero e no rodapé, sem alteração. |
| D2 | **Tema escuro fixo** (grafite/preto) com tokens oficiais; sem alternador claro/escuro. | A identidade oficial é grafite/aço/prata/cromado; o site institucional segue a mesma linguagem do produto e do License Manager. |
| D3 | **Navegação principal enxuta** (Início, Funcionalidades, Módulos ▾, Compatibilidade, Licenciamento, Documentação, Suporte) + CTA “Fale com a Korvetlia”; Offline First e FAQ ficam no submenu móvel, no rodapé e em links contextuais. | Evita lotação do cabeçalho em 1061–1280 px; todos os 18 destinos continuam no rodapé de todas as páginas. |
| D4 | **Mega menu “Módulos”** acessível por botão (`aria-expanded`, `aria-controls`, `aria-haspopup`), fechando com Escape, clique fora e seta para baixo abre/foca o primeiro item. No mobile vira lista estática expansível dentro do painel. | Permite acesso direto aos 7 módulos sem depender de hover; mantém semântica de botão e navegação por teclado. |
| D5 | **Sem dropdown de CSS por hover.** | Evita dessincronia entre estado visual e `aria-expanded`; comportamento consistente em toque e teclado. |
| D6 | **FAQ com `<details>/<summary>` nativos**, sem JS. | Acessível por padrão, funciona sem JavaScript, dispensa gerenciamento de estado. |
| D7 | **Revelação no scroll progressiva**: classes `.reveal-ready` e `[data-reveal]` só são ativadas por JS quando há `IntersectionObserver` e o usuário não prefere movimento reduzido. | Sem JS (ou com movimento reduzido) todo o conteúdo nasce visível; nenhuma informação depende de animação. |
| D8 | **Mockups ilustrativos em CSS** (`.mock`, `.sheet-mock`) com selo “Ilustrativo”, `aria-hidden="true"` e legenda; nenhuma imagem finge ser captura de tela. | Não havia capturas reais disponíveis; a composição comunica a interface sem fabricar provas. Os pontos para capturas reais ficam marcados por comentários. |
| D9 | **Favicons e ícones derivados do símbolo oficial com PIL**, preservando a proporção quadrada: `favicon.png` (256, transparente), `favicon.ico` (16/32/48/64), `apple-touch-icon.png` (180, fundo grafite, opaco), `icon-192.png` e `icon-512.png` (fundo grafite, cantos arredondados para o manifest). | Atende à regra de não redesenhar/distorcer o símbolo e garante legibilidade em abas e telas iniciais. Geração feita com Pillow apenas no processo de criação dos assets; o site e o validador não dependem de PIL. |
| D10 | **Sem `sitemap.xml` e sem `canonical`/`og:url`** enquanto o domínio oficial não for definido. `robots.txt` permite tudo e não referencia sitemap; `sitemap.xml` será gerado com URLs absolutas quando o domínio existir. | Evita inventar domínio ou publicar sitemap tecnicamente inválido. O validador aceita sitemap ausente ou presente e válido. |
| D11 | **Open Graph com `og:image` local** (`assets/img/brand/logo-com-tipografia.png`) e `twitter:card=summary`; JSON-LD apenas na home. | Mantém todos os ativos locais, sem domínio inventado; JSON-LD cobre Organização, WebSite e SoftwareApplication sem ofertas nem avaliações. |
| D12 | **Conteúdo de produto em nível de capacidade**, remetendo detalhes nominais (lista das 45 calculadoras, nomes de abas não confirmados, condições comerciais) à documentação do pacote comercial e à proposta. | Não inventar além das fontes de verdade; ver `docs/CONTEUDO-E-COMPLIANCE.md`. |
| D13 | **Validador próprio em Python stdlib** (`scripts/check_site.py`), incluindo mini-DOM com `html.parser` e checagem AST dos imports do próprio script. | Sem dependências externas, executável em qualquer ambiente com Python 3.10+ (CI usa 3.12), com cobertura ampla de SEO, acessibilidade estática, segurança, conteúdo e marca. |
| D14 | **CI de validação + deploy no GitHub Pages** (`.github/workflows/validate.yml`): valida em push/PR e publica em todo push na `main`; `permissions: contents: read` no topo e `pages: write`/`id-token: write` somente no job `deploy` (environment `github-pages`). | Atualizado em 30/12/2026 após autorização expressa de deploy e habilitação do Pages (`build_type=workflow`). |
| D15 | **Links relativos com `.html` explícito** em todas as páginas. | Funciona em `file://`, em servidor local e em subdiretório, sem regras de reescrita. |

## 3. Capturas de tela reais — incorporadas

As capturas reais do produto **foram inseridas** (workbook de demonstração e License Manager, com dados fictícios nas legendas), mantendo os comentários HTML de marcação:

| Arquivo | Contexto do marcador | Capturas recomendadas (reais) |
|---|---|---|
| `index.html` | Seção “Por dentro do produto” (antes do mock de dashboards) | Visão geral de um dashboard real do workbook demo; composição `DASHBOARD` |
| `funcionalidades.html` | Seção “Transparência de escopo” (galeria) | Mapa de abas do workbook demo, telas de financeiro/comercial/estoque |
| `dashboards.html` | Após o cabeçalho da seção “Visão gerencial” | Dashboards reais do workbook demo (financeiro, comercial, estoque, CRM) |
| `licenciamento.html` | Após o fluxo de 3 etapas | License Manager (tela real, sem dados sensíveis), painel `LICENCA` no workbook, status do UOL Agent |

Formato dos marcadores:

```html
<!-- SCREENSHOTS:START
     Reservado para capturas de tela reais do produto — <contexto>.
     ...
-->
<!-- SCREENSHOTS:END -->
```

Regras aplicadas (capturas já inseridas):
1. Salvar as imagens em `assets/img/screenshots/` (criar o diretório), com nomes descritivos em minúsculas (ex.: `dashboard-financeiro.png`).
2. Usar `<figure>` + `<img>` com `alt` descritivo real, `width`/`height` explícitos, `loading="lazy"` e `<figcaption>` quando ajudar; nunca deixar `src` apontando para arquivo inexistente.
3. Capturas do License Manager não devem expor dados pessoais reais de titulares, chaves privadas ou segredos; usar dados de demonstração.
4. Não usar imagens geradas por IA, montagens ou mockups como se fossem capturas de tela; os mockups CSS atuais permanecem identificados como ilustrativos.
5. Após inserir, executar `python3 scripts/check_site.py` e capturar novamente as telas de conferência.

## 4. Domínio, sitemap e SEO — pendências

- **Domínio oficial:** não definido. Não há `CNAME`, `canonical`, `og:url` nem `sitemap.xml`.
- Quando definido:
  1. criar `sitemap.xml` com as 18 URLs indexáveis (excluir `404.html`), com `<loc>` absolutos;
  2. incluir `Sitemap: https://<domínio>/sitemap.xml` em `robots.txt`;
  3. adicionar `<link rel="canonical" href="https://<domínio>/<página>">` e `og:url` em cada página;
  4. trocar `og:image` para URL absoluta;
  5. rodar o validador (seção 10 valida `sitemap.xml` presente).
- `site.webmanifest` usa `start_url` e `scope` relativos (`./`), funcionando em qualquer subdiretório.
- `404.html` tem `meta robots="noindex, follow"`.

## 5. Publicação

- **Nada foi publicado, enviado (`git push`) ou alterado em remotos.** O remoto `origin` permanece como estava.
- Não há workflow de publicação; `.github/workflows/pages.yml` foi removido e o único workflow é `validate.yml`.
- Qualquer publicação exige autorização expressa do proprietário do projeto e deve seguir o checklist da seção 4 e das pendências abaixo.

## 6. Validação e checkpoint de renderização (2026-12-29)

- `python3 scripts/check_site.py` → resultado registrado no commit e na entrega (todas as seções OK, 0 falhas).
- Checkpoint de renderização com Google Chrome headless (`/usr/bin/google-chrome --headless --no-sandbox --disable-gpu`), arquivos salvos em `/tmp/opencode/website-shots/` (fora do repositório, não versionados):
  - `index-desktop-1440.png` — `index.html` em 1440×2400;
  - `funcionalidades-desktop-1440.png` — página de produto em 1440×2400;
  - `crm-desktop-1440.png` — módulo CRM em 1440×2400;
  - `licenciamento-desktop-1440.png` — licenciamento em 1440×3000;
  - `index-mobile-390.png` — `index.html` em 390×2000;
  - `crm-mobile-390.png` — `crm.html` em 390×2000;
  - `nav-mobile-open-390.png` — menu móvel aberto (teste visual com estado `nav-open`).
- Também foram inspecionadas visualmente capturas de página inteira da home, CRM, licenciamento, FAQ, 404 e menu móvel/submenu antes da entrega.

## 7. Lista consolidada de pendências

| Prioridade | Pendência | Responsável sugerido |
|---|---|---|
| Alta | Revisão jurídica profissional de `privacidade.html`, `termos.html` e `LICENSE-PROPRIETARIA.md` | Assessoria jurídica |
| Alta | Definir domínio oficial e gerar `sitemap.xml`, `canonical`, `og:url`, `robots.txt` | Proprietário do projeto |
| Média | Revisar conteúdo comercial (versão, condições de avaliação) antes de publicar | Proprietário do produto |
| Média | Auditoria de acessibilidade com leitor de tela e navegadores adicionais | Website |
| Baixa | Definir política de CSP no provedor de hospedagem escolhido | Website / infraestrutura |
| Bloqueante para publicar | Autorização expressa de publicação | Proprietário do projeto |
