# Arquitetura · RNCWEB

A página tem oito seções HTML5 em português brasileiro. As âncoras levam aos capítulos e ao contato. Os painéis de soluções e as perguntas se abrem com `details` e `summary`. O favicon tipográfico em ICO aparece na aba do navegador.

| Arquivo | Responsabilidade |
| --- | --- |
| `estilos/base/fundamentos.css` | Paleta, tipografia, dimensões globais, normalização e foco |
| `estilos/componentes/interface.css` | Navegação, botões, foco e rodapé |
| `estilos/componentes/monograma.css` | Silhuetas das letras, lâminas, metal, órbitas e base do DG |
| `estilos/componentes/metal.css` | Faixas curvas, luzes pontuais, material compartilhado e ícones CSS |
| `estilos/secoes/abertura.css` | Cabeçalho, escala de referência e composição da abertura |
| `estilos/secoes/capitulos.css` | Sobre, soluções, metodologia e juntas entre as faixas |
| `estilos/secoes/encerramento.css` | Pilares, colunas, perguntas e contato |
| `estilos/animacoes/percurso.css` | Timelines locais, estados interpolados e alternativas |

A unidade `--unidade` é uma fração da largura da composição. A 853 px, cada unidade equivale a 1 px no desktop. As oito faixas ocupam 308, 146, 130, 108, 114, 132, 142 e 200 unidades, respectivamente. Os elementos artísticos usam percentuais dentro de cada faixa e as zonas de leitura seguem o alinhamento da referência. Larguras compactas e tablets de toque reorganizam arte, texto e controles. A precisão das coordenadas se refere ao quadro de referência de desktop.

O DG é desenhado como duas silhuetas normalizadas por curvas Bézier CSS em `clip-path: shape()`. A letra D tem um recorte interno com preenchimento par-ímpar. Dezesseis lâminas deslocadas criam espessura em desktop. A face frontal usa máscaras, gradientes cônicos e lineares, arestas de contraste e reflexos direcionais. Os anéis frontal e traseiro ocupam níveis separados. Navegadores sem `shape()` recebem o monograma tipográfico com acabamento metálico.

O JPEG fornecido orientou as medidas e serviu como entrada das comparações de laboratório. O site entrega somente HTML, CSS e o favicon. Datas, estatísticas e depoimento do original deram lugar a princípios, etapas e conteúdo conceitual à espera de aprovação. O nome institucional é Daniel Brandão. Consulte [pendências](pendencias.md) para configurar atendimento e domínio.
