# Arquitetura

## Quadro de referência

Cada seção ocupa `100svh`. O conteúdo fica em um `.quadro` de 1672 × 941 unidades, centralizado. A unidade vem de `--u: min(100vw / 1672, 100svh / 941)`, então qualquer medida tirada da referência vira `calc(N * var(--u))`. Textos usam `.pos` com `--x`, `--y` e `--w` em pixels da referência.

## Cenas em SVG

As cenas são desenhadas por código Python e injetadas no `index.html` entre os marcadores `<!--CENA:nome-->` e `<!--/CENA:nome-->`:

```bash
python3 ferramentas/cenas.py
```

- `ferramentas/origami.py` é o motor. Faz faces com gradiente de luz, fitas (bordas Catmull-Rom reamostradas por comprimento de arco, com faixas lisas ou em degradê), leques de pregas, arestas acesas (`gume`), brilhos (`luz`) e sangria automática para telas mais largas que o quadro.
- `ferramentas/cenas.py` compõe as seis cenas: `heroi`, `solucoes`, `metodologia`, `diferenciais`, `resultados` e `contato`.

Toda cena tem três camadas (`camada--fundo`, `--meio` e `--frente`). O parallax move cada camada inteira por `transform`, com profundidade `--prof`. O DG da abertura fica em `#h-dg` e é reaproveitado no reflexo do piso via `<use>`.

## Estilos

| Pasta | Conteúdo |
| --- | --- |
| `estilos/base` | fontes, tokens, reset, quadro e tipografia compartilhada |
| `estilos/componentes` | papel (cores das facetas), cabeçalho, botões e painel fixo 0X / 06 |
| `estilos/secoes` | um arquivo por seção |
| `estilos/animacoes` | revelação, desenho das arestas, pulsação das luzes |
| `estilos/responsivo` | celular e telas retrato |

## Comportamento

`scripts/site.js` cuida de:

- revelação por `IntersectionObserver`;
- seção ativa no menu e no contador;
- barra de progresso;
- parallax só em ponteiro fino;
- contagem dos números;
- menu móvel;
- validação do formulário.
