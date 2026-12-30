# Conteúdo e Compliance — Website KORVETLIA SUITE

Este documento registra as regras editoriais e de compliance aplicadas ao site institucional, o que é afirmado com base em fatos do produto, o que **não** é afirmado e o que permanece pendente. Ele é a referência para qualquer edição futura de texto.

## 1. Fontes de verdade utilizadas

| Fonte | Uso no site |
|---|---|
| Briefing do projeto do website | Páginas obrigatórias, regras de design, SEO, proibições e entregáveis |
| `_planejamento/ARQUITETURA-GERAL.md` | Núcleo em planilhas, formatos, tabelas derivadas (`FIN_RECEBER`, `FIN_PAGAR`, `EST_SALDOS`), fluxos de integração, geração de `.ods` com recálculo |
| `_planejamento/CONTRATO-UOL.md` | Fluxo `.uolreq` → `.uollic` → `.uolstate`, comandos do UOL Agent, fingerprint sem IP/MAC, Ed25519/SHA-256, limites offline |
| `assets/img/brand/tokens.json` e `docs/IDENTIDADE-VISUAL.md` | Paleta, tipografia, regras de uso dos logotipos, aviso de licença e contato oficial |

Nenhum fato de produto foi adicionado além dessas fontes. Quando um detalhe não estava documentado (por exemplo, a relação nominal das 45 calculadoras ou nomes de abas de CRM), o texto foi mantido em nível de capacidade e remeteu à documentação do pacote comercial.

## 2. Política de alegações

### 2.1 O que o site afirma (e por quê)

- **Produto:** software empresarial de gestão integrada baseado em planilhas eletrônicas; CRM, ERP, BI, dashboards, financeiro, comercial, administrativo, operações/serviços, estoque, compras, vendas, produção, marketing, pessoas, documentos e controle fiscal gerencial; **45 calculadoras empresariais**; importação/exportação; backups.
- **Formatos:** `.xlsx` e `.ods` são os formatos nativos oficiais; CSV UTF-8, PDF e JSON servem para intercâmbio. O `.ods` é gerado a partir do mesmo modelo lógico com recálculo real e validação de equivalência — não é um `.xlsx` renomeado.
- **Compatibilidade:** workbook validado em LibreOffice Calc 26.2 (Linux) + `calamine`; Excel desktop, OnlyOffice, WPS e apps móveis de planilha são **não homologados** e não anunciados como suportados comercialmente. O Dashboard exporta XLSX/ODS/PDF nativos em desktop e mobile (sem LibreOffice).
- **Offline First / Local First:** sem telemetria, sem rastreamento, sem publicidade, sem conta em nuvem obrigatória, sem envio automático de dados; funções essenciais não dependem de servidores; dados no arquivo local do usuário.
- **Licenciamento UOL:** ativação por serial textual no Dashboard (KVS1 Ed25519 offline, chave pública de produção); uma compra = uma licença vitalícia = um único serial do titular, utilizável em todos os dispositivos do titular (Windows, Linux, macOS, Android e iOS/iPadOS), sem limite quantitativo; pagamento único, sem prazo de expiração, sem modalidade temporária, mensalidade ou renovação; licença individual, vedados compartilhamento, revenda e sublicenciamento; Computer ID local apenas informativo; chaves privadas nunca são distribuídas.
- **Localização:** pt-BR, R$, DD/MM/AAAA, validação de CPF/CNPJ, formas de pagamento Pix, boleto, cartão, transferência e dinheiro.
- **Público:** microempresas, pequenas empresas, autônomos, prestadores de serviços e comerciantes.
- **Contato e titularidade:** Korvetlia; `jonathandebritolabs@gmail.com`; `PROPRIETARY SOFTWARE — ALL RIGHTS RESERVED.`

### 2.2 O que o site **não afirma** (proibições editoriais)

O site **não afirma** e o validador (`scripts/check_site.py`) bloqueia, entre outros:

- números de clientes, usuários, empresas atendidas ou volume de negócios (“milhares de clientes”, “clientes ativos” etc.);
- posição de mercado (“líder de mercado”, “líder mundial”, “melhor do mercado”, “top N”);
- certificações, prêmios, selos, auditorias ou parcerias (“certificado”, “certificação”, “premiado”, “prêmio”, “ISO 9001”, “parceiro oficial”, “aprovado por”);
- depoimentos, avaliações, notas ou estrelas (“depoimento”, “5 estrelas”, “nota 5”, `aggregateRating` em JSON-LD);
- preços, planos, mensalidades, descontos ou condições comerciais fechadas — qualquer CTA comercial usa “Solicite uma proposta” / “Fale com a Korvetlia” via `mailto:`;
- CNPJ, razão social, endereço físico, telefone ou domínio próprio inventados;
- garantia de resultado, “100% seguro”, “impulsionado por IA” ou “inteligência artificial”;
- promessa de prazo de resposta do suporte;
- promessa de que o produto emite documentos fiscais, transmite declarações ou processa folha de pagamento;
- promessa de verificação on-line em tempo real, revogação instantânea de clientes offline ou DRM inviolável.

### 2.3 Escopo declarado com limites honestos

Estes limites aparecem explicitamente no site (não apenas em letras miúdas):

| Tema | O que o site diz |
|---|---|
| Fiscal | O controle fiscal é **gerencial**; o produto **não emite** NF-e, NFS-e ou NFC-e e não transmite declarações. Estimativas tributárias configuráveis estão sujeitas a validação profissional. |
| Pessoas | Controle gerencial; **não é folha de pagamento** nem obrigações trabalhistas oficiais. |
| Licença offline | Suspensão/revogação não se propagam automaticamente; valem após importação de nova licença/lista assinada ou reemissão. |
| Modo compatibilidade | Planilhas sem macros/adaptadores exibem painel informativo sem verificação criptográfica; apps móveis não executam o agente. |
| Proteção técnica | O licenciamento UOL é dissuasório/técnico; não impede cópia do arquivo nem substitui DRM robusto. |
| Dashboards/DRE | Ferramentas gerenciais; não substituem contabilidade oficial nem profissional habilitado. |
| Calculadoras | Ferramentas de apoio; não substituem contador, advogado ou profissional habilitado. |

## 3. Dados, privacidade e segurança no conteúdo

- O site não usa cookies, analytics, pixels, formulários, fontes ou scripts de terceiros. A única forma de contato é `mailto:`.
- O texto da Política de Privacidade diferencia: (a) dados do site (nenhum coletado automaticamente; logs técnicos do provedor quando publicado), (b) dados enviados voluntariamente por e-mail, (c) dados do produto (locais, no dispositivo do usuário) e (d) dados de licença (titular, e-mail e hash do dispositivo).
- Os mockups ilustrativos (`.mock` e `.sheet-mock`) são `aria-hidden="true"`, trazem o selo “Ilustrativo” e legenda informando que valores, nomes e situações são apenas exemplo visual. Nenhum dado pessoal real ou fictício identificável é usado.
- As capturas reais referenciadas em `assets/img/screenshots/` existem no repositório, têm `alt` descritivo e dimensões explícitas; os blocos mantêm os comentários `SCREENSHOTS:START/END`. Legendas identificam que o workbook e o License Manager usam dados de demonstração fictícios.

## 4. Minutas legais e revisão jurídica

- `privacidade.html` e `termos.html` estão marcados no topo como **minuta informativa sujeita a revisão jurídica profissional**, tanto na interface (`.draft-banner`) quanto no rodapé do texto.
- `LICENSE-PROPRIETARIA.md` também registra a necessidade de revisão jurídica profissional.
- Pontos que a revisão jurídica deverá confirmar: bases legais da LGPD, prazos de retenção, canal/encarregado de dados, transferência internacional, foro competente, limitações de responsabilidade e alinhamento com o EULA do produto. Nenhum desses pontos foi tratado como definitivo.

## 5. SEO e domínio

- Não foi inventado domínio. Por isso não existem `canonical`, `og:url`, `sitemap.xml` nem `Sitemap:` em `robots.txt`.
- `og:image` usa o logotipo local (`assets/img/brand/logo-com-tipografia.png`), conforme a orientação de usar apenas ativos locais.
- O JSON-LD usa `Organization`, `WebSite` e `SoftwareApplication` (`applicationCategory: BusinessApplication`, `operatingSystem: Windows, Linux`), sem `offers`, `price` ou `aggregateRating`.

## 6. Pendências de conteúdo

> Atualização: as capturas reais do workbook de demonstração e do License Manager já foram inseridas em `assets/img/screenshots/` e referenciadas nas quatro páginas previstas (com legendas de dados fictícios). Permanecem pendentes apenas domínio oficial/sitemap e revisão jurídica profissional.

2. Domínio oficial e `sitemap.xml`.
3. Revisão jurídica profissional.
4. Validação, pelo proprietário, de qualquer detalhe adicional de produto que se queira destacar (nomes de abas, lista nominal das calculadoras, condições comerciais). Enquanto não validado, o texto permanece no nível de capacidade.
5. Conferência final de versão comercial e ortografia antes da publicação.

## 7. Como validar alterações de conteúdo

```bash
python3 scripts/check_site.py
```

O validador falha se: surgirem alegações proibidas no texto visível, houver preço em R$ fora de mockup oculto, faltar aviso de licença/e-mail/marca, houver links quebrados, descrições duplicadas, título fora de hierarquia, recursos externos, scripts inline, tokens ausentes ou placeholder de captura removido/alterado. Palavras como “certificado”, “depoimento” e “líder de mercado” são bloqueadas mesmo que surjam em texto novo — se um termo legítimo precisar ser usado, revise primeiro esta política e o próprio validador de forma consciente.

---

## Atualização do Prompt Zero (29/12/2026)

- **Frase comercial vinculante:** “Preço e condições comerciais definidos mediante negociação. Solicite uma proposta personalizada.” consta do rodapé de todas as páginas e dos conteúdos principais de `index.html`, `licenciamento.html`, `faq.html` e `sobre.html`, verificada pelo validador (seção 12). Continua vedado publicar preço, plano, mensalidade, desconto, prazo de teste ou condição comercial fechada.
- **Licença compartilhada:** `licenciamento.html` informa que a licença é do produto `korvetlia-suite` e abrange planilhas, CLI e Dashboard no dispositivo licenciado, sem nova compra por interface.
- **LGPD/privacidade:** `privacidade.html` e `termos.html` identificam controlador e Encarregado (DPO) como `[PREENCHER — DADO NÃO INFORMADO]`, com canal provisório pelo e-mail oficial; descrevem dados locais, identificador app-scoped no mobile, transferência internacional (provedores de e-mail/hospedagem e GitHub) e retenção em definição. Nenhuma conformidade integral é afirmada.
- **Sem registro de marca/software:** o site não usa ® nem afirma registro de marca ou de software; o relatório preliminar de pesquisa de marca consta do repositório do produto.
- **Documentos legais:** `documentacao.html` lista as famílias de minutas (privacidade, jurídico, comercial, propriedade intelectual/SBOM, segurança) sem apresentá-las como aprovadas.
- **Validador:** seção 12 do `scripts/check_site.py` cobre esses pontos. Qualquer novo texto que mencione “registro”, “certificado” ou “®” deve ser avaliado antes de publicar (o bloqueio de “certificado” permanece por alegações comerciais enganosas).

---

## Condição comercial oficial — pagamento único e licença vitalícia (29/12/2026)

- **Modelo comercial:** pagamento único pelo licenciamento contratado + licença de uso vitalícia, sem prazo de expiração. Vedado criar assinatura, mensalidade, anuidade, renovação periódica obrigatória, cobrança recorrente, planos ou pacotes comerciais, ou modalidade de atualização paga não autorizada.
- **Frase obrigatória:** “Preço e condições comerciais definidos mediante negociação. Solicite uma proposta personalizada.” presente no rodapé das 19 páginas e nos conteúdos principais de `index.html`, `licenciamento.html`, `faq.html` e `sobre.html`; a frase anterior foi removida.
- **Política de preços:** sem preço público fixo e sem tabela obrigatória; o valor total exato e as condições de pagamento constam da proposta antes da aceitação e do contrato. A ausência de tabela pública não significa ausência de preço.
- **Licença compartilhada:** a licença vitalícia abrange interfaces/componentes incluídos na contratação, respeitados os limites de dispositivos e utilização acordados na proposta/contrato.
- **Atualizações vitalícias e gratuitas (regra vinculante posterior, 29/12/2026):** a licença inclui direito vitalício e gratuito a todas as atualizações e novas releases oficiais do mesmo Korvetlia Suite efetivamente desenvolvidas e oficialmente disponibilizadas, sem pagamento adicional — correções/segurança, melhorias, novas funcionalidades, novas releases/versões principais, ODS/XLSX, Dashboard desktop/mobile e demais componentes oficiais. Mudança de numeração/arquitetura/interface/tecnologia não é automaticamente produto novo; produtos independentes não estão incluídos. Não há obrigação de periodicidade/quantidade mínima nem de desenvolvimento; sem novas atualizações, o cliente continua usando a última versão licenciada. O direito não pode ser reduzido, restringido ou retirado unilateralmente.
- **Direitos x serviços:** o site lista separadamente direito vitalício de utilização; atualizações do produto, correções de segurança, novas funcionalidades, grandes atualizações de versão e compatibilidade; suporte técnico personalizado, manutenção, consultoria, treinamento e desenvolvimento sob encomenda (não automáticos); e downloads/recuperação. A licença vitalícia e o direito às atualizações não implicam contratação automática de suporte técnico personalizado, consultoria, treinamento ou desenvolvimento sob encomenda.
- **Validador:** seção 12 do `scripts/check_site.py` cobre a frase, a ausência de termos conflitantes, pagamento único/licença vitalícia, atualizações vitalícias e gratuitas e a documentação separada de serviços. Total: **17.508 verificações, 0 falhas**.
- **Pendências:** valores específicos de cada proposta são definidos individualmente pelo proprietário (não publicados); revisão jurídica profissional, dados cadastrais e domínio/sitemap continuam pendentes; o deploy no GitHub Pages foi autorizado em 30/12/2026 e automatizado no workflow de validação/publicação.
