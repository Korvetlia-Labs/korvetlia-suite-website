# Korvetlia Suite — website institucional

Site público e estático do Korvetlia Suite, produto da Korvetlia Labs.
O repositório do produto (`Korvetlia-Labs/korvetlia-suite`) é **privado**;
este repositório contém apenas a presença institucional pública.

## Conteúdo

- `index.html` — página inicial (produto, recursos, plataformas, privacidade, distribuição).
- `privacidade.html` — descrição técnica de privacidade.
- `404.html` — página de erro do GitHub Pages.
- `assets/` — CSS, JS e imagens derivadas da identidade oficial.
- `scripts/check_site.py` — validação sem dependências (HTML, links locais,
  acessibilidade básica, segredos).
- `.github/workflows/pages.yml` — validação + publicação no GitHub Pages.

## Regras do site

- Não publicar código-fonte, modelos internos, credenciais, chaves ou
  arquivos de configuração do Suite.
- Não anunciar versões, downloads ou funcionalidades que não existam.
- Não usar analytics, cookies, fontes externas ou scripts de terceiros.
- Manter a identidade visual oficial em tons de cinza; o logo não deve ser
  redesenhado (apenas redimensionado tecnicamente).

## Desenvolvimento

Pré-visualização local:

```bash
python3 -m http.server 8000
# abra http://localhost:8000/
```

Validação:

```bash
python3 scripts/check_site.py
```

## Publicação

O workflow `.github/workflows/pages.yml` roda a validação e publica somente
os arquivos do site em `_site`. Requer o GitHub Pages configurado com
"Source: GitHub Actions" no repositório.

URL publicada (Pages de projeto):
`https://korvetlia-labs.github.io/korvetlia-suite-website/`.

Os campos `canonical`, `og:url`, `og:image` e o `sitemap.xml` usam essa URL
absoluta. Se um domínio próprio for adotado, atualize esses valores e o
`robots.txt`.

## Licença

Conteúdo e marca © Korvetlia Labs. Todos os direitos reservados. O site é
público para leitura; isso não concede licença sobre marca, textos ou
imagens.


## Status da release

A release `v0.1.0` do Korvetlia Suite está publicada como **pré-release**:
https://github.com/Korvetlia-Labs/korvetlia-suite/releases/tag/v0.1.0

Artefatos disponíveis: Linux (x86_64 e ARM64), Windows x64, macOS (ARM64,
Intel e Universal2), Android (APK/AAB) e iOS (IPA não assinado). Todos os
builds são não assinados; Windows ARM64 permanece em investigação.

Os checksums (SHA256) de cada artefato estão publicados no `SHA256SUMS.txt`
dentro do pacote de CI correspondente.
