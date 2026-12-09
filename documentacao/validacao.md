# Validação · RNCWEB

## Navegadores e interface

A implementação foi verificada em Chromium 156, Firefox 153 e WebKit 26.5. O perfil iPhone 13 do Playwright simulou toque, DPR 3 e viewport de 390 × 664 CSS px no WebKit. Houve testes de toque na navegação e na expansão das perguntas tanto com animação quanto com movimento reduzido. A execução em Safari instalado num iPhone físico continua pendente.

No Chromium foram testados os visores de 320 × 568, 390 × 844, 768 × 1024, 844 × 390, 1280 × 720, 1440 × 900, 1920 × 1080, 2560 × 1440 e 3840 × 2160. As orientações vertical e horizontal foram cobertas. Os visores baixos e o Firefox usaram as composições estáticas. O documento manteve sua largura dentro da janela em todas as configurações. A navegação móvel ocupa uma segunda linha, que pode rolar dentro do próprio cabeçalho em larguras compactas.

O roteiro conferiu os oito capítulos, a grafia de Daniel Brandão, a face DG, a hierarquia de títulos, o destino de todos os links internos e a ausência de erros de rede e de JavaScript no console. A verificação com parser HTML5 estrito passou. O site entrega HTML, oito seções, CSS e favicon tipográfico. Os recursos de teste foram executados fora do projeto.

A navegação por teclado passou pelo link de salto, pelos destinos de navegação e pela expansão das cinco perguntas com Enter. O axe-core não encontrou violações nos cenários verificados em Chromium, Firefox e WebKit. A revisão corrigiu a divergência entre o rótulo acessível e o texto visível do link da marca. Os botões de contato levam à seção correspondente, onde a disponibilidade de atendimento está informada.

## Inspeção do movimento

Foram capturados 40 estados por visor no Chromium, a 1440 × 900 e 390 × 844. As capturas cobriram 0%, 25%, 50%, 75% e 100% do progresso local de cada um dos oito capítulos. O teste comparou o estado medido em 50% com o estado depois de retornar do fim da cena. Posição, transformação das lâminas e transformação dos módulos coincidiram. Uma segunda leitura no mesmo ponto também coincidiu, isolando os movimentos decorativos de ambiente.

A inspeção visual confirmou a separação do DG sem troca de palco, a passagem de painéis para linhas, a elevação ilustrativa das colunas e a reconstrução final. Nas passagens, a leitura se desloca naturalmente pelo visor enquanto a figura mantém sua continuidade. Em relação à referência, a abertura tem mais espaço reservado ao título e a última seção preserva a inversão editorial. Foram usados desenhos metálicos em CSS e luz controlada, sem reproduzir os cenários figurativos e os dados comerciais da referência.

## Desempenho

Lighthouse 12.8.2, Chromium 156 em modo headless, ambiente Cloud Linux, execução local sobre Python HTTP Server. A simulação mobile usou 412 × 823 CSS px, DPR 1,75, latência de rede de 150 ms, vazão de 1638,4 kbit/s e redução de CPU de 4×.

| Métrica | Medição de laboratório | Meta |
| --- | ---: | ---: |
| Desempenho mobile | 100 | ≥ 95 |
| Acessibilidade | 100 | ≥ 95 |
| SEO | 100 | ≥ 95 |
| LCP | 1,51 s | ≤ 2,5 s |
| CLS | 0 | ≤ 0,1 |
| TBT | 0 ms | Diagnóstico de laboratório |
| Transferência total | Aproximadamente 64 kB | Medição local |

A varredura de rolagem de 5 s mediu intervalos entre callbacks de `requestAnimationFrame` no Chromium headless da VM Cloud, limitada a 2 vCPU sobre AMD EPYC. Registrou 60 callbacks/s a 390 × 844 e 37,9 a 1440 × 900. Em desktop, o percentil 95 do intervalo foi de 66,7 ms. O volume maior de pixels e efeitos de composição é a limitação observada no ambiente. A revisão reduziu o número de máscaras em movimento, manteve o horizonte fixo, transferiu o progresso geral para uma régua de 1 px e reduziu a densidade de camadas móveis nos celulares. A meta de 60 FPS em desktop continua pendente de teste em hardware gráfico compatível.

INP de campo e experiência em iPhone físico precisam de medição após a hospedagem ou em dispositivo real. O TBT mede o bloqueio da thread principal durante a carga. A versão estática foi exercitada no WebKit em modo de movimento reduzido para cobrir o caminho que também é usado quando as timelines CSS estão indisponíveis.

Para repetir o Lighthouse, sirva a raiz com `python3 -m http.server 3000` e execute:

```sh
npx lighthouse@12.8.2 http://localhost:3000/ \
  --only-categories=performance,accessibility,seo
```
