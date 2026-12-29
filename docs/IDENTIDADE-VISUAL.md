# IDENTIDADE VISUAL OFICIAL — KORVETLIA SUITE

## Arquivos originais fornecidos

- `logo com tipografia.png` — 1254 × 1254 px, RGBA, logotipo metálico "K" + tipografia "Korvetlia Suite".
- `logo sem tipografia.png` — 1254 × 1254 px, RGBA, símbolo metálico "K".

Os arquivos foram fornecidos em `/home/divertidamente/Documentos/Korvetlia Suite/` e
preservados sem alteração em `00_REFERENCIAS/IDENTIDADE_VISUAL/` (repositório do produto)
e em `assets/branding/originais/` (License Manager e Website).

**Regras:** não redesenhar, não distorcer, não trocar cores, não recortar a tipografia,
não aplicar filtros. Redimensionamentos devem manter a proporção quadrada original.

## Paleta extraída dos arquivos originais (RGBA, pixels opacos)

A análise dos pixels opacos (α > 230) mostra uma identidade monocromática metálica:
preto/grafite, aço escovado com leve viés frio azul-acinzentado, prata e cromado/branco.
Cores representativas observadas: `#080808`, `#F8F8F8`, `#888898`, `#9898A8`,
`#686878`, `#B8B8C8`, `#787888`, `#A8A8B8`, `#C8C8D8`, `#D8D8E8`, `#484858`, `#585868`.

### Tokens oficiais da marca

| Token | Hex | Uso |
|---|---|---|
| `--kv-black` | `#050608` | fundo mais profundo, tela de abertura |
| `--kv-graphite-950` | `#0A0B0E` | fundo institucional principal |
| `--kv-graphite-900` | `#111318` | superfície/barra lateral |
| `--kv-graphite-850` | `#171A20` | superfície elevada |
| `--kv-graphite-800` | `#1E222A` | cards e cabeçalhos de tabela |
| `--kv-graphite-700` | `#2A2F39` | bordas fortes / hover |
| `--kv-steel-600` | `#3C434F` | divisórias e séries de gráfico |
| `--kv-steel-500` | `#56606E` | texto secundário em fundo claro / série |
| `--kv-steel-400` | `#7A8594` | texto auxiliar |
| `--kv-steel-300` | `#9AA4B2` | texto desabilitado / ícones |
| `--kv-silver-200` | `#C3CBD6` | prata de destaque discreto |
| `--kv-silver-100` | `#E2E7EE` | superfícies claras / fundos de cards no workbook |
| `--kv-chrome` | `#F7F9FC` | fundo claro principal / texto sobre escuro |
| `--kv-white` | `#FFFFFF` | texto de máximo contraste |
| `--kv-accent` | `#C8D0DA` | brilho metálico / linha de destaque |

### Cores semânticas (apenas para estados funcionais, uso discreto)

| Token | Hex | Significado |
|---|---|---|
| `--kv-success` | `#4E9F6E` | ativo, recebido, conforme |
| `--kv-success-bg` | `#12291D` | fundo escuro de sucesso (UI escura) |
| `--kv-warning` | `#C9A14A` | atenção, vencendo, estoque baixo |
| `--kv-warning-bg` | `#2B2414` | fundo escuro de atenção |
| `--kv-danger` | `#C95C5C` | vencido, revogado, erro |
| `--kv-danger-bg` | `#2C1618` | fundo escuro de erro |
| `--kv-info` | `#6B93B8` | informação, pendência neutra |
| `--kv-info-bg` | `#15222E` | fundo escuro de informação |

**Não usar verde, azul ou roxo como cor institucional.** Cores semânticas nunca dominam a tela.

## Tipografia

- UI e documentos: pilha de fontes locais (sem CDN): `"Segoe UI", "Inter", "Helvetica Neue", Arial, sans-serif`.
- Títulos e números executivos: mesma família, pesos 600/700, com `letter-spacing` moderado em rótulos maiúsculos.
- Workbook: `Calibri`/`Carlito` (métrica compatível no LibreOffice), com fallback do sistema.
- Não baixar fontes de terceiros sem licença compatível.

## Aplicação

### License Manager e Website
- Fundos grafite/preto, superfícies em cinza-escuro, bordas sutis `rgba(200,208,218,0.12)`.
- Texto principal `--kv-chrome`/branco; secundário `--kv-steel-300`/`--kv-silver-200`.
- Destaques em prata; no máximo um brilho metálico discreto (borda superior/linha).
- Logo com tipografia: tela de abertura, página inicial, cabeçalho quando houver espaço, Sobre.
- Símbolo sem tipografia: ícone, navegação compacta, favicon, avatar institucional.
- Contraste mínimo WCAG AA (4,5:1 para texto normal).

### Workbook (planilhas)
- Fundo claro `#F7F9FC`/branco para leitura e impressão; faixas de título em grafite.
- Cabeçalho institucional grafite `#111318` com texto cromado e linha prata.
- Cabeçalho de tabela `#2A2F39` com texto branco.
- Convenção funcional:
  - Entrada manual: branco `#FFFFFF`, borda fina aço `#C3CBD6`, texto grafite.
  - Fórmula automática: cinza-prata `#E2E7EE`, texto grafite, bloqueada.
  - Resultado/destaque: `#EEF2F6` com texto em negrito e borda esquerda prata.
  - Configuração: `#EDEFF2` com rótulo de seção.
  - Alerta/atenção: fundo `#FBF3E0`; erro/vencido: `#FBE9E9`; sucesso `#E7F3EC`.
  - Informação complementar: `#F4F6F9` com texto `#56606E`.
- Gráficos: séries em `#2A2F39`, `#56606E`, `#7A8594`, `#9AA4B2`, `#C3CBD6`; semânticas só quando o dado for semântico.

## Arquivos de tokens

Os tokens acima estão em `tokens.json` nesta pasta e devem ser copiados/adaptados para
cada repositório (`assets/branding/tokens.json`, `assets/css/tokens.css`, etc.).

---

## Implementação no website (design system)

Esta seção registra como a identidade oficial foi aplicada no site institucional
(`assets/css/styles.css`, `assets/js/main.js`, páginas na raiz).

### Arquivos de marca no repositório

| Arquivo | Uso |
|---|---|
| `assets/img/brand/logo-com-tipografia.png` | Hero da página inicial, página Sobre, rodapé de todas as páginas e `og:image` |
| `assets/img/brand/logo-sem-tipografia.png` | Símbolo no cabeçalho compacto e origem dos favicons/ícones |
| `assets/img/brand/tokens.json` | Fonte dos tokens de cor, tipografia, e-mail e aviso de licença |
| `assets/img/favicon.ico`, `favicon.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` | Derivados do símbolo oficial com PIL, proporção quadrada preservada |

Os dois logotipos originais **não são editados, recortados, recoloridos ou distorcidos**.
Os derivados são apenas redimensionamentos do símbolo (com fundo grafite `#0A0B0E` nos
ícones de app/touch e cantos arredondados nos ícones do manifest).

### Cabeçalho: símbolo + wordmark

O lockup com tipografia é quadrado (1254 × 1254 px) e, em altura de cabeçalho (68–76 px),
a tipografia interna fica pequena demais. Por isso:

- **Cabeçalho (todas as páginas):** símbolo oficial em 38 px (34 px no mobile) + wordmark
  tipográfico em texto (`KORVETLIA` / `SUITE`, caixa alta com `letter-spacing`), separados
  por uma linha vertical sutil. O wordmark é texto real, não uma recriação do logotipo.
- **Hero da página inicial:** emblema em card de aço escovado com o lockup completo
  (≈ 196 px), moldura de 1 px, linha cromada superior e legenda “Gestão integrada em planilhas”.
- **Página Sobre:** lockup completo no mesmo estilo de emblema.
- **Rodapé:** lockup completo em 132 px (112 px no mobile) acima da descrição institucional.

### Tokens CSS

Os tokens oficiais foram declarados em `:root` com os mesmos nomes e valores de
`tokens.json` (`--kv-black`, `--kv-graphite-950` … `--kv-info-light`), conferidos
automaticamente por `scripts/check_site.py`. Tokens derivados (não substituem os oficiais):

| Token derivado | Valor | Uso |
|---|---|---|
| `--surface-page` | `#0A0B0E` | Fundo institucional |
| `--surface-1/2/3` | `#111318` / `#171A20` / `#1E222A` | Superfícies e cards |
| `--border-soft` | `rgba(200,208,218,0.10)` | Divisórias discretas |
| `--border` | `rgba(200,208,218,0.14)` | Bordas de cards e tabelas |
| `--border-strong` | `rgba(200,208,218,0.24)` | Hover, foco e ênfase |
| `--metal-text` | gradiente `#FFFFFF → #E2E7EE → #B4BDC9 → #8D97A6` | Apenas palavras-chave do `h1` e números de destaque |
| `--metal-fill` | gradiente `#FFFFFF → #D7DEE7 → #AFB9C6` | Botão primário (texto grafite) |
| `--chrome-line` | gradiente horizontal cromado com transparência nas pontas | Filetes de 1 px no topo de seções/cards e rodapé |
| `--brushed` | `repeating-linear-gradient` vertical de 1 px a 3,5% de opacidade | Textura de aço escovado em seções alternadas, emblema e rodapé |
| `--font-sans` | `"Segoe UI", "Inter", "Helvetica Neue", Arial, sans-serif` | Toda a interface |
| `--font-mono` | `"Cascadia Mono", "Consolas", "SFMono-Regular", "Liberation Mono", monospace` | Códigos, extensões e comandos |
| `--font-workbook` | `Calibri, Carlito, "Segoe UI", Arial, sans-serif` | Mockups de planilha |

### Tipografia e hierarquia

- `h1`: `clamp(2,15rem, 4,6vw, 3,7rem)`, peso 700, `letter-spacing` −0,028em, largura máxima
  de 20–26 caracteres em páginas internas.
- `h2`: `clamp(1,65rem, 3vw, 2,5rem)`; `h3`: `clamp(1,15rem, 1,6vw, 1,35rem)`.
- Rótulos (`.eyebrow`): 12 px, caixa alta, `letter-spacing` 0,18em, com filete de 26 px à esquerda.
- Corpo: 16 px / 1,65; texto principal `--kv-silver-100`, títulos `--kv-chrome`, apoio
  `--kv-steel-300` (contraste AA sobre `#0A0B0E`), texto decorativo `--kv-steel-400`.
- Palavras-chave metálicas (`.text-metal`) aparecem com moderação (apenas no `h1` da home e
  em números de destaque); há fallback de cor sólida.

### Componentes

- **Botões:** primário em gradiente cromado com texto grafite e sombra interna; secundário
  translúcido com borda aço; fantasma sem borda; tamanhos `sm`, padrão e `lg`.
- **Cards:** gradiente vertical `#1E222A → #0E1015`, borda `--border`, raio 14 px, sombra
  profunda e realce de 1 px no topo ao passar o mouse. Variantes `card--accent`, `card--flat`
  e `card--feature`.
- **Seções:** alternância entre fundo base `#0A0B0E` e `.section--alt` (grafite + textura
  escovada + filetes), espaçamento vertical `clamp(64px, 8vw, 112px)`.
- **Heros internos:** `.page-hero` com brilho radial discreto, breadcrumbs, eyebrow, `h1`,
  lead e tags; linha cromada na base.
- **Mockups ilustrativos:** `.mock` (painel com barra de janela, sidebar, KPIs, gráfico de
  barras em CSS e lista de situações de exemplo) e `.sheet-mock` (planilha clara `#F7F9FC`
  dentro de moldura escura, com células de entrada brancas, fórmula `#E2E7EE`, resultado
  `#EEF2F6` com borda esquerda prata e estados semânticos suaves). Sempre com selo
  “Ilustrativo”, `aria-hidden="true"` e legenda; nunca usados como capturas de tela.
- **Fluxos:** `.license-flow` (3 colunas com conectores e numeração `01–03`) e `.steps`
  (passos numerados); `.flow` disponível como alternativa em 3 colunas.
- **Tabelas:** `.table-wrap` com rolagem horizontal e `.data-table` (cabeçalho grafite
  `#1E222A`, linhas com divisórias suaves, `caption` e `scope`).
- **FAQ:** `<details class="faq-item">` com ícone + / × desenhado em CSS, sem JS.
- **Callouts:** informativo (neutro), atenção (âmbar semântico) e lista de pendências.
- **Rodapé:** 4 colunas (marca com lockup completo, Módulos, Institucional, Atendimento),
  linha inferior com `KORVETLIA SUITE · e-mail · PROPRIETARY SOFTWARE — ALL RIGHTS RESERVED.`
  e links Privacidade · Termos · Suporte.

### Movimento

- Transições curtas (0,2–0,28 s) em hover de botões/cards e abertura de menu.
- Revelação no scroll (`.reveal-ready [data-reveal]`) só é ativada por JS quando há
  `IntersectionObserver` e o usuário não prefere movimento reduzido; sem JS, tudo fica visível.
- `@media (prefers-reduced-motion: reduce)` desliga transições, animações e `scroll-behavior`.

### Responsividade

- Abordagem mobile-first com breakpoints principais em 1180 px (compactação da navegação),
  1140 px (menu móvel em painel vertical), 900 px, 680 px e 420 px.
- Itens de grade recebem `min-width: 0` para evitar overflow horizontal; mockups reduzem
  colunas (sidebar vira faixa superior, painel secundário é ocultado, KPIs em 2 colunas).
- Nenhuma rolagem horizontal da página em 390 px; tabelas e abas de planilha rolam dentro
  de seus contêineres.

### Regras de uso (resumo)

1. Não usar verde, azul ou roxo como cor institucional; cores semânticas (`--kv-success`,
   `--kv-warning`, `--kv-danger`, `--kv-info`) só em estados funcionais (ex.: “Recebido”,
   “Vence em 3 dias”, “Em aberto”) e em pequenas doses.
2. Não criar gradientes coloridos, vidro colorido, neon ou sombras coloridas; o único brilho
   é metálico/neutro.
3. Não alterar os logotipos originais; novos tamanhos devem manter a proporção 1:1.
4. Não usar fontes externas, ícones de fonte ou bibliotecas de terceiros; ícones são SVG
   inline com `stroke="currentColor"` e `aria-hidden="true"`.
5. Manter o contraste mínimo AA: texto principal e títulos em `--kv-chrome`/`--kv-silver-100`;
   textos de apoio em `--kv-steel-300` ou mais claro.
