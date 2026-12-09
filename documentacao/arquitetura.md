# Arquitetura · RNCWEB

## Quadro de referência

`--u` equivale a 1 px do quadro de 853 px. Em telas acima de 840 px, `--u = min(100cqi, 1920px) / 853`, e todo elemento posicionado usa `--x`, `--y` e `--w` nas coordenadas da referência. A classe `.pos` desconta o `--y0` da seção, então as coordenadas do HTML são as mesmas medidas no JPEG.

| Seção | Faixa Y | Altura |
| --- | ---: | ---: |
| Abertura | 0–305 | 305 |
| Sobre | 305–448 | 143 |
| Soluções | 448–585 | 137 |
| Metodologia | 585–695 | 110 |
| Diferenciais | 695–808 | 113 |
| Resultados | 808–925 | 117 |
| Depoimento e FAQ | 925–1068 | 143 |
| Contato | 1068–1280 | 212 |

## Camadas

Cada seção tem um `.palco` decorativo com uma `.cena`. A arte é um SVG inline com `viewBox` nas coordenadas globais da faixa. Gradientes, filtros de brilho, ícones e a faísca ficam definidos uma única vez no topo do `body`. O DG é vetor puro: os glifos D e G da Playfair Display 900 foram convertidos em `path` e encaixados nas caixas medidas na referência. Cada letra empilha halo difuso, espessura (cópias deslocadas do mesmo `path` via `<use>`), face de vidro, faixas e facetas em `mix-blend-mode: screen`, calor interno e bisel recortados por `clipPath`, e um fio de contorno. A fonte `Monograma` continua só no selo do cabeçalho.

Os títulos h2 seguem a referência: parte regular em Lato Light (`--titulo`) e destaque em Cormorant itálico 700. As rochas recebem textura procedural (`feTurbulence` + `feDiffuseLighting`) e a rampa em espiral da seção Sobre é uma hélice calculada, com paredes de vidro separadas em fundo e frente.

Abaixo de 841 px, a cena é reaproveitada com um `--u` local (`100cqi / --pw`), recortada na região `--px`/`--py` de cada seção. Textos, cartões, pilares, métricas e perguntas viram fluxo normal.

| Arquivo | Responsabilidade |
| --- | --- |
| `estilos/base/fundamentos.css` | Fontes, variáveis, normalização e foco |
| `estilos/componentes/interface.css` | Unidade, posicionamento, cabeçalho, botões e tipografia |
| `estilos/componentes/arte.css` | Materiais das formas SVG |
| `estilos/componentes/monograma.css` | Camadas do DG vetorial (vidro, bisel, brilho) |
| `estilos/secoes/*.css` | Abertura, capítulos centrais e encerramento |
| `estilos/responsivo/movel.css` | Leitura em coluna para celulares e tablets |
| `estilos/animacoes/movimento.css` | Entradas, contadores, brilhos e rolagem |

As formas repetitivas (pedestais, plataforma, ondas) são geradas por script e inseridas entre comentários marcadores, como `<!--ONDAS-->`.
