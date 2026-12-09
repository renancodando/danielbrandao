# Validação · RNCWEB

- Comparação lado a lado com o JPEG de referência em 853 × 1280 px, DPR 1, recorte por seção.
- Chromium (Playwright) em 390 × 844, 768 × 1024, 853 × 1280 e 1440 × 900, com e sem movimento reduzido.
- Largura do documento igual à do visor em todos os tamanhos testados e nenhum erro de console.
- Contadores conferidos no estado final (5, 120, 97, 42, 67 e 120).

## Coreografia de rolagem

- Teste das oito cenas em cinco posições de progresso. Depois de avançar, a volta ao estado intermediário reproduziu a matriz visual. O estado também ficou estável quando a posição da rolagem se manteve.
- Chromium verificado de 320 × 568 a 3840 × 2160, em retrato e paisagem. WebKit verificado com iPhone 13 emulado nas duas orientações. O Firefox disponível apresentou a composição estática.
- Nenhuma animação autônoma em execução no carregamento. O teste com movimento reduzido registrou zero animações.
- Âncoras internas, link de salto, painéis de soluções e FAQ conferidos. O axe-core não apontou violações nas verificações de desktop e celular. A largura do documento coincidiu com a da janela e o carregamento passou sem erros de console.

### Fluidez e carregamento

A varredura de 5 s no Chromium 156 headless, em uma VM de 2 vCPU, registrou 60 callbacks/s em 390 × 844 e em 853 × 720. Em 1440 × 900 foram 37,7 callbacks/s, com percentil 95 do intervalo de 33,4 ms. Essa é uma medição de laboratório da varredura e a meta de 60 FPS em desktop segue em aberto. O grupo de brilho agregado foi removido durante a animação para reduzir a composição repetida do DG. O acabamento menor permanece em cada letra.

Lighthouse mobile 12.8.2, com a prévia servida via gzip, registrou 96 em desempenho, 100 em acessibilidade e 100 em SEO. O LCP foi de 2,42 s, o CLS foi de 0 e o TBT foi de 0 ms. A transferência total foi de aproximadamente 249 kB. Com o servidor simples sem compressão, a execução anterior registrou 76 em desempenho e aproximadamente 625 kB transferidos. O INP de campo e a avaliação em iPhone físico ainda precisam de medição.
