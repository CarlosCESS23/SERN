# SERN — Especificação das sequências

**Versão** — v0.1, 10 de dezembro de 2026. **Escopo** — projeto do comportamento do SERN para o TCC II. A issue #5 usa a especificação oficial v0.2 e os artefatos dos Workers 02 e 03. A base `5fcf086` da `main` já contém a modelagem estrutural incorporada pelo PR #4. [Issue #5](https://github.com/CarlosCESS23/SERN/issues/5) · [Especificação v0.2](../requisitos/SERN_especificacao_software_requisitos_v02.md) · [Modelagem estrutural](../arquitetura/SERN_modelagem_estrutural_v01.md)

## 1. Diagramas e notação

As figuras são vistas de dois diagramas UML de sequência. Os quadros `ref` remetem à interação indicada. Cada vista mostra apenas as linhas de vida usadas naquele trecho do fluxo. A figura TR4 descreve consultas iniciadas pelo Pesquisador durante ou depois do processamento em segundo plano.

| Diagrama | Vista | Interação |
| --- | --- | --- |
| 01 | [TR1 — Disparo do treinamento](../../workers/worker4/resultados/SERN_sequencia_treinamento_v01.svg) | Validação da configuração e dos dados, registro do lote e disparo assíncrono. |
| 01 | [TR2 — Ajuste e validação](../../workers/worker4/resultados/SERN_sequencia_treinamento_ajuste_v01.svg) | Inicialização neural, pares, épocas, validação interna, progresso e falhas. |
| 01 | [TR3 — Seleção e reajuste final](../../workers/worker4/resultados/SERN_sequencia_treinamento_reajuste_v01.svg) | Congelamento de escolhas, reajuste, registro do artefato e encadeamento da avaliação. |
| 01 | [TR4 — Acompanhamento e nova tentativa](../../workers/worker4/resultados/SERN_sequencia_treinamento_acompanhamento_v01.svg) | Consulta ao estado e solicitação de nova tentativa. |
| 02 | [AV1 — Pontuação e ranking](../../workers/worker4/resultados/SERN_sequencia_avaliacao_v01.svg) | Avaliação automática após o reajuste válido e ordem das listas completas. |
| 02 | [AV2 — Métricas do teste](../../workers/worker4/resultados/SERN_sequencia_avaliacao_metricas_v01.svg) | Acesso à relevância após o ranking, cálculo, exclusões e persistência. |
| 02 | [AV3 — Comparação fatorial](../../workers/worker4/resultados/SERN_sequencia_avaliacao_comparacao_v01.svg) | Pareamento, contrastes, intervalos e diagnóstico de incompatibilidade. |
| 02 | [AV4 — Consulta e exportação](../../workers/worker4/resultados/SERN_sequencia_avaliacao_consulta_v01.svg) | Estados, resultados disponíveis e geração de pacote autorizado. |

As setas cheias representam chamadas síncronas, as tracejadas representam retornos e a seta aberta de TR1 representa o despacho assíncrono. O Painel recebe o ID do lote registrado e pode consultar o processamento pela interface local. `alt` distingue caminhos, `opt` exige a condição indicada, `loop` repete o trecho e `break` encerra a interação corrente quando a guarda é verdadeira. Em TR2, o encerramento afeta a tentativa representada. A forma de conexão entre o painel e o motor depende de D02.

Os dois fontes devem ficar no mesmo diretório. O fonte de avaliação usa o bloco de estilo do fonte de treinamento. [Fonte de treinamento](../../workers/worker4/resultados/SERN_sequencia_treinamento_v01.puml) · [Fonte de avaliação](../../workers/worker4/resultados/SERN_sequencia_avaliacao_v01.puml)

## 2. Participantes e correspondência estrutural

O Pesquisador é o ator externo dos casos de uso. As demais linhas de vida correspondem aos componentes do Worker 03. Os nomes são quebrados em linhas para caber no papel. A tabela identifica as classes ou contratos associados à responsabilidade de cada participante.

| Participante do diagrama | Classe ou contrato de referência | Uso na sequência |
| --- | --- | --- |
| Painel do Pesquisador | Operação local | Recebe a solicitação de execução e exibe os estados e resultados de T01–T04. Streamlit continua sendo a opção preferencial. |
| Gestão de experimentos | `Orquestrador`, `ConfiguracaoExperimento`, `LoteExperimental` e `TentativaExecucao` | Valida condições e modo, registra lotes e tentativas, encadeia etapas e expõe consultas. |
| Preparação MIND-small | `PreparadorMIND`, `ParticoesMIND`, `Impressao` e `RotulosTeste` | Fornece manifesto, dados autorizados, projeção sem rótulos, relevância segregada e agrupamentos de usuários. |
| Treino, validação e reajuste | `Treinador` | Inicializa e ajusta modelos, usa a validação interna e recomeça o treinamento para o reajuste. |
| Núcleo neural | `ModeloNeural` | Executa ajuste e pontuação com Python e TensorFlow/Keras. |
| Pontuação e ranking | `GeradorRanking` e `Ranking` | Solicita os escores da lista completa e aplica ordenação e desempate. |
| Cálculo de métricas | `CalculadorMetricas` e `Avaliacao` | Consome rankings e o contrato Rótulos do teste, define Q e calcula métricas. |
| Comparação fatorial | `ComparadorFatorial` e `ComparacaoFatorial` | Confere o pareamento, calcula os efeitos da matriz 2 × 2 e estima intervalos. |
| Persistência local | Registros e artefatos, `RepositorioExperimental` | Grava configuração, estados e artefatos válidos e fornece resultados recuperáveis por ID. |
| Exportação | `ExportadorEvidencias` | Aplica as restrições de conteúdo e registra o vínculo do pacote com a execução ou lote. |

O Treinador usa o ranking de validação e o cálculo de métricas de validação como parte da operação encapsulada em TR2. AV2 mostra separadamente o acesso ao contrato de rótulos do teste. [Diagrama de componentes do Worker 03](../../workers/worker3/resultados/SERN_diagrama_componentes_v01.svg) · [Casos de uso](SERN_casos_de_uso_especificacoes_v01.md)

## 3. Diagrama 01 — Treinamento

**Entrada e disparo.** Em TR1, o Pesquisador usa uma configuração registrada em UC02 e solicita a execução em T03. A Gestão recupera e verifica os fatores A–D, a coerência de sementes, parâmetros e orçamento e o manifesto preparado em UC01. Uma inconsistência de configuração ou dados interrompe o disparo. A configuração é corrigida em T02, ou a base é revalidada em UC01, conforme o diagnóstico. O lote só segue ao motor após registrar sua identidade e as tentativas associadas. Cada tentativa tem um ID por condição e semente.

**Ajuste e validação.** Em TR2, o Treinador usa `train` de 09–13/11/2019. Cada positivo é pareado com um negativo exposto sem clique da própria impressão. A etapa e a semente identificam a mesma realização dos pares para todas as condições pertinentes, conservada durante as épocas. Os pesos são independentes por condição. A validação de 14/11 usa as listas completas. Os resultados de NDCG@10 sustentam a seleção dos hiperparâmetros e do número de épocas. O piloto encerra a tentativa com evidências de treino e validação.

**Reajuste final.** Em TR3, o motor registra as escolhas congeladas antes de reiniciar o treinamento em `train` de 09–14/11. Os pares são regenerados no período de reajuste pela mesma regra e controle de semente. A persistência vincula o artefato congelado à tentativa, ao protocolo e às escolhas. Somente o reajuste válido com artefato registrado encadeia AV1. A preparação e o treinamento ficam restritos às entradas e aos rótulos autorizados para treino e validação.

**Falhas e recuperação.** TR4 recupera os estados Aguardando, Em andamento, Concluída, Falhou e Interrompida e os diagnósticos por tentativa. Erro de inicialização do TensorFlow, dispositivo de aceleração indisponível para o plano, falta de memória GPU, falha de processamento, interrupção e falha de escrita geram diagnóstico da etapa. O registro durável depende de armazenamento gravável. Os artefatos anteriores válidos ficam recuperáveis e a tentativa afetada fica sem publicação como concluída. Após corrigir a causa, o Pesquisador pode disparar nova tentativa em TR4, com ID novo e vínculo ao anterior. Uma alteração de controles exige nova configuração em UC02. GPU/CPU, lote e reaproveitamento de checkpoint seguem D05–D06.

## 4. Diagrama 02 — Avaliação e comparação

**Gatilho confirmado.** A descrição da issue #5 menciona solicitar a avaliação de experimentos concluídos. O estudante confirmou que a sequência deve seguir a v0.2. Ao iniciar a execução final, o Pesquisador dispara o fluxo em T03. O motor inicia UC04 após o reajuste válido e registrado de TR3. O Pesquisador acompanha em T03, consulta em T04 e solicita exportação quando aplicável.

**Pontuação e ordenação.** Em AV1, a Gestão confirma configuração congelada, vínculo e disponibilidade de modelo reajustado e congelado. O ranking usa a partição `dev` de 15/11/2019 pela projeção sem rótulos, com histórico, metadados permitidos e candidatos originais identificados pela origem e ID da impressão. Cada lista é ordenada pelos escores dos candidatos expostos, com desempate determinístico por ID. A validação da partição ou uma falha de pontuação pode impedir a conclusão do ranking.

**Métricas.** Em AV2, os rótulos de clique chegam exclusivamente ao Cálculo de métricas após a ordenação. O módulo calcula NDCG@10 como métrica principal e Recall@10 como complementar por impressão, em até dez posições. O ganho ideal da NDCG usa a própria lista candidata. O conjunto comum Q exige candidatos e pelo menos um clique. O sistema registra os motivos das exclusões, a média aritmética por impressão e o denominador. Com Q vazio, registra métricas indisponíveis e preserva os rankings válidos. Falhas de leitura, cálculo ou gravação produzem diagnóstico e impedem a divulgação da avaliação afetada como final.

**Comparação.** Em AV3, o motor confere, por semente e métrica, a presença das condições A–D, o protocolo, as chaves de impressão, as listas, as referências de relevância, Q e os agrupamentos por usuário. Após o pareamento, calcula B−A, D−C, C−A e D−B, os efeitos médios `((B−A)+(D−C))/2` e `((C−A)+(D−B))/2` e a interação `D−C−B+A`. Os intervalos percentílicos de 95% usam bootstrap pareado por usuário, inicialmente com 1.000 sorteios com reposição e semente registrada. Cada sorteio conserva o agrupamento com as quatro condições, preserva a multiplicidade e recalcula médias por impressão. Uma condição faltante, metadados incompatíveis, agrupamento ausente ou falha de processamento ou gravação mantêm a comparação final indisponível. Uma verificação anterior com lote em curso pode ser repetida pelo motor quando as avaliações necessárias estiverem disponíveis.

**Consulta e exportação.** Em AV4, o Pesquisador consulta estados, avaliações e comparações por lote ou tentativa. A inspeção local do ranking usa origem e ID da impressão. T04 distingue resultados parciais dos concluídos. A exportação solicitada pelo Pesquisador em T04 lê os registros disponíveis, inclui contrastes e intervalos finalizados e aplica RNF08. O pacote padrão exclui ZIPs, TSVs, textos originais, históricos e identificadores de usuário dos registros brutos. Falha de leitura, conteúdo restrito ou destino indisponível gera diagnóstico e preserva o pacote anterior.

A matriz A–D mantém histórico em todas as condições, hora registrada em B/D e menções notícia–entidade tipadas em C/D. [Metodologia do TCC](../../monografia/metodologia/metodologia.tex) · [Especificação v0.2, §§ 4–5 e 8](../requisitos/SERN_especificacao_software_requisitos_v02.md)

## 5. Rastreabilidade

RF01 e RF02 são dependências de UC01 com evidência em TR1, que verifica a disponibilidade e a validade dos dados já preparados. A tabela indica os vínculos principais da v0.2 § 10. A exibição do estado de UC04 ocorre em T03 na consulta AV4.

| Vistas | RF | UC | Comportamento rastreado |
| --- | --- | --- | --- |
| TR1 | RF01, RF02, RF03 | UC01 | Verificação de manifesto, entradas, estrutura e partições de ajuste. |
| TR1, TR2 | RF04 | UC02 | Condições selecionadas e fatores conferidos no disparo. |
| TR1, TR2, TR3 | RF05 | UC02, UC03 | Sementes, critérios de seleção e escolhas congeladas. |
| TR1, TR2, TR3, TR4 | RF06 | UC03 | Aceite do disparo, ajuste, validação, reajuste, estados, eventos e falhas. |
| TR1, TR2, TR3, TR4, AV2, AV3, AV4 | RF07 | UC03, UC06 | Persistência, identificadores por tentativa, artefatos e consulta. |
| AV1 | RF08 | UC04 | Elegibilidade do modelo e rankings de candidatos completos sem rótulos. |
| AV2 | RF09 | UC04 | Relevância segregada, Q, duas métricas e denominador. |
| AV3 | RF10 | UC05 | Pareamento, contrastes, interação, bootstrap e ICs. |
| AV3, AV4 | RF11 | UC05, UC06 | Comparação concluída e consulta de rankings e avaliações. |
| AV4 | RF12 | UC06 | Exportação autorizada e diagnóstico de falha. |

| RNF | Decisão representada |
| --- | --- |
| RNF01 | Manifestos, sementes, escolhas congeladas e artefatos identificam os insumos e modelos de cada tentativa. |
| RNF02 | Limites temporais e acesso separado a rótulos de teste entre ajuste, pontuação e métricas. |
| RNF03 | Vínculos de lote, tentativa, modelo, ranking, avaliação, comparação e exportação. |
| RNF04 | Bloqueios, diagnósticos recuperáveis, ausência de sucesso falso e preservação das evidências válidas. |
| RNF05 | Registro do ambiente e das falhas de aceleração ou recurso para verificação no piloto. |
| RNF06 | T02 para configuração, T03 para disparo e estado, T01 para histórico e T04 para resultados e exportação. |
| RNF07 | Painel chama o motor pelo contrato local. Orquestração, cálculo, persistência e exportação têm responsabilidades distintas. |
| RNF08 | Exportação filtra conteúdo e limita a consulta detalhada ao ambiente local. |

## 6. Inserção na monografia

A monografia usa A4 em retrato com 160 mm de largura útil. As oito vistas foram preparadas para uma caixa de até 160 × 215 mm, com espaço para legenda e fonte. As vistas TR1 e AV1 podem abrir as respectivas sequências no capítulo de projeto. As demais podem acompanhar o texto ou ficar no apêndice, com remissão aos quadros `ref`.

Para XeLaTeX, converta o SVG em PDF vetorial com `rsvg-convert -f pdf -o figura.pdf figura.svg` e use `\includegraphics[width=\textwidth,height=215mm,keepaspectratio]{figura.pdf}`. A conversão de cada figura nessa escala foi verificada separadamente da edição da monografia. [Configuração de página da monografia](../../monografia/main.tex#L48)
