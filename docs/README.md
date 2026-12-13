# Documentação técnica do SERN

[Voltar à apresentação do projeto](../README.md)

## Requisitos

- [Especificação de software e requisitos v0.2](requisitos/SERN_especificacao_software_requisitos_v02.md). Referência para RF01–RF12, RNF01–RNF08, fluxo do pesquisador e critérios de aceite planejados.
- [Relatório do Worker 01](Relatorio/historico-workers/relatorio-worker-01.md) e [especificação anterior v0.1](requisitos/historico/SERN_especificacao_software_requisitos_v01.md). Registram as fontes, as verificações e o histórico da revisão.

## Arquitetura

- [Modelagem estrutural](arquitetura/SERN_modelagem_estrutural_v01.md). Define componentes, classes, contratos e controles do protocolo e referencia as vistas SVG e fontes PlantUML.
- [Diagrama de componentes](arquitetura/SERN_diagrama_componentes_v01.svg) e [fonte PlantUML](arquitetura/SERN_diagrama_componentes_v01.puml). Mostram as entradas pelo painel e pela linha de comando, o motor experimental e os contratos com os registros locais.

## UML e casos de uso

- [Casos de uso](uml/DiagramCasosUsos/). As [especificações UC01–UC06](uml/DiagramCasosUsos/SERN_casos_de_uso_especificacoes_v01.md) descrevem fluxos, alternativas e vínculos com requisitos e telas. A pasta reúne o SVG e a fonte PlantUML.
- [Classes](uml/DiagramClasse/). O [diagrama geral](uml/DiagramClasse/SERN_diagrama_classes_v01.svg) integra as quatro vistas por responsabilidade descritas na [modelagem estrutural](arquitetura/SERN_modelagem_estrutural_v01.md).
- [Sequências](uml/DiagramSequencial/). A [especificação](uml/DiagramSequencial/SERN_especificacao_sequencias_v01.md) apresenta as oito vistas de treinamento e avaliação, a comparação e as fontes PlantUML.

## Interfaces e mockups

- [Matriz de rastreabilidade da interface v0.1](interfaces/SERN_matriz_rastreabilidade_ui_v01.md). Vincula T01 (Visão geral), T02 (Configuração), T03 (Execução) e T04 (Resultados) a requisitos e casos de uso. As situações de cobertura se referem à auditoria original, e Rankings é uma subvisão de T04.
- [Comparativo das telas revisadas](interfaces/SERN_comparativo_antes_depois_v01.md) e [matriz de fechamento dos 14 registros](interfaces/SERN_matriz_fechamento_pendencias_ui_v02.md). Registram as cópias editáveis, as evidências da revisão e os limites dos exemplos ilustrativos.
- [Mockups vigentes v0.2](Mockups/v02/), [capturas do Figma antes da revisão](Mockups/historico/figma-antes/) e [capturas originais v0.1](Mockups/historico/v01-originais/).
- [Auditoria da interface](interfaces/auditoria/). Reúne o inventário das telas originais e o registro histórico de pendências.

## Metodologia experimental

A fonte do protocolo fica na monografia. Veja o [capítulo de metodologia em LaTeX](../monografia/metodologia/metodologia.tex), com os trechos de [preparação e partições](../monografia/metodologia/metodologia.tex#L100), [configurações experimentais](../monografia/metodologia/metodologia.tex#L414), [avaliação e análise estatística](../monografia/metodologia/metodologia.tex#L873) e [planejamento do TCC II](../monografia/metodologia/metodologia.tex#L1259).

Os fontes e recursos acadêmicos ficam em [monografia/](../monografia/). A compilação parte de [main.tex](../monografia/main.tex) e segue o [procedimento de compilação](processos/compilacao_monografia.md).

## Riscos, rastreabilidade e lacunas

- [Matriz de riscos](qualidade/SERN_matriz_riscos_v01.md). Critérios de prioridade, sinais de ativação e respostas propostas para o TCC II.
- [Matriz consolidada de rastreabilidade](qualidade/SERN_matriz_rastreabilidade_final_v01.md). Vínculos entre requisitos, casos de uso, UML, telas e evidências.
- [Relatório de lacunas](qualidade/SERN_relatorio_lacunas_v01.md). Limites de cobertura, divergências e dependências da integração editorial.

## Processos

- [Compilação da monografia](processos/compilacao_monografia.md). Dependências, comando com XeLaTeX e contorno local para a colisão de chaves do abnTeX2.
- [Inventário documental](processos/inventario_documental.md). Registra a origem, a finalidade e os destinos dos documentos e artefatos.
- [Orientações do projeto](../.agents/AGENTS.md), [guia GitFlow](../.agents/Skill/GUIA_GITFLOW_AGENTES.md) e [procedimento de revisão independente](../.agents/Skill/PROMPT_AGENTE_VERIFICADOR_ISSUE.md).

## Relatórios das issues

- [Relatório de saneamento da Issue #16](Relatorio/issues/relatorio-saneamento-ressalvas-sern.md). Registra as revisões da rastreabilidade, os testes de compilação e a conferência do protótipo.
- [Relatório de integração à monografia](Relatorio/issues/relatorio-integracao-monografia-sern.md). Localiza os artefatos no PDF e documenta o atendimento ao Parecer V6.
- [Relatório de adequações científicas da Issue #20](Relatorio/issues/relatorio-adequacoes-cientificas-sern.md). Registra a hipótese de interação, a justificativa da baseline e os controles preliminares do piloto.
- [Relatório de revisão e concisão da Issue #22](Relatorio/issues/relatorio-revisao-concisao-monografia.md) e [tabela de atendimento ao orientador](Relatorio/issues/tabela-atendimento-orientador.md). Localizam as correções e os materiais na edição candidata.
- [Relatório da reorganização da Issue #12](Relatorio/issues/relatorio_reorganizacao_v01.md). Documenta as mudanças nos links, as verificações e as referências históricas.
- [Acervo de relatórios das issues](Relatorio/issues/).

## Histórico dos Workers

[Requisitos (01)](Relatorio/historico-workers/relatorio-worker-01.md) · [Casos de uso (02)](Relatorio/historico-workers/relatorio-worker-02.md) · [Modelagem estrutural (03)](Relatorio/historico-workers/relatorio-worker-03.md) · [Sequências (04)](Relatorio/historico-workers/relatorio-worker-04.md) · [Auditoria de interface (05)](Relatorio/historico-workers/relatorio-validacao-ui.md) · [Reajustes dos mockups (05)](Relatorio/historico-workers/SERN_relatorio_reajustes_mockups_v01.md) · [Riscos e rastreabilidade (06)](Relatorio/historico-workers/relatorio-worker-06.md)

[Instruções e relatórios históricos](Relatorio/historico-workers/).
