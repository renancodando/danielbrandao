# Arquitetura · RNCWEB

O site é uma página HTML5 em português brasileiro. Os oito capítulos são regiões semânticas com títulos próprios. A navegação usa fragmentos e a expansão de conteúdo usa `details` e `summary`. A página é independente de scripts, compilação, bibliotecas, fontes remotas e serviços externos.

| Diretório | Responsabilidade |
| --- | --- |
| `estilos/base` | Paleta, tipografia, dimensões globais, normalização e foco |
| `estilos/componentes` | Cabeçalho, botões, monograma, estrutura tridimensional e ilustrações estáticas |
| `estilos/secoes` | Composição editorial e componentes de leitura dos capítulos |
| `estilos/animacoes` | Ativação progressiva, vínculos com o scroll, fotogramas e movimentos de ambiente |
| `estilos/responsividade` | Densidade, cabeçalho, navegação móvel e movimento reduzido |

`estilos/principal.css` organiza a cascata. A paleta está em `base/fundamentos.css`. As imagens da experiência são produzidas no navegador por elementos decorativos ocultos de tecnologias assistivas. O pequeno arquivo ICO em `recursos/` é um favicon tipográfico em formato bitmap de ícone, usado somente na aba do navegador.

A direção de arte parte da referência anexada para propor um eixo editorial à esquerda e um DG monumental à direita na abertura. Linhas finas, régua circular e superfícies grafite mantêm o vocabulário de desenho técnico. A luz dourada vem do alto à esquerda e percorre arestas, metal e anéis. Na reconstrução, a composição se inverte. As formas da referência foram reinterpretadas em CSS. O projeto deixou de fora a paisagem, os cartões comerciais, os indicadores e o depoimento da referência.

Em celulares, a arte abre espaço vertical para os textos e o cabeçalho ganha uma segunda linha de navegação. Em visores baixos, navegadores sem timelines e modo de movimento reduzido, cada capítulo exibe um quadro estático com sua composição correspondente. Todas as seções continuam disponíveis em ordem de leitura.

A publicação pode usar qualquer servidor estático, inclusive em um subdiretório. Consulte [pendências](pendencias.md) antes de conectar canais de atendimento ou definir a URL de produção.
