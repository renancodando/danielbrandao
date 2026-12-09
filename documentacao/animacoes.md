# Movimento · RNCWEB

Todas as animações ficam em `prefers-reduced-motion: no-preference`. Sem movimento, a página mostra a composição final completa.

- Abertura: texto e indicadores entram em sequência, o DG sobe com desfoque, os números contam com `@property --n`.
- DG: reflexo varrendo a face (`background-position`), fagulhas subindo e luz percorrendo a órbita (`animateMotion`).
- Linhas de luz: trilha da trajetória, eixo da metodologia e linha de ascensão usam `stroke-dashoffset` com `pathLength="100"`.
- Cartões flutuam, nós da metodologia acendem em sequência e o pilar central respira.
- Com `animation-timeline: view()`, textos surgem na rolagem, colunas crescem da base e as métricas contam ao entrar na tela.
- Com `animation-timeline: scroll()`, o cabeçalho ganha fundo ao rolar.
- As perguntas abrem com altura animada via `::details-content` e `interpolate-size`.
