# Animações e continuidade · RNCWEB

Cada faixa define a timeline CSS local `--andamento`. O navegador interpola as transformações durante a entrada ou a saída da faixa. As áreas editoriais ficam no fluxo normal, permitindo uma composição compacta e rolagem nativa. Faixas de metal, superfícies escuras e reflexos cruzam visualmente as juntas dos capítulos.

| Capítulo | Intervalo | Transformação |
| --- | --- | --- |
| A origem | `exit 0% exit 100%` | Separação de lâminas em três planos móveis e expansão da órbita frontal |
| Sobre | `entry 0% entry 100%` | Lâminas de vidro abrem com inclinações independentes |
| Soluções | `entry 0% entry 100%` | Painéis entram sobrepostos em perspectiva inversa e se alinham sobre a base |
| Metodologia | `entry 0% exit 65%` | Os mesmos trajetos curvos saem de um feixe disperso para uma direção comum |
| Diferenciais | `entry 0% entry 100%` | Cinco peças se alinham com a plataforma |
| Resultados | `entry 0% entry 100%` | Seis colunas ganham altura com origem fixa na base |
| Perguntas | `entry 0% entry 100%` | As folhas deslizam e formam uma sequência atrás da nota |
| Contato | `entry 0% entry 100%` | As mesmas regras do DG são executadas no sentido inverso para recompor lâminas e órbita |

Abertura e encerramento têm instâncias distintas da mesma geometria CSS. Os perfis das lâminas, os raios orbitais e os materiais são reutilizados. A continuidade é construída pelo desenho das juntas e pela sobreposição das formas vizinhas. O indicador de avanço no cabeçalho usa `scroll(root block)`. A tipografia inicial usa uma transição temporal curta.

A maioria dos fotogramas varia transformação e opacidade. Em celulares fora da largura de referência, a composição responsiva reposiciona a arte e reduz a quantidade de lâminas. No modo de movimento reduzido e em navegadores sem suporte às timelines, cada faixa apresenta seu estado estático completo. Os links, painéis e perguntas usam controles nativos.
