# Animações e continuidade · RNCWEB

## Timeline

O palco decorativo é um único elemento sticky, sobreposto ao percurso no mesmo grid de `main`. A timeline nomeada acompanha a faixa de contenção de `main`, do alinhamento de sua borda inicial com o topo do visor até o alinhamento da borda final com a base do visor. Oito intervalos têm a mesma extensão. Cada capítulo mede ao menos `--altura-cena`; o capítulo final acrescenta um visor para que a reconstrução possa terminar com o palco ainda visível.

A posição inicial de cada capítulo é um múltiplo de 12,5%. O progresso local de 25%, 50% e 75% corresponde, respectivamente, a 3,125, 6,25 e 9,375 pontos percentuais depois daquele início. As transformações são interpoladas pelo navegador e retrocedem com a rolagem. A janela de leitura tem seu próprio sticky, deixando o texto entrar e sair no fluxo nativo sobre o palco que permanece em cena.

| Capítulo | Início | Transformação principal | Quadro estático |
| --- | ---: | --- | --- |
| A origem | 0% | DG montado, giro discreto, aumento da separação, abertura em leque | DG montado com anéis |
| Sobre | 12,5% | Lâminas abertas ganham inclinações independentes, os painéis entram quase de perfil | Lâminas metálicas suspensas |
| Soluções | 25% | Painéis se abrem sobre a base; no final, as faces se achatam e expõem as bordas | Quatro painéis alinhados sobre uma órbita |
| Metodologia | 37,5% | As mesmas oito elipses se organizam em quatro estágios e convergem para um feixe | Curvas alinhadas |
| Diferenciais | 50% | Os painéis ganham espessura e se encaixam em uma base comum | Quatro módulos apoiados |
| Resultados | 62,5% | Os mesmos módulos se elevam a partir da base; os marcos acompanham a mudança de direção | Colunas ilustrativas |
| Perguntas | 75% | As órbitas e os módulos se achatam em linhas horizontais e perdem intensidade | Linhas discretas |
| Contato | 87,5% | As órbitas se curvam, as faces recolhem e as lâminas voltam à posição de origem | DG reconstruído |

O monograma tem 16 lâminas por composição. O celular exibe oito lâminas no palco, preservando a face frontal, e quatro das oito órbitas. A superfície frontal combina contorno fino e gradiente recortado à tipografia. As faces laterais escuras de cada módulo usam pseudoelementos com rotação real no plano 3D. A espessura interpolável é controlada por `@property` quando disponível.

A revelação inicial e o reflexo que percorre as órbitas têm duração própria. O indicador sob o cabeçalho usa `scroll(root block)` para sinalizar o avanço pelo percurso. Montagem, posição, profundidade e opacidade das formas narrativas dependem da posição da rolagem. CSS aproxima a transformação entre tipos de geometria por alinhamento, rotação, achatamento e sobreposição. As letras e os módulos são famílias distintas de elementos e se cruzam de perfil nas duas passagens. As elipses, a base e os módulos persistem enquanto mudam de função.

Para ajustar um trecho, mantenha os tempos no arquivo `estilos/animacoes/fotogramas.css`. Os objetos usam proporções em unidades do contêiner e índices em variáveis personalizadas. As fallback estáticas são estilizadas em `estilos/componentes/composicoes-estaticas.css`. A página mantém rolagem, toque, teclado e links nativos.
