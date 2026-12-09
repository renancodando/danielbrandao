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

Cada seção tem um `.palco` decorativo com uma `.cena`. A arte é um SVG inline com `viewBox` nas coordenadas globais da faixa. Gradientes, filtros de brilho, ícones e a faísca ficam definidos uma única vez no topo do `body`. O DG usa a fonte `Monograma`, que é um recorte de Playfair Display só com D e G. A espessura vem de `text-shadow` em camadas, a face de vidro de `background-clip: text` e o bisel de um traço interno mascarado.

Abaixo de 841 px, a cena é reaproveitada com um `--u` local (`100cqi / --pw`), recortada na região `--px`/`--py` de cada seção. Textos, cartões, pilares, métricas e perguntas viram fluxo normal.

| Arquivo | Responsabilidade |
| --- | --- |
| `estilos/base/fundamentos.css` | Fontes, variáveis, normalização e foco |
| `estilos/componentes/interface.css` | Unidade, posicionamento, cabeçalho, botões e tipografia |
| `estilos/componentes/arte.css` | Materiais das formas SVG |
| `estilos/componentes/monograma.css` | Letras D e G em metal e vidro |
| `estilos/secoes/*.css` | Abertura, capítulos centrais e encerramento |
| `estilos/responsivo/movel.css` | Leitura em coluna para celulares e tablets |
| `estilos/animacoes/movimento.css` | Entradas, contadores, brilhos e rolagem |

As formas repetitivas (pedestais, plataforma, ondas) são geradas por script e inseridas entre comentários marcadores, como `<!--ONDAS-->`.
