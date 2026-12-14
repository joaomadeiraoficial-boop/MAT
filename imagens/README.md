# Imagens — MAT

Esta pasta é reservada a **imagens de apresentação** do projeto (figuras para
README, artigo e divulgação). Atualmente o material visual do site permanece em
`MAT_Refinado_0_1/assets/`, porque é servido diretamente pelas páginas PHP.

## Imagens do site

| Pasta | Conteúdo | Formato |
| --- | --- | --- |
| `MAT_Refinado_0_1/assets/eras/` | 25 imagens de eras e subperíodos (pré-história ao digital) | WebP, qualidade 82 |
| `MAT_Refinado_0_1/assets/inflexoes/` | 9 imagens de pontos de inflexão | WebP, qualidade 82 |

Eras: `prehistoria`, `antiguidade`, `medieval`, `moderna`, `industrial`,
`digital`, `contemporanea`, com subperíodos (por exemplo,
`prehistoria__neolitico`, `industrial__segunda_revolucao`).

Inflexões: `revolucao_neolitica`, `escrita_burocracia`,
`revolucao_cientifica`, `impressao_tipografica`, `revolucao_industrial`,
`eletricidade_massa`, `mobilizacao_mundiais`, `transistor_computacao`,
`rede_global`.

## Origem e licença

As imagens foram convertidas de PNG para WebP sem alteração de conteúdo. São
usadas pelo Atlas (`app/AtlasReais.php`) e pela tela de pontos de inflexão
(`app/PontosInflexao.php`), que já aceitam a extensão `.webp`.

Textos e imagens estão licenciados sob **CC BY-NC-ND 4.0**: atribuição
obrigatória, sem uso comercial e sem obras derivadas. O código-fonte é MIT.
Consulte [`../LICENSE`](../LICENSE).

## Como citar uma imagem

Use o título do projeto, o nome do arquivo e a data de acesso, por exemplo:

> MAT — Modelagem da Aceleração Tecnológica. `revolucao_industrial.webp`.
> Acesso em: 12 dez. 2026.

## Imagens de apresentação

Ao adicionar novas figuras nesta pasta, prefira:

- formato WebP ou SVG para diagramas;
- nomes descritivos em minúsculas, sem espaços;
- resolução adequada à leitura em tela;
- crédito e licença no próprio README ou na legenda.
