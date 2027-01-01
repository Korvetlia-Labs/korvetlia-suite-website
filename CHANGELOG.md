# Changelog — Website KORVETLIA SUITE

# CHANGELOG — Website Korvetlia Suite

# CHANGELOG — Website Korvetlia Suite

## [0.6.0] — 2027-01-01

- Site atualizado para a release `v0.6.0` (Dashboard 0.6.0 + License Manager 1.2.0): ativação guiada em etapas com conferência prévia (`preview-kva`), mensagens de erro orientadas em português simples e Ajuda integrada pesquisável com glossário.
- Downloads, matriz de compatibilidade e links de integridade atualizados para `v0.6.0` e `SHA256SUMS.txt`; `v0.5.0` permanece preservada como release histórica.
- Capturas reais do Dashboard 0.6.0 renovadas (`minha-licença`, `exportar-planilha`) e nova captura da Ajuda integrada, geradas em Chrome headless sobre o binário real.
- Keyring público explicitado de forma honesta: apenas chaves públicas; ACTIVE valida novos artefatos, RETIRED apenas histórico e REVOKED é rejeitada.
- Validação: `check_site.py` sem falhas.

## [0.5.0] — 2027-01-01

- Site atualizado para a release `v0.5.0`: fluxo de licenciamento offline **KVS2 → KVR → KVA** com cota finita configurável e revogação **KRL**, limites offline honestos e rejeição de KVS1/chaves antigas.
- Links de download, notas e `SHA256SUMS.txt` atualizados para `v0.5.0`; FAQ, compatibilidade, documentos e política comercial alinhados.
- Capturas reais do Dashboard 0.5.0 substituídas (`minha-licença`, `exportar-planilha`, `relatórios`), geradas em Chrome headless sobre o app real.


Formato inspirado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). Datas no padrão AAAA-MM-DD.

## [2026-12-31] — Release oficial v0.5.0 (keyring sincronizado, IPA iOS não assinado)

- **Release v0.5.0 publicada:** `compatibilidade.html`, `licenciamento.html` e `index.html` atualizados para a release `v0.5.0` no GitHub Releases, com pacotes Windows x64/ARM64, Linux x86_64/ARM64, macOS Intel/Apple Silicon, Android (APK/AAB) e **IPA iOS ARM64 não assinado** (`korvetlia-suite-0.5.0-ios-arm64-unsigned.ipa`), explicitamente rotulado como não instalável em dispositivo sem assinatura Apple/Developer.
- **Keyring sincronizado com o License Manager:** o Dashboard 0.5.0 aceita a chave de produção `key_0d4fd685edbeda4f` e a chave ativa local `key_0d4fd685edbeda4f`; o site orienta obter o serial em **Licenças → Detalhes → Copiar serial KVS2/KVR/KVA**, não confundindo com `ACT-…`/`LIC-…`.
- **Validação:** `check_site.py` com 19 páginas, 0 falhas; links externos restritos aos assets oficiais da GitHub Release.

## [2026-12-31] — Release oficial v0.5.0 publicada (distribuição independente verificável)

- **Downloads reais:** `compatibilidade.html`, `licenciamento.html` e `index.html` atualizados com a release oficial `v0.5.0` no GitHub Releases: Windows x64/ARM64 (NSIS/MSI), Linux x86_64/ARM64 (`.deb`/`.rpm`/`.AppImage`), macOS Intel/Apple Silicon (`.dmg` ad-hoc) e Android (APK assinado + AAB para Google Play); iOS/iPadOS validado em simulador com `IOS-STATUS.txt` e IPA dependente de conta Apple Developer.
- **Integridade:** links para `SHA256SUMS.txt` e avisos de verificação Ed25519 (`arquivo.sig`), SBOM, `update-manifest.json` assinado e limites de homologação (SmartScreen/Gatekeeper, dispositivos físicos, lojas).
- **Validador:** `check_site.py` permite exclusivamente links externos oficiais da GitHub Release do produto (`Korvetlia-Labs/korvetlia-suite/releases/...`); scripts/imagens/CDNs continuam proibidos.
- `python3 scripts/check_site.py`: **19 páginas, 17.523 verificações, 0 falhas**.

## [2026-12-30] — Coerência jurídica/estado real 0.4.0 e ações atualizadas do Pages

- **Licença única do titular:** `LICENSE-PROPRIETARIA.md`, `docs/CONTEUDO-E-COMPLIANCE.md`, `licenciamento.html` e `compatibilidade.html` atualizados para remover resquícios de “licença por dispositivo/Computador autorizado”, “perpétua/temporária” e “serial rejeitado de outro computador”; a regra vigente é uma compra = uma licença vitalícia = o fluxo KVS2 → KVR → KVA com autorização individual por instalação, utilizável em todos os dispositivos/plataformas com limite finito e configurável de instalações autorizadas por licença (KVA individual por instalação), uso individual.
- **Estado real do Dashboard 0.4.0:** ODS e PDF do workbook completo agora são nativos em desktop e mobile (sem LibreOffice); Android tem APK/AAB de release assinados no CI (keystore nos secrets) mas nada foi publicado em loja/GitHub Releases; Windows/macOS/iOS seguem sem assinatura comercial e o pipeline de release falha fechado enquanto faltarem credenciais.
- **Workflow:** registro do deploy corrigido com `actions/configure-pages@v6` (`enablement: true`), `actions/upload-pages-artifact@v5` e `actions/deploy-pages@v5`, run `52801836316`/`52802101583` success.
- `python3 scripts/check_site.py`: **19 páginas, 17.523 verificações, 0 falhas**.

## [2026-12-30] — Licença única do titular e deploy automático no GitHub Pages

### Adicionado
- **Licença única do titular:** uma compra = uma licença = uma licença do titular com KVA individual por instalação para os dispositivos do titular autorizados por KVA individual (Windows, Linux, macOS, Android, iOS/iPadOS), com limite finito e configurável de instalações autorizadas por licença (KVA individual por instalação); licença individual não compartilhável/revendável/sublicenciável; Computer ID apenas informativo.
- **Deploy automático no GitHub Pages:** workflow `.github/workflows/validate.yml` valida em push/PR e publica no GitHub Pages em todo push na `main` (sem filtros de caminho), com `actions/configure-pages@v5` (`enablement: true`), `upload-pages-artifact@v3` e `deploy-pages@v4`; Pages habilitado via API (`build_type=workflow`), environment `github-pages` com branch policy `main`.
- Validador `check_site.py` atualizado para exigir o workflow de validação + deploy (permissões mínimas, sem provedores terceiros) — **19 páginas, 17.523 verificações, 0 falhas**.

## [2026-12-29] — Paridade ampliada, relatórios/PDF e segurança local (não publicado)

### Alterado
- **`licenciamento.html`:** downloads/“Disponível hoje” atualizado com relatórios gerenciais JSON/CSV/PDF nativo, 55 modelos CSV por entidade, autenticação local por token de sessão e validação de Host/Origin, permissões restritas de banco/backups; nenhum instalador/artefato fictício publicado.
- Capturas reais renovadas do Dashboard (`dashboard-minha-licenca.png`, `dashboard-exportar-planilha.png`, `dashboard-relatorios.png`).
- Validação: `python3 scripts/check_site.py` → **19 páginas, 17.530 verificações, 0 falhas**. Nenhum deploy executado.

## [2026-12-29] — Ativação por serial, Dashboard e planilha completa (não publicado)

### Alterado
- **`licenciamento.html`:** fluxo reescrito para ativação exclusiva por **solicitação KVR / autorização KVA no Dashboard** (Computer ID `uol-hw-v1`, serial KVS2/KVR/KVA Ed25519 emitido pelo License Manager privado, sem importar `.uolreq`/`.uollic`); Minha Licença com modalidade vitalícia, sem expiração, pagamento único, atualizações vitalícias gratuitas e planilha completa ODS/XLSX incluída sem segunda ativação; seção de downloads/releases honesta (nenhum instalador oficial publicado); novas capturas reais `dashboard-minha-licenca.png` e `dashboard-exportar-planilha.png`.
- **`index.html`, `offline.html`, `faq.html`, `privacidade.html`, `suporte.html`, `documentacao.html`:** linguagem alinhada ao fluxo de ativação por serial no Dashboard e à planilha completa independente; removida a orientação de importação de arquivos de licença pelo cliente.
- **`compatibilidade.html`:** matriz de ambientes atualizada (LibreOffice Calc 26.2 Linux homologado; Excel Desktop/OnlyOffice/WPS/mobile não homologados nesta build) e nova seção de plataformas/downloads com status real (Linux x86_64 compilado/testado localmente; Windows/Linux ARM64/macOS/Android/iOS/Tauri pendentes; nenhuma release publicada).
- **Validação:** `python3 scripts/check_site.py` → **19 páginas, 17.530 verificações, 0 falhas**. Nenhum deploy foi executado.

## [2026-12-29] — Atualização do Prompt Zero (governança, jurídico e comercial; não publicado)

### Alterado

- Rodapé de todas as 19 páginas com a frase comercial obrigatória: “Preço e condições comerciais definidos mediante negociação. Solicite uma proposta personalizada.”
- `index.html`, `licenciamento.html`, `faq.html` e `sobre.html` com a mesma frase nos conteúdos principais, mantendo a ausência de preços, planos ou condições fixas.
- `licenciamento.html`: cartão de vínculo esclarece que a licença é compartilhada entre as interfaces do produto (planilhas, CLI e Dashboard) no dispositivo licenciado, sem nova compra por interface.
- `privacidade.html`: identificação do controlador e do Encarregado (DPO) como `[PREENCHER — DADO NÃO INFORMADO]` (canal provisório pelo e-mail oficial), banco local do Dashboard, identificador app-scoped no mobile, transferência internacional (provedores de e-mail/hospedagem e GitHub) e retenção em definição.
- `termos.html`: frase comercial, placeholders de controlador/DPO e remissão às minutas.
- `documentacao.html`: nova seção “Documentos legais, privacidade e propriedade intelectual”.
- `scripts/check_site.py`: seção 12 com verificações de frase comercial, ausência de ® e de afirmação de registro de marca/software, termos de LGPD/DPO e seção de documentos legais.
- `README.md` e `docs/CONTEUDO-E-COMPLIANCE.md` atualizados com as regras desta etapa.

### Pendências

- Revisão jurídica profissional das minutas; preenchimento de dados cadastrais; definição de domínio oficial/sitemap; autorização expressa para publicação/deploy. Nenhum deploy foi realizado.

## [2026-12-29] — Atualizações vitalícias e gratuitas do mesmo produto (não publicado)

### Alterado

- **`licenciamento.html`:** seção de direitos atualizada — a licença inclui direito vitalício e gratuito a todas as atualizações e novas releases oficiais do mesmo KORVETLIA SUITE efetivamente desenvolvidas e oficialmente disponibilizadas, sem pagamento adicional (correções/segurança, melhorias, novas funcionalidades, novas releases/versões principais, ODS/XLSX, Dashboard desktop/mobile e demais componentes oficiais). Inclui regras de “mesmo produto” (numeração/arquitetura/interface/tecnologia não cria automaticamente produto novo), exclusão de produtos independentes, ausência de obrigação de desenvolvimento/periodicidade/quantidade mínima, continuidade de uso da última versão e separação de suporte personalizado/manutenção/consultoria/treinamento/desenvolvimento sob encomenda.
- **`faq.html`, `index.html`, `termos.html`, `sobre.html`, `documentacao.html` e CTAs:** textos atualizados para refletir as atualizações vitalícias e gratuitas; removida a redação que condicionava atualizações à oferta aceita.
- **`scripts/check_site.py`:** seção 12 ampliada para 224 verificações, incluindo termos obrigatórios das atualizações gratuitas e regras de mesmo produto/serviços separados. Resultado: **19 páginas, 17.508 verificações, 0 falhas**.
- **Documentação do site** (`README.md`, `CHANGELOG.md`, `docs/CONTEUDO-E-COMPLIANCE.md`) atualizada.

## [2026-12-29] — Condição comercial oficial: pagamento único e licença vitalícia (não publicado)

### Alterado

- **Frase comercial obrigatória** substituída em todas as páginas e nos documentos: “Preço e condições comerciais definidos mediante negociação. Solicite uma proposta personalizada.”
- **`licenciamento.html`:** removida a menção a licença perpétua/temporária; modalidade vigente é licença vitalícia, sem prazo de expiração, mediante pagamento único, sem mensalidade, anuidade, renovação obrigatória ou cobrança recorrente. Nova seção “Pagamento único e licença vitalícia” e cards separados para direito vitalício de utilização, atualizações do produto, correções de segurança, novas funcionalidades, grandes atualizações de versão, suporte técnico, manutenção, compatibilidade com novos sistemas operacionais e downloads/recuperação, com ressalva de que a inclusão depende da oferta aceita e não pode ser retirada unilateralmente.
- **`faq.html`:** pergunta sobre licença atualizada para vitalícia/mensalidade/renovação; novo item sobre o que está incluído além do direito de uso; resposta de preço com valor total exato na proposta, pagamento único e ausência de tabela pública.
- **`index.html`, `sobre.html`, `termos.html`, `documentacao.html` e CTAs:** textos atualizados com pagamento único, licença vitalícia e política de preços; `termos.html` registra valor total negociado antes da aceitação.
- **`scripts/check_site.py`:** nova frase comercial, bloqueio da frase antiga e de “perpétua/modalidade temporária”, verificações de pagamento único/licença vitalícia e dos nove itens de direitos/serviços (seção 12 com 206 verificações).
- **Documentação do site** (`README.md`, `CHANGELOG.md`, `docs/CONTEUDO-E-COMPLIANCE.md`) atualizada.

### Evidência

- `python3 scripts/check_site.py` → **OK — 19 páginas, 17.490 verificações, 0 falhas**.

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
