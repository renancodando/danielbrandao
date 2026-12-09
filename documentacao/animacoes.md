# Movimento · RNCWEB

As oito cenas usam timelines CSS de rolagem. A página mantém a rolagem, as âncoras e os controles nativos. Avançar, parar e voltar determina a posição da arte. Cada elemento móvel recupera o mesmo estado ao retornar à mesma posição.

## Abertura e encerramento

Na abertura desktop, o quadro permanece fixo por um trecho enquanto as letras se separam. As paredes extrudadas deslizam, os tambores se afastam, o mostrador inclina e os anéis externos abrem espaço. O efeito usa as letras vetoriais e as estruturas do desenho existente. Três anéis CSS em perspectiva aparecem durante a travessia. Em celular, a área da arte fica fixa por um trecho mais curto e os deslocamentos são reduzidos. O título e os botões continuam no fluxo de leitura.

O encerramento executa a desmontagem em sentido inverso à medida que a seção entra no visor. Os arcos se fecham e as duas letras se recompõem. Os pontos de luz que dependiam de `animateMotion` agora usam as mesmas trajetórias em `offset-path`, com a distância calculada pela posição de rolagem.

## Capítulos

| Cena | Transformação |
| --- | --- |
| Sobre | A rampa abre, as paredes de vidro sobem e o pulso percorre a trajetória. |
| Soluções | Os planos giram em perspectiva e se alinham ao entrar no visor. |
| Metodologia | O feixe de ondas muda de amplitude e o pulso percorre o eixo. |
| Diferenciais | Os pilares se aproximam em direções alternadas e a base se alinha. |
| Resultados | As colunas sobem a partir da base enquanto a linha conduz a leitura dos valores. |
| Perguntas | As lâminas abrem em leque. Em celular o movimento passa para o quadro do depoimento. |

`movimento.css` registra as timelines, a régua do cabeçalho e os controles de acessibilidade. `travessia.css` define os quadros de abertura e contato. `capitulos.css` contém os movimentos locais. A régua usa `scroll(root block)`; as cenas usam timelines `view()`. Sem suporte às timelines ou com movimento reduzido, cada cena apresenta o quadro estático completo. Links e controles permanecem disponíveis nos dois modos.
