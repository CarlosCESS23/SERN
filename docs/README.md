# Documentação técnica do SERN

[Voltar à apresentação do projeto](../README.md)

## Requisitos

- [Especificação de software e requisitos v0.2](requisitos/SERN_especificacao_software_requisitos_v02.md). Referência para RF01–RF12, RNF01–RNF08, fluxo do pesquisador e critérios de aceite planejados.
- [Relatório do Worker 01](../workers/worker1/resultados/relatorio-worker-01.md) e [especificação anterior v0.1](../workers/worker1/resultados/SERN_especificacao_software_requisitos_v01.md). Registram as fontes, as verificações e o histórico da revisão.

## Arquitetura

- [Modelagem estrutural](arquitetura/SERN_modelagem_estrutural_v01.md). Define componentes, classes, contratos e controles do protocolo. O texto referencia as vistas SVG e fontes PlantUML do Worker 03.
- [Diagrama de componentes](../workers/worker3/resultados/SERN_diagrama_componentes_v01.svg). Mostra as entradas pelo painel e pela linha de comando, o motor experimental e os contratos com os registros locais.

## UML e casos de uso

- [Especificações UC01–UC06](uml/SERN_casos_de_uso_especificacoes_v01.md) e [diagrama de casos de uso](../workers/worker2/resultados/SERN_casos_de_uso_v01.svg). Descrevem os fluxos, alternativas e vínculos com requisitos e telas.
- [Especificação das sequências](uml/SERN_especificacao_sequencias_v01.md). Explica o treinamento, a avaliação, a comparação e as respectivas vistas dos diagramas.
- [Diagrama de classes](../workers/worker3/resultados/SERN_diagrama_classes_v01.svg). A [modelagem estrutural](arquitetura/SERN_modelagem_estrutural_v01.md) referencia as vistas por responsabilidade.

## Interfaces e mockups

- [Matriz de rastreabilidade da interface v0.1](interfaces/SERN_matriz_rastreabilidade_ui_v01.md). Vincula T01 (Visão geral), T02 (Configuração), T03 (Execução) e T04 (Resultados) a requisitos e casos de uso. As situações de cobertura se referem à auditoria original, e Rankings é uma subvisão de T04.
- [Comparativo das telas revisadas](../workers/worker5/resultados/SERN_comparativo_antes_depois_v01.md) e [matriz de fechamento dos 14 registros](../workers/worker5/resultados/SERN_matriz_fechamento_pendencias_ui_v02.md). Registram as cópias editáveis, as evidências da revisão e os limites dos exemplos ilustrativos.

## Metodologia experimental

A fonte do protocolo fica na monografia. Veja o [capítulo de metodologia em LaTeX](../monografia/metodologia/metodologia.tex), com os trechos de [preparação e partições](../monografia/metodologia/metodologia.tex#L100), [configurações experimentais](../monografia/metodologia/metodologia.tex#L414), [avaliação e análise estatística](../monografia/metodologia/metodologia.tex#L873) e [planejamento do TCC II](../monografia/metodologia/metodologia.tex#L1259).

## Riscos, rastreabilidade e lacunas

- [Matriz de riscos](../workers/worker6/resultados/SERN_matriz_riscos_v01.md). Critérios de prioridade, sinais de ativação e respostas propostas para o TCC II.
- [Matriz consolidada de rastreabilidade](../workers/worker6/resultados/SERN_matriz_rastreabilidade_final_v01.md). Vínculos entre requisitos, casos de uso, UML, telas e evidências.
- [Relatório de lacunas](../workers/worker6/resultados/SERN_relatorio_lacunas_v01.md). Limites de cobertura, divergências e dependências da integração editorial.

## Processos

- [Compilação da monografia](processos/compilacao_monografia.md). Dependências, comando com XeLaTeX e contorno local para a colisão de chaves do abnTeX2.
- [Relatório de saneamento da Issue #16](processos/relatorio-saneamento-ressalvas-sern.md). Registra as revisões da rastreabilidade, os testes de compilação e a conferência do protótipo.
- [Relatório de integração à monografia](processos/relatorio-integracao-monografia-sern.md). Localiza os artefatos no PDF e documenta o atendimento ao Parecer V6.
- [Relatório de adequações científicas da Issue #20](processos/relatorio-adequacoes-cientificas-sern.md). Registra a hipótese de interação, a justificativa da baseline e os controles preliminares do piloto.
- [Relatório de revisão e concisão da Issue #22](processos/relatorio-revisao-concisao-monografia.md) e [tabela de atendimento ao orientador](processos/tabela-atendimento-orientador.md). Localizam as correções e os materiais na edição candidata.
- [Inventário documental](processos/inventario_documental.md). Registra a origem, finalidade, situação e destino dos Markdown na reorganização.
- [Relatório da reorganização](processos/relatorio_reorganizacao_v01.md). Documenta as mudanças nos links, as verificações e as referências históricas.
- [Orientações do projeto](../.agents/AGENTS.md), [guia GitFlow](../.agents/Skill/GUIA_GITFLOW_AGENTES.md) e [procedimento de revisão independente](../.agents/Skill/PROMPT_AGENTE_VERIFICADOR_ISSUE.md).

## Relatórios dos Workers

[Requisitos (01)](../workers/worker1/resultados/relatorio-worker-01.md) · [Casos de uso (02)](../workers/worker2/resultados/relatorio-worker-02.md) · [Modelagem estrutural (03)](../workers/worker3/resultados/relatorio-worker-03.md) · [Sequências (04)](../workers/worker4/resultados/relatorio-worker-04.md) · [Auditoria de interface (05)](../workers/worker5/resultados/relatorio-validacao-ui.md) · [Reajustes dos mockups (05)](../workers/worker5/resultados/SERN_relatorio_reajustes_mockups_v01.md) · [Riscos e rastreabilidade (06)](../workers/worker6/resultados/relatorio-worker-06.md)
