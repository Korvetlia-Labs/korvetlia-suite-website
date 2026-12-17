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

- **Versão estável atual: 0.1.0** (canal stable, release privada para
  distribuição autorizada).
- `v0.1.0` permanece como pré-release histórica.

Plataformas na release estável: Linux x86_64 (AppImage/DEB/RPM), Linux ARM64
(AppImage; DEB/RPM com estrutura verificada) e Windows x64 (portátil e
instalador). macOS, Android, iOS e Windows ARM64 **não** estão na release
estável: faltam assinatura/notarização, keystore de produção ou validação.

Este site público não publica executáveis nem links para arquivos privados;
a distribuição é controlada. Os checksums ficam no `SHA256SUMS.txt` da
release.

---

### ☕ Apoie meus projetos

Gostou do meu trabalho? Sua contribuição ajuda a manter e desenvolver softwares, aplicativos, ferramentas digitais e projetos open source.

<a href="https://www.buymeacoffee.com/jonathandebrito" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me a Coffee" style="height: 60px !important;width: 217px !important;" ></a>

<a href="https://botapix.com/s/jonathandebrito" target="_blank"><img src="./support/pix.png" alt="Apoie com um Pix" style="height: 60px !important; width: 217px !important;" ></a>
