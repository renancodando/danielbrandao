# Validação · RNCWEB

## Comparação com o JPEG original

A referência e as duas renderizações foram comparadas à resolução de 853 × 1280 px, DPR 1. A revisão foi capturada no Chromium 156, com movimento reduzido para medir a composição montada e sem zoom ou redimensionamento. O quadro anterior foi obtido do commit `2d0cca1`. O arquivo completo lado a lado e os oito recortes à escala 1:1 foram entregues fora do repositório.

O erro absoluto médio RGB compara os três canais de cada pixel na escala de 0 a 255. A mesma faixa de pixels foi usada nas duas versões. O cálculo inclui as diferenças editoriais exigidas para nome, métricas, trajetória, depoimento e contato.

| Capítulo | Faixa Y em px | Erro anterior | Erro atual | Correção e diferenças observadas |
| --- | ---: | ---: | ---: | --- |
| Abertura | 0–308 | 37,90 | 35,43 | Logo, chamada e painéis nas zonas do JPEG. D e G com contornos independentes, base em três níveis e órbita anterior cruzando a face. Os recortes, a rugosidade, a refração e os pontos de luz ainda divergem do original. |
| Sobre | 308–454 | 35,96 | 33,78 | Vidro, título central e quatro marcos com curva à direita. Datas substituídas por princípios. As lâminas e o arco apresentam espessuras e reflexos próprios. |
| Soluções | 454–584 | 43,00 | 34,22 | Quatro planos interativos, inclinações independentes, plataforma elíptica e texto à esquerda. Os ícones e a densidade de luz no pedestal são diferentes. |
| Metodologia | 584–692 | 45,07 | 25,84 | Feixe de curvas e quatro nós, com texto à esquerda. O traçado, o número de fios e as posições de cruzamento variam. |
| Diferenciais | 692–806 | 44,29 | 34,66 | Cinco volumes e peça central elevada sobre o mesmo plano. As faces superiores e os reflexos nas juntas diferem do JPEG. |
| Resultados | 806–938 | 43,61 | 31,43 | Seis colunas, linha de ascensão e legenda à direita. Os valores comerciais foram substituídos por rótulos ilustrativos. A refração nas colunas tem acabamento próprio. |
| Perguntas | 938–1080 | 33,34 | 30,65 | Vidro e nota à esquerda, perguntas nativas à direita. A nota ocupa o lugar do depoimento. A quinta pergunta aumenta a densidade no lado direito. |
| Contato | 1080–1280 | 46,49 | 40,82 | DG reconstruído à esquerda, chamada e botão à direita. A curva externa, o volume da base e as reflexões no piso ainda apresentam diferenças. |
| **Total** | **0–1280** | **40,80** | **34,14** | **Os oito intervalos foram alinhados. A diferença média de pixels diminuiu 16,3%.** |

A comparação documenta a fidelidade de distribuição das faixas e a aproximação dos materiais. O JPEG contém iluminação, trajetórias, superfícies, paisagem figurativa e tipografia que produzem diferenças residuais na composição procedural.

## Comportamento

O Playwright conferiu 0%, 25%, 50%, 75% e 100% do progresso local de cada faixa. Os valores de transformação mudaram nos cinco pontos. A comparação em 50%, depois de avançar ao fim e voltar, reproduziu a mesma matriz CSS. A posição mantida sem rolar também reproduziu o mesmo estado.

O teste cobriu Chromium 156, Firefox 153 e WebKit 26.5. Em WebKit, o perfil iPhone 13 foi verificado em retrato e paisagem. O Firefox exerceu a composição estática. O Chromium verificou as configurações de 320 × 568 até 3840 × 2160, com retrato e paisagem. A largura do documento permaneceu igual à largura útil do visor. Foram validados o link de salto, todos os fragmentos internos, os quatro painéis interativos e as cinco perguntas, incluindo a abertura exclusiva pelo teclado. O axe-core não apontou violações nos cenários auditados. O parser HTML5 estrito não apontou erros.

## Desempenho de laboratório

Lighthouse 12.8.2 com Chromium 156 headless, na VM Cloud Linux, servindo a raiz por HTTP local. O perfil mobile simulou 412 × 823 CSS px, DPR 1,75, rede de 150 ms e CPU 4× mais lenta.

| Métrica | Resultado | Meta |
| --- | ---: | ---: |
| Desempenho mobile | 99 | ≥ 95 |
| Acessibilidade | 100 | ≥ 95 |
| SEO | 100 | ≥ 95 |
| LCP | 1,66 s | ≤ 2,5 s |
| CLS | 0 | ≤ 0,1 |
| TBT | 0 ms | Diagnóstico de laboratório |

A varredura percorreu a página em cinco segundos no Chromium headless sobre a VM limitada a 2 vCPU. A taxa média de callbacks de `requestAnimationFrame` foi de 60,0/s em 390 × 844, 59,6/s em 853 × 720 e 48,6/s em 1440 × 900. No último cenário, o percentil 95 do intervalo foi de 33,4 ms. Há mais área a compor em 1440 px. A revisão deixou fixas as grandes faixas metálicas, limitou a interpolação às lâminas e fios representativos e manteve as formas base. O objetivo de 60 FPS em desktop, o INP de campo e a execução em iPhone físico seguem pendentes de medição.
