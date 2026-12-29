# Roadmap — Website KORVETLIA SUITE

Estado atual: **site institucional completo em conteúdo e validado localmente, ainda não publicado**. As datas e prioridades abaixo são qualitativas; não há compromisso de prazo ou de publicação sem autorização expressa do proprietário do projeto.

## Concluído (2026-12-29)

- [x] Auditoria da identidade visual oficial e dos tokens de marca.
- [x] Definição da arquitetura de conteúdo (18 páginas institucionais + 404) e das regras de compliance.
- [x] Design system proprietário em CSS (grafite/aço/prata/cromado, tipografia local, sem CDN).
- [x] Implementação de todas as páginas em HTML estático, pt-BR, com links relativos.
- [x] Navegação desktop com mega menu de módulos e menu móvel acessível em JS vanilla.
- [x] Componentes ilustrativos em CSS (dashboards, planilhas, fluxo UOL) claramente rotulados como ilustrativos, sem dados de clientes.
- [x] Favicons e ícones do manifest derivados do símbolo oficial com PIL.
- [x] Validador estático `scripts/check_site.py` (somente stdlib) e workflow de CI apenas de validação.
- [x] Remoção do workflow de publicação automática e dos arquivos do site antigo.
- [x] Documentação do projeto: README, CHANGELOG, ROADMAP, licença proprietária, compliance, planejamento e identidade visual aplicada.
- [x] Minutas de Política de Privacidade e Termos de Uso.

## Próximo — pendências para publicação

- [ ] **Capturas de tela reais**: inserir imagens reais do workbook demo e do License Manager demo nos quatro pontos `SCREENSHOTS:START/END` (`index.html`, `funcionalidades.html`, `dashboards.html`, `licenciamento.html`), com `alt`, dimensões e `loading` adequados; nunca usar imagens geradas ou mockups como capturas.
- [ ] **Domínio oficial**: definir o domínio institucional com o proprietário; então gerar `sitemap.xml` com URLs absolutas (18 páginas indexáveis, sem `404.html`), adicionar `Sitemap:` em `robots.txt`, `canonical`, `og:url` e `og:image` absolutos.
- [ ] **Revisão jurídica profissional**: validar `privacidade.html`, `termos.html` e `LICENSE-PROPRIETARIA.md`, incluindo bases legais, retenção, foro e alinhamento ao EULA do produto.
- [ ] **Revisão de conteúdo pelo proprietário**: conferir versão comercial, nomenclatura de módulos e eventuais condições de avaliação antes de publicar.
- [ ] **Auditoria de acessibilidade com tecnologia assistiva real** (leitores de tela e navegação por teclado) e testes em navegadores adicionais.
- [ ] **Otimização de imagens** das capturas reais (WebP/PNG otimizado, dimensões responsivas) mantendo os arquivos-fonte.
- [ ] **Publicação**: somente após autorização expressa, com checklist de deploy aprovado pelo proprietário (este roadmap não autoriza publicação).

## Depois da publicação (ideias, sem compromisso)

- [ ] Página ou seção com perguntas de compatibilidade baseadas em casos reais relatados pelo suporte (sem inventar dados).
- [ ] Ampliação da documentação pública apenas quando existirem arquivos ou páginas reais para linkar.
- [ ] Revisão periódica de conteúdo e de segurança do validador.
- [ ] Avaliar `Content-Security-Policy` no provedor de hospedagem escolhido (o site já evita JS inline, estilos inline e recursos externos).

## Fora de escopo (decisões permanentes até revisão)

- Preços, planos, depoimentos, números de clientes, certificações, prêmios, endereço ou razão social inventados.
- Analytics, pixels, cookies de rastreamento, fontes via CDN ou scripts de terceiros.
- Emissão fiscal ou folha de pagamento como funcionalidades do produto.
- Publicação automática via GitHub Pages ou qualquer deploy sem autorização.
