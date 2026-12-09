# Movimento

- **Entrada das cenas:** as camadas surgem com opacidade e escala, e as arestas douradas se desenham via `stroke-dashoffset` (`pathLength="1"`).
- **Luzes:** cada luz tem núcleo e halo, pulsa devagar e usa `mix-blend-mode: screen`.
- **Parallax:** o JS escreve `--px` e `--py` no movimento do ponteiro. Cada camada se desloca conforme `--prof` (-6, 12 e 26), sempre na GPU.
- **Conteúdo:** elementos com `data-revelar` entram em sequência, com atraso dado por `--ordem`.
- **Painel:** o contador 0X / 06 troca com animação, e o trilho segue a rolagem.
- **Movimento reduzido:** com `prefers-reduced-motion`, tudo fica estático e visível.
