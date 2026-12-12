# SERN — Modelagem estrutural

**Versão** — v0.1, 10 de dezembro de 2026. **Escopo** — projeto do software experimental para o TCC II. A issue #3 foi desenvolvida sobre a `main` que já incorporava a issue #1, no merge `517eb1e`. A interface local e o motor independente seguem a especificação oficial v0.2 e a metodologia integrada. [Issue #3](https://github.com/CarlosCESS23/SERN/issues/3) · [Especificação v0.2](../requisitos/SERN_especificacao_software_requisitos_v02.md)

## 1. Diagramas e inserção na monografia

As cinco vistas de classes descrevem um único modelo. A visão geral apresenta os vínculos entre configuração, dados, execução e resultados. As quatro vistas de detalhe mostram atributos, operações e relações de cada área. Um nome repetido identifica a mesma classe. Os retângulos que trazem apenas o nome remetem à vista em que a classe está detalhada.

| Figura | Conteúdo |
| --- | --- |
| [Classes — visão geral](../../workers/worker3/resultados/SERN_diagrama_classes_v01.svg) | Registro de configuração, lote, tentativa, modelo, avaliação e comparação. |
| [Classes — dados do MIND-small](../../workers/worker3/resultados/SERN_diagrama_classes_dados_v01.svg) | Validação, manifesto, impressões, referências a notícias, menções tipadas e rótulos segregados. |
| [Classes — execução e registros](../../workers/worker3/resultados/SERN_diagrama_classes_execucao_v01.svg) | Configuração, condições, lote, rastreio das tentativas, persistência e exportação. |
| [Classes — treino e ranking](../../workers/worker3/resultados/SERN_diagrama_classes_treino_v01.svg) | Treino, seleção, reajuste, modelo TensorFlow/Keras e ordenação da lista completa. |
| [Classes — avaliação e comparação](../../workers/worker3/resultados/SERN_diagrama_classes_avaliacao_v01.svg) | Métricas, população avaliável, pareamento e análise fatorial. |
| [Componentes](../../workers/worker3/resultados/SERN_diagrama_componentes_v01.svg) | Entradas locais, responsabilidades do motor e contratos de dependência. |

As figuras foram dimensionadas individualmente para A4 em retrato. A monografia usa margem esquerda de 30 mm e direita de 20 mm, dando 160 mm de largura de texto. Para inserir as figuras, use a visão geral no capítulo de projeto e coloque os detalhes na sequência ou no apêndice, conforme o espaço disponível. A figura de execução e registros ocupa cerca de 207 mm de altura a `\textwidth` e pode ficar em uma página de figuras. Para modelos maiores, a divisão por responsabilidade conserva as relações nas vistas relevantes e mantém a letra legível. [Configuração de página da monografia](../../monografia/main.tex#L48)

O XeLaTeX usado na monografia aceita PDF vetorial via `graphicx`. Converta cada SVG selecionado para PDF com `rsvg-convert -f pdf -o figura.pdf figura.svg` e insira-o com `\includegraphics[width=\textwidth]{figura.pdf}`. Os SVGs são os originais destinados a essa conversão.

As fontes editáveis estão em dois arquivos. O fonte de classes contém cinco blocos PlantUML nomeados e gera cinco SVGs em uma execução. [PlantUML de classes](../../workers/worker3/resultados/SERN_diagrama_classes_v01.puml) · [PlantUML de componentes](../../workers/worker3/resultados/SERN_diagrama_componentes_v01.puml)

## 2. Classes e relações

| Área | Responsabilidades e invariantes |
| --- | --- |
| Dados | `PreparadorMIND` valida caminhos, arquivos, campos, datas, chaves e referências e registra diagnóstico antes de produzir `ParticoesMIND`. O manifesto identifica arquivos e regras, e delimita as visões acessíveis a cada etapa. `Impressao` tem chave composta por origem e ID, hora registrada e listas ordenadas de histórico e candidatos. `Noticia` distingue menções tipadas de título e resumo. `RotulosTeste` guarda as relevâncias separadas da projeção oferecida à pontuação. |
| Configuração e execução | `ConfiguracaoExperimento` registra os parâmetros, modo, sementes, dimensão comum e orçamento conforme o protocolo. `Condicao` é a enumeração da matriz fatorial. O `Orquestrador` valida, identifica lotes e encadeia as etapas. Cada `TentativaExecucao` identifica uma condição e uma semente, conserva estado, eventos, ambiente, versão do código, escolhas de validação e referência a eventual tentativa anterior. Um novo disparo registra um novo ID. |
| Treino e ranking | `Treinador` ajusta modelos independentes por condição e semente, seleciona hiperparâmetros e épocas na validação interna e reaplica as escolhas congeladas no reajuste. A tentativa registra os artefatos de modelo por etapa, inclusive checkpoints válidos. `ModeloNeural` mantém os parâmetros aprendidos em TensorFlow/Keras. `GeradorRanking` usa escores para ordenar os candidatos por impressão e produz `Ranking` com posição, escore e ID de notícia. |
| Métricas e comparação | `CalculadorMetricas` usa rankings completos e a relevância permitida em cada etapa. `Avaliacao` registra o vínculo com o teste, a versão das relevâncias, a população avaliável, exclusões, denominador e métricas. `ComparadorFatorial` valida pareamento e calcula efeitos e intervalos. `ComparacaoFatorial` registra os quatro resultados de origem, o lote, a semente de treino e a semente de reamostragem. |
| Persistência e exportação | `RepositorioExperimental` é o contrato de registro e consulta local. As tentativas e os artefatos ficam disponíveis por ID, com distinção entre falha, evidência parcial e saída finalizada. `ExportadorEvidencias` consulta registros, aplica as restrições de conteúdo e grava a saída com referência de origem. |

### Semântica das relações UML

| Relação | Justificativa |
| --- | --- |
| Lote → configuração e configuração → partições | Cada lote usa uma configuração registrada, que aponta para um manifesto validado. Uma mesma configuração pode ser reutilizada em lotes distintos. Alterações de parâmetro geram novo registro. |
| Lote ◆— tentativa | A tentativa integra o histórico de um único lote. Um lote pode ser identificado antes de registrar a primeira tentativa. A composição expressa pertencimento, e a política de retenção dos registros é definida na persistência. |
| Tentativa → tentativa anterior | Uma nova tentativa pode referenciar uma anterior. A multiplicidade permite mais de uma nova tentativa referenciar a mesma anterior e preserva os IDs e diagnósticos de cada registro. |
| Partições → impressão e impressão → notícia | As visões referenciam os registros do manifesto. A validação e o reajuste podem referenciar impressões de 14/11 em etapas diferentes. Notícias podem aparecer em múltiplos históricos e listas de candidatos. A ordem e as repetições são propriedades das listas, além das multiplicidades mostradas. |
| Tentativa — modelo e tentativa — avaliação | Uma tentativa pode ter vários artefatos de modelo, identificados por etapa, e até uma avaliação final. A validação interna gera evidências de seleção. Ela é registrada na tentativa antes do reajuste. |
| Avaliação ◆— ranking | Os rankings do teste integram a avaliação da tentativa de origem, incluindo as listas das impressões inelegíveis para cálculo de métricas. |
| Comparação → avaliação | Cada comparação concluída por semente referencia quatro avaliações compatíveis, uma por condição. A comparação referencia resultados existentes, que permanecem consultáveis individualmente. |
| Dependências tracejadas | Um serviço usa parâmetros ou saídas do outro elemento. A dependência do calculador em relação a `RotulosTeste` limita o contrato de acesso às relevâncias à etapa de métricas. O enum é usado para restringir a condição selecionada. |

## 3. Componentes e contratos

O painel Streamlit é a preferência de interface local para T01–T04. A linha de comando é outra entrada do mesmo motor. Ambos usam o contrato de **Operação local**, provido pela gestão de experimentos. O contrato prevê validar as origens, confirmar configuração, iniciar execução, recuperar estados e resultados e solicitar exportação. O adaptador que integra o painel ao motor depende da decisão D02.

| Componente ou contrato | Responsabilidade e dependência |
| --- | --- |
| Preparação | Lê insumos locais, valida estrutura, produz partições e manifesto e oferece as projeções autorizadas. O contrato **Rótulos do teste** é provido pela preparação e requerido pelo cálculo de métricas. |
| Gestão de experimentos | Valida parâmetros e condições, controla a ordem, invoca os módulos conforme o modo e publica estados e saídas via contrato de registros. Em execução final, encadeia a avaliação após reajuste válido e a comparação após reunir avaliações comparáveis. |
| Treino, validação e reajuste | Usa dados de ajuste e validação nos períodos autorizados e o núcleo TensorFlow/Keras. Registra escolhas por condição e semente e persiste artefatos válidos por etapa. |
| Núcleo neural | Aprende representações e expõe pontuação. Mantém histórico e representação da notícia e aplica hora e menções conforme a condição. |
| Pontuação e ranking | Usa a entrada de teste sem rótulos e o modelo reajustado e congelado. Gera o ranking antes da união com relevância no cálculo de métricas. |
| Cálculo de métricas | Recebe ranking e relevância. Aplica a população avaliável comum e publica NDCG@10 e Recall@10 por impressão e agregadas. |
| Comparação fatorial | Usa resultados por impressão e agrupamento interno por usuário. Confere as referências de origem, listas, relevâncias e população e retorna contrastes e intervalos por semente. |
| Registros e artefatos | Contrato provido pela persistência local e usado pela gestão de experimentos e pela exportação. Registra identificadores e transições e disponibiliza consultas por execução ou lote. O formato de armazenamento depende de D04. |
| Exportação | Recupera evidências permitidas. O pacote vincula configuração, protocolo, semente, métricas disponíveis, estado e, quando concluídos, contrastes e intervalos. O tratamento de dados brutos e derivados segue RNF08. |

No diagrama de componentes, o triângulo vazado aponta para o contrato que o provedor realiza. As demais setas tracejadas saem do consumidor e apontam para o componente ou contrato de que depende. Essa notação documenta dependências lógicas. A configuração de processos e o formato físico dos registros dependem das decisões D02 e D04.

## 4. Controles do protocolo

| Condição | Histórico | Hora registrada | Menções tipadas notícia–entidade |
| --- | --- | --- | --- |
| A (0,0) | Sim | Ausente | Ausente |
| B (1,0) | Sim | Sim | Ausente |
| C (0,1) | Sim | Ausente | Sim |
| D (1,1) | Sim | Sim | Sim |

As condições compartilham objetivo, dimensão e controles. A hora é codificada ciclicamente. A representação semântico-relacional usa menções de título e de resumo conforme o tipo, com entidades do vocabulário aprendido no ajuste. Histórico vazio recebe vetor nulo. ID de notícia novo recebe identidade e viés neutros, com contribuição de menções válidas em C e D. A agregação por tipo é nula quando o conjunto válido está vazio.

| Etapa | Origem e datas de 2019 | Controle no projeto |
| --- | --- | --- |
| Treino inicial | `train`, 09–13/11 | Pareia cada positivo com um negativo exposto sem clique na própria impressão. Os pares são compartilhados por etapa e semente e permanecem fixos durante as épocas. |
| Validação interna | `train`, 14/11 | Avalia listas completas e seleciona parâmetros e épocas pela NDCG@10 antes do teste. O piloto termina no fluxo de treino e validação. |
| Reajuste final | `train`, 09–14/11 | Reinicia com as escolhas congeladas e regenera pares para o período de reajuste. |
| Teste final | `dev`, 15/11 | Reordena todos os candidatos expostos, com desempate determinístico por ID. O calculador acessa cliques depois do ranking. |

O cálculo usa até dez posições e a lista ideal da mesma impressão para NDCG@10. As métricas agregadas usam a média aritmética por impressão em `Q`, conjunto comum com candidatos e ao menos um clique. Com `Q` vazio, as métricas ficam indisponíveis e o motivo é registrado. Na comparação, o pareamento usa métrica, semente, protocolo, chave de impressão, candidatos, relevância e população compatíveis. O bootstrap é pareado por usuário, com reposição, preservação da multiplicidade e recálculo da média por impressão. O projeto mantém os sete contrastes previstos em RF10 e os ICs percentílicos de 95%, inicialmente com 1.000 reamostragens. [Metodologia](../../monografia/metodologia/metodologia.tex) · [Especificação v0.2, §§ 4 e 8](../requisitos/SERN_especificacao_software_requisitos_v02.md)

## 5. Rastreabilidade

Cada linha vincula um requisito funcional à operação correspondente do Worker 02 e aos elementos que a realizam. Os vínculos e telas seguem a § 10 da v0.2. [Casos de uso do Worker 02](../uml/SERN_casos_de_uso_especificacoes_v01.md)

| Requisito | Caso de uso | Tela ou operação interna | Classes | Componente |
| --- | --- | --- | --- | --- |
| RF01 | UC01 | T02 | `PreparadorMIND`, `ParticoesMIND` | Preparação |
| RF02 | UC01 | T02 e validação interna | `PreparadorMIND`, `Impressao`, `Noticia` | Preparação |
| RF03 | UC01 | T02 e particionamento | `ParticoesMIND`, `Impressao`, `RotulosTeste` | Preparação |
| RF04 | UC02 | T02 | `ConfiguracaoExperimento`, `Condicao` | Gestão de experimentos |
| RF05 | UC02, UC03 | T02 e seleção interna | `ConfiguracaoExperimento`, `TentativaExecucao`, `Treinador` | Gestão de experimentos e treino |
| RF06 | UC03 | T03 | `Orquestrador`, `LoteExperimental`, `TentativaExecucao`, `Treinador`, `ModeloNeural` | Gestão de experimentos, treino e núcleo neural |
| RF07 | UC03, UC06 | T01, T03, T04 | `TentativaExecucao`, `RepositorioExperimental` | Persistência local e gestão de experimentos |
| RF08 | UC04 | T03 e ordenação interna | `Impressao`, `ModeloNeural`, `GeradorRanking`, `Ranking` | Pontuação e ranking |
| RF09 | UC04 | T04 e cálculo interno | `CalculadorMetricas`, `RotulosTeste`, `Avaliacao` | Cálculo de métricas |
| RF10 | UC05 | T04 e análise interna | `ComparadorFatorial`, `ComparacaoFatorial`, `Avaliacao` | Comparação fatorial |
| RF11 | UC05, UC06 | T04, entrada por T01 | `RepositorioExperimental`, `Avaliacao`, `Ranking`, `ComparacaoFatorial` | Painel e persistência local |
| RF12 | UC06 | T04 | `ExportadorEvidencias`, `RepositorioExperimental` | Exportação |

| Requisito transversal | Decisão de projeto |
| --- | --- |
| RNF01 | Manifesto, versão do protocolo, escolhas congeladas, sementes, ambiente e artefatos por tentativa dão suporte à reprodução. |
| RNF02 | As projeções de ajuste, pontuação e métricas e o contrato de rótulos limitam o acesso aos dados da etapa autorizada. |
| RNF03 | IDs de lote e tentativa, chaves de impressão e referências de comparação e exportação permitem reconstruir a origem. |
| RNF04 | Diagnóstico em validação, eventos por tentativa e publicação de artefatos completos permitem recuperar evidências válidas em caso de falha. |
| RNF05 | A tentativa registra o ambiente e referencia as medições de recurso do piloto. Limites e contingências são definidos no TCC II. |
| RNF06 | Painel local em T01–T04, alimentado por estados e resultados do contrato de operação. |
| RNF07 | O motor contém o protocolo e é acessível pela linha de comando e pelo painel. Os contratos isolam persistência e apresentação. |
| RNF08 | Insumos e consulta detalhada permanecem locais. O pacote padrão preserva as restrições de dados brutos e de compartilhamento de derivados. |

## 6. Decisões abertas

O projeto mantém em aberto o adaptador entre painel e motor, os formatos físicos de persistência e exportação, a possibilidade de reaproveitar checkpoints compatíveis e os controles operacionais do piloto. A decisão D07 cobre a formulação estatística adicional e eventual comparador externo fora do fatorial. Os critérios AC-RF01–AC-RF12 e AC-RNF01–AC-RNF08 são critérios de verificação do software a desenvolver no TCC II. [Especificação v0.2, § 13](../requisitos/SERN_especificacao_software_requisitos_v02.md)
