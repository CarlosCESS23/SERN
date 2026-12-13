# Inventário documental do SERN

Inventário atual da documentação do SERN e registro dos 23 arquivos Markdown versionados na base `6ac95a0` da Issue #12. As seções históricas registram a finalidade e a evidência conhecida naquela base e apontam para os destinos atuais. Os pareceres e a aprovação acadêmica têm registros próprios. [Issue #12](https://github.com/CarlosCESS23/SERN/issues/12) · [Índice técnico](../README.md)

## Estrutura atual após a Issue #24

A [Issue #24](https://github.com/CarlosCESS23/SERN/issues/24) adotou a estrutura abaixo a partir da base `341ef38`, que inclui o PR #23. O [relatório de migração](../Relatorio/issues/relatorio-migracao-docs-sern.md) registra a verificação da entrega.

| Diretório | Conteúdo |
| --- | --- |
| [`docs/requisitos/`](../requisitos/) | Especificação vigente v0.2 e histórico v0.1. |
| [`docs/arquitetura/`](../arquitetura/) | Modelagem estrutural e fonte e vista vetorial do diagrama de componentes. |
| [`docs/uml/DiagramCasosUsos/`](../uml/DiagramCasosUsos/) | Especificação UC01–UC06, fonte PlantUML e vista SVG. |
| [`docs/uml/DiagramClasse/`](../uml/DiagramClasse/) | Fonte PlantUML e cinco vistas de classes. |
| [`docs/uml/DiagramSequencial/`](../uml/DiagramSequencial/) | Especificação, fontes PlantUML de treino e avaliação e oito vistas SVG. |
| [`docs/interfaces/`](../interfaces/) | Matrizes da interface, comparativo e documentação de auditoria. |
| [`docs/Mockups/`](../Mockups/) | Seis capturas vigentes e treze capturas históricas. |
| [`docs/qualidade/`](../qualidade/) | Matrizes de riscos e rastreabilidade e relatório de lacunas. |
| [`docs/Relatorio/issues/`](../Relatorio/issues/) | Relatórios das issues e tabela de atendimento ao orientador. |
| [`docs/Relatorio/historico-workers/`](../Relatorio/historico-workers/) | Instruções e relatórios de execução dos Workers. |
| [`docs/processos/`](./) | Inventário, guia e utilitário de compilação. |
| [`monografia/`](../../monografia/) | Fonte [main.tex](../../monografia/main.tex), bibliografia, figuras e PDFs acadêmicos. |

## Mapeamento da migração da Issue #24

As origens abaixo são os caminhos na base `341ef38`. Os destinos são os caminhos atuais. O commit `bed0a40` registra os 64 renomes sem alteração de conteúdo.

### Arquivos da estrutura legada

| Origem na base | Destino atual |
| --- | --- |
| `workers/worker1/INSTRUCOES_WORKER_01_SERN.md` | [`docs/Relatorio/historico-workers/INSTRUCOES_WORKER_01_SERN.md`](../Relatorio/historico-workers/INSTRUCOES_WORKER_01_SERN.md) |
| `workers/worker1/resultados/SERN_especificacao_software_requisitos_v01.md` | [`docs/requisitos/historico/SERN_especificacao_software_requisitos_v01.md`](../requisitos/historico/SERN_especificacao_software_requisitos_v01.md) |
| `workers/worker1/resultados/relatorio-worker-01.md` | [`docs/Relatorio/historico-workers/relatorio-worker-01.md`](../Relatorio/historico-workers/relatorio-worker-01.md) |
| `workers/worker2/INSTRUCOES_WORKER_02_SERN.md` | [`docs/Relatorio/historico-workers/INSTRUCOES_WORKER_02_SERN.md`](../Relatorio/historico-workers/INSTRUCOES_WORKER_02_SERN.md) |
| `workers/worker2/resultados/SERN_casos_de_uso_v01.puml` | [`docs/uml/DiagramCasosUsos/SERN_casos_de_uso_v01.puml`](../uml/DiagramCasosUsos/SERN_casos_de_uso_v01.puml) |
| `workers/worker2/resultados/SERN_casos_de_uso_v01.svg` | [`docs/uml/DiagramCasosUsos/SERN_casos_de_uso_v01.svg`](../uml/DiagramCasosUsos/SERN_casos_de_uso_v01.svg) |
| `workers/worker2/resultados/relatorio-worker-02.md` | [`docs/Relatorio/historico-workers/relatorio-worker-02.md`](../Relatorio/historico-workers/relatorio-worker-02.md) |
| `workers/worker3/resultados/SERN_diagrama_classes_avaliacao_v01.svg` | [`docs/uml/DiagramClasse/SERN_diagrama_classes_avaliacao_v01.svg`](../uml/DiagramClasse/SERN_diagrama_classes_avaliacao_v01.svg) |
| `workers/worker3/resultados/SERN_diagrama_classes_dados_v01.svg` | [`docs/uml/DiagramClasse/SERN_diagrama_classes_dados_v01.svg`](../uml/DiagramClasse/SERN_diagrama_classes_dados_v01.svg) |
| `workers/worker3/resultados/SERN_diagrama_classes_execucao_v01.svg` | [`docs/uml/DiagramClasse/SERN_diagrama_classes_execucao_v01.svg`](../uml/DiagramClasse/SERN_diagrama_classes_execucao_v01.svg) |
| `workers/worker3/resultados/SERN_diagrama_classes_treino_v01.svg` | [`docs/uml/DiagramClasse/SERN_diagrama_classes_treino_v01.svg`](../uml/DiagramClasse/SERN_diagrama_classes_treino_v01.svg) |
| `workers/worker3/resultados/SERN_diagrama_classes_v01.puml` | [`docs/uml/DiagramClasse/SERN_diagrama_classes_v01.puml`](../uml/DiagramClasse/SERN_diagrama_classes_v01.puml) |
| `workers/worker3/resultados/SERN_diagrama_classes_v01.svg` | [`docs/uml/DiagramClasse/SERN_diagrama_classes_v01.svg`](../uml/DiagramClasse/SERN_diagrama_classes_v01.svg) |
| `workers/worker3/resultados/SERN_diagrama_componentes_v01.puml` | [`docs/arquitetura/SERN_diagrama_componentes_v01.puml`](../arquitetura/SERN_diagrama_componentes_v01.puml) |
| `workers/worker3/resultados/SERN_diagrama_componentes_v01.svg` | [`docs/arquitetura/SERN_diagrama_componentes_v01.svg`](../arquitetura/SERN_diagrama_componentes_v01.svg) |
| `workers/worker3/resultados/relatorio-worker-03.md` | [`docs/Relatorio/historico-workers/relatorio-worker-03.md`](../Relatorio/historico-workers/relatorio-worker-03.md) |
| `workers/worker4/resultados/SERN_sequencia_avaliacao_comparacao_v01.svg` | [`docs/uml/DiagramSequencial/SERN_sequencia_avaliacao_comparacao_v01.svg`](../uml/DiagramSequencial/SERN_sequencia_avaliacao_comparacao_v01.svg) |
| `workers/worker4/resultados/SERN_sequencia_avaliacao_consulta_v01.svg` | [`docs/uml/DiagramSequencial/SERN_sequencia_avaliacao_consulta_v01.svg`](../uml/DiagramSequencial/SERN_sequencia_avaliacao_consulta_v01.svg) |
| `workers/worker4/resultados/SERN_sequencia_avaliacao_metricas_v01.svg` | [`docs/uml/DiagramSequencial/SERN_sequencia_avaliacao_metricas_v01.svg`](../uml/DiagramSequencial/SERN_sequencia_avaliacao_metricas_v01.svg) |
| `workers/worker4/resultados/SERN_sequencia_avaliacao_v01.puml` | [`docs/uml/DiagramSequencial/SERN_sequencia_avaliacao_v01.puml`](../uml/DiagramSequencial/SERN_sequencia_avaliacao_v01.puml) |
| `workers/worker4/resultados/SERN_sequencia_avaliacao_v01.svg` | [`docs/uml/DiagramSequencial/SERN_sequencia_avaliacao_v01.svg`](../uml/DiagramSequencial/SERN_sequencia_avaliacao_v01.svg) |
| `workers/worker4/resultados/SERN_sequencia_treinamento_acompanhamento_v01.svg` | [`docs/uml/DiagramSequencial/SERN_sequencia_treinamento_acompanhamento_v01.svg`](../uml/DiagramSequencial/SERN_sequencia_treinamento_acompanhamento_v01.svg) |
| `workers/worker4/resultados/SERN_sequencia_treinamento_ajuste_v01.svg` | [`docs/uml/DiagramSequencial/SERN_sequencia_treinamento_ajuste_v01.svg`](../uml/DiagramSequencial/SERN_sequencia_treinamento_ajuste_v01.svg) |
| `workers/worker4/resultados/SERN_sequencia_treinamento_reajuste_v01.svg` | [`docs/uml/DiagramSequencial/SERN_sequencia_treinamento_reajuste_v01.svg`](../uml/DiagramSequencial/SERN_sequencia_treinamento_reajuste_v01.svg) |
| `workers/worker4/resultados/SERN_sequencia_treinamento_v01.puml` | [`docs/uml/DiagramSequencial/SERN_sequencia_treinamento_v01.puml`](../uml/DiagramSequencial/SERN_sequencia_treinamento_v01.puml) |
| `workers/worker4/resultados/SERN_sequencia_treinamento_v01.svg` | [`docs/uml/DiagramSequencial/SERN_sequencia_treinamento_v01.svg`](../uml/DiagramSequencial/SERN_sequencia_treinamento_v01.svg) |
| `workers/worker4/resultados/relatorio-worker-04.md` | [`docs/Relatorio/historico-workers/relatorio-worker-04.md`](../Relatorio/historico-workers/relatorio-worker-04.md) |
| `workers/worker5/mockups/01-visão-geral.png` | [`docs/Mockups/historico/v01-originais/01-visão-geral.png`](../Mockups/historico/v01-originais/01-vis%C3%A3o-geral.png) |
| `workers/worker5/mockups/02-configuracao.png` | [`docs/Mockups/historico/v01-originais/02-configuracao.png`](../Mockups/historico/v01-originais/02-configuracao.png) |
| `workers/worker5/mockups/03-execucao.png` | [`docs/Mockups/historico/v01-originais/03-execucao.png`](../Mockups/historico/v01-originais/03-execucao.png) |
| `workers/worker5/mockups/04-resultados.png` | [`docs/Mockups/historico/v01-originais/04-resultados.png`](../Mockups/historico/v01-originais/04-resultados.png) |
| `workers/worker5/mockups/04_01-resultados.png` | [`docs/Mockups/historico/v01-originais/04_01-resultados.png`](../Mockups/historico/v01-originais/04_01-resultados.png) |
| `workers/worker5/mockups/05-rankings.png` | [`docs/Mockups/historico/v01-originais/05-rankings.png`](../Mockups/historico/v01-originais/05-rankings.png) |
| `workers/worker5/mockups/06-resultados.png` | [`docs/Mockups/historico/v01-originais/06-resultados.png`](../Mockups/historico/v01-originais/06-resultados.png) |
| `workers/worker5/mockups/revisados/01-visao-geral.png` | [`docs/Mockups/v02/01-visao-geral.png`](../Mockups/v02/01-visao-geral.png) |
| `workers/worker5/mockups/revisados/02-configuracao.png` | [`docs/Mockups/v02/02-configuracao.png`](../Mockups/v02/02-configuracao.png) |
| `workers/worker5/mockups/revisados/03-execucao.png` | [`docs/Mockups/v02/03-execucao.png`](../Mockups/v02/03-execucao.png) |
| `workers/worker5/mockups/revisados/04-resultados.png` | [`docs/Mockups/v02/04-resultados.png`](../Mockups/v02/04-resultados.png) |
| `workers/worker5/mockups/revisados/05-rankings.png` | [`docs/Mockups/v02/05-rankings.png`](../Mockups/v02/05-rankings.png) |
| `workers/worker5/mockups/revisados/06-arquitetura.png` | [`docs/Mockups/v02/06-arquitetura.png`](../Mockups/v02/06-arquitetura.png) |
| `workers/worker5/mockups/revisados/antes/01-visao-geral.png` | [`docs/Mockups/historico/figma-antes/01-visao-geral.png`](../Mockups/historico/figma-antes/01-visao-geral.png) |
| `workers/worker5/mockups/revisados/antes/02-configuracao.png` | [`docs/Mockups/historico/figma-antes/02-configuracao.png`](../Mockups/historico/figma-antes/02-configuracao.png) |
| `workers/worker5/mockups/revisados/antes/03-execucao.png` | [`docs/Mockups/historico/figma-antes/03-execucao.png`](../Mockups/historico/figma-antes/03-execucao.png) |
| `workers/worker5/mockups/revisados/antes/04-resultados.png` | [`docs/Mockups/historico/figma-antes/04-resultados.png`](../Mockups/historico/figma-antes/04-resultados.png) |
| `workers/worker5/mockups/revisados/antes/05-rankings.png` | [`docs/Mockups/historico/figma-antes/05-rankings.png`](../Mockups/historico/figma-antes/05-rankings.png) |
| `workers/worker5/mockups/revisados/antes/06-arquitetura.png` | [`docs/Mockups/historico/figma-antes/06-arquitetura.png`](../Mockups/historico/figma-antes/06-arquitetura.png) |
| `workers/worker5/resultados/SERN_auditoria_mockups_v01.md` | [`docs/interfaces/auditoria/SERN_auditoria_mockups_v01.md`](../interfaces/auditoria/SERN_auditoria_mockups_v01.md) |
| `workers/worker5/resultados/SERN_comparativo_antes_depois_v01.md` | [`docs/interfaces/SERN_comparativo_antes_depois_v01.md`](../interfaces/SERN_comparativo_antes_depois_v01.md) |
| `workers/worker5/resultados/SERN_matriz_fechamento_pendencias_ui_v02.md` | [`docs/interfaces/SERN_matriz_fechamento_pendencias_ui_v02.md`](../interfaces/SERN_matriz_fechamento_pendencias_ui_v02.md) |
| `workers/worker5/resultados/SERN_pendencias_mockups_v01.md` | [`docs/interfaces/auditoria/SERN_pendencias_mockups_v01.md`](../interfaces/auditoria/SERN_pendencias_mockups_v01.md) |
| `workers/worker5/resultados/SERN_relatorio_reajustes_mockups_v01.md` | [`docs/Relatorio/historico-workers/SERN_relatorio_reajustes_mockups_v01.md`](../Relatorio/historico-workers/SERN_relatorio_reajustes_mockups_v01.md) |
| `workers/worker5/resultados/relatorio-validacao-ui.md` | [`docs/Relatorio/historico-workers/relatorio-validacao-ui.md`](../Relatorio/historico-workers/relatorio-validacao-ui.md) |
| `workers/worker6/resultados/SERN_matriz_rastreabilidade_final_v01.md` | [`docs/qualidade/SERN_matriz_rastreabilidade_final_v01.md`](../qualidade/SERN_matriz_rastreabilidade_final_v01.md) |
| `workers/worker6/resultados/SERN_matriz_riscos_v01.md` | [`docs/qualidade/SERN_matriz_riscos_v01.md`](../qualidade/SERN_matriz_riscos_v01.md) |
| `workers/worker6/resultados/SERN_relatorio_lacunas_v01.md` | [`docs/qualidade/SERN_relatorio_lacunas_v01.md`](../qualidade/SERN_relatorio_lacunas_v01.md) |
| `workers/worker6/resultados/relatorio-worker-06.md` | [`docs/Relatorio/historico-workers/relatorio-worker-06.md`](../Relatorio/historico-workers/relatorio-worker-06.md) |

### Realocações internas em docs

| Origem na base | Destino atual |
| --- | --- |
| `docs/processos/relatorio-adequacoes-cientificas-sern.md` | [`docs/Relatorio/issues/relatorio-adequacoes-cientificas-sern.md`](../Relatorio/issues/relatorio-adequacoes-cientificas-sern.md) |
| `docs/processos/relatorio-integracao-monografia-sern.md` | [`docs/Relatorio/issues/relatorio-integracao-monografia-sern.md`](../Relatorio/issues/relatorio-integracao-monografia-sern.md) |
| `docs/processos/relatorio-revisao-concisao-monografia.md` | [`docs/Relatorio/issues/relatorio-revisao-concisao-monografia.md`](../Relatorio/issues/relatorio-revisao-concisao-monografia.md) |
| `docs/processos/relatorio-saneamento-ressalvas-sern.md` | [`docs/Relatorio/issues/relatorio-saneamento-ressalvas-sern.md`](../Relatorio/issues/relatorio-saneamento-ressalvas-sern.md) |
| `docs/processos/relatorio_reorganizacao_v01.md` | [`docs/Relatorio/issues/relatorio_reorganizacao_v01.md`](../Relatorio/issues/relatorio_reorganizacao_v01.md) |
| `docs/processos/tabela-atendimento-orientador.md` | [`docs/Relatorio/issues/tabela-atendimento-orientador.md`](../Relatorio/issues/tabela-atendimento-orientador.md) |
| `docs/uml/SERN_casos_de_uso_especificacoes_v01.md` | [`docs/uml/DiagramCasosUsos/SERN_casos_de_uso_especificacoes_v01.md`](../uml/DiagramCasosUsos/SERN_casos_de_uso_especificacoes_v01.md) |
| `docs/uml/SERN_especificacao_sequencias_v01.md` | [`docs/uml/DiagramSequencial/SERN_especificacao_sequencias_v01.md`](../uml/DiagramSequencial/SERN_especificacao_sequencias_v01.md) |

## Documentação técnica na Issue #12

| Caminho original | Classificação | Situação na base | Destino |
| --- | --- | --- | --- |
| `workers/worker1/resultados/SERN_especificacao_software_requisitos_v02.md` | Requisitos e especificação permanente | Base oficial da modelagem. Alinhamento revisado em `d60afe9` e integrado pelo PR #2. | [docs/requisitos](../requisitos/SERN_especificacao_software_requisitos_v02.md) |
| `workers/worker2/resultados/SERN_casos_de_uso_especificacoes_v01.md` | UML e casos de uso | Presente na base e utilizado nas issues #3 e #5. Parecer próprio do Worker 02 sem registro identificado. | [Caminho atual](../uml/DiagramCasosUsos/SERN_casos_de_uso_especificacoes_v01.md) |
| `workers/worker3/resultados/SERN_modelagem_estrutural_v01.md` | Arquitetura de software | Parecer favorável para `4d5a72a`, integrado pelo PR #4. | [docs/arquitetura](../arquitetura/SERN_modelagem_estrutural_v01.md) |
| `workers/worker4/resultados/SERN_especificacao_sequencias_v01.md` | UML de comportamento | Parecer favorável para `423ce0a`, integrado pelo PR #6. | [Caminho atual](../uml/DiagramSequencial/SERN_especificacao_sequencias_v01.md) |
| `workers/worker5/resultados/SERN_matriz_rastreabilidade_ui_v01.md` | Rastreabilidade técnica de interfaces | Parecer favorável para a auditoria em `a2ecd2c`. A cobertura descrita corresponde aos mockups originais. | [docs/interfaces](../interfaces/SERN_matriz_rastreabilidade_ui_v01.md) |

## Histórico, relatórios e evidências na Issue #12

| Caminho original | Classificação | Situação na base | Destino |
| --- | --- | --- | --- |
| `workers/worker1/resultados/SERN_especificacao_software_requisitos_v01.md` | Versão histórica de requisitos | Proposta anterior à v0.2. | [Caminho atual](../requisitos/historico/SERN_especificacao_software_requisitos_v01.md) |
| `workers/worker1/resultados/relatorio-worker-01.md` | Relatório de execução | Registro das versões v0.1 e v0.2 e de suas verificações. | [Caminho atual](../Relatorio/historico-workers/relatorio-worker-01.md) |
| `workers/worker2/resultados/relatorio-worker-02.md` | Relatório de execução | Registro da modelagem de casos de uso presente na base. | [Caminho atual](../Relatorio/historico-workers/relatorio-worker-02.md) |
| `workers/worker3/resultados/relatorio-worker-03.md` | Relatório de execução | Evidência da modelagem integrada pelo PR #4. | [Caminho atual](../Relatorio/historico-workers/relatorio-worker-03.md) |
| `workers/worker4/resultados/relatorio-worker-04.md` | Relatório de execução | Evidência das sequências integradas pelo PR #6. | [Caminho atual](../Relatorio/historico-workers/relatorio-worker-04.md) |
| `workers/worker5/resultados/SERN_auditoria_mockups_v01.md` | Inventário e auditoria visual | Retrato dos mockups originais. Evidência da issue #7. | [Caminho atual](../interfaces/auditoria/SERN_auditoria_mockups_v01.md) |
| `workers/worker5/resultados/SERN_pendencias_mockups_v01.md` | Registro histórico de pendências | Registros 01–14 da auditoria original. | [Caminho atual](../interfaces/auditoria/SERN_pendencias_mockups_v01.md) |
| `workers/worker5/resultados/relatorio-validacao-ui.md` | Relatório de execução | Evidência da auditoria da issue #7. | [Caminho atual](../Relatorio/historico-workers/relatorio-validacao-ui.md) |
| `workers/worker5/resultados/SERN_comparativo_antes_depois_v01.md` | Evidência visual, IDs e hashes | Comparação dos reajustes da issue #10, integrada pelo PR #11. | [Caminho atual](../interfaces/SERN_comparativo_antes_depois_v01.md) |
| `workers/worker5/resultados/SERN_matriz_fechamento_pendencias_ui_v02.md` | Registro do fechamento da auditoria | Situação dos 14 ajustes no mockup, integrada pelo PR #11. | [Caminho atual](../interfaces/SERN_matriz_fechamento_pendencias_ui_v02.md) |
| `workers/worker5/resultados/SERN_relatorio_reajustes_mockups_v01.md` | Relatório de execução | Evidências e limitações da revisão dos mockups, integradas pelo PR #11. | [Caminho atual](../Relatorio/historico-workers/SERN_relatorio_reajustes_mockups_v01.md) |

## Instruções e processos operacionais na Issue #12

| Caminho original | Classificação | Situação na base | Destino |
| --- | --- | --- | --- |
| `.agents/AGENTS.md` | Orientações do repositório | Instruções operacionais versionadas. | [Mesmo caminho](../../.agents/AGENTS.md) |
| `.agents/Skill/GUIA_GITFLOW_AGENTES.md` | Desenvolvimento e pré-revisão | Guia operacional versionado. | [Mesmo caminho](../../.agents/Skill/GUIA_GITFLOW_AGENTES.md) |
| `.agents/Skill/PROMPT_AGENTE_VERIFICADOR_ISSUE.md` | Revisão independente | Procedimento operacional versionado. | [Mesmo caminho](../../.agents/Skill/PROMPT_AGENTE_VERIFICADOR_ISSUE.md) |
| `.agents/Skill/UML/SKILL_ArquiteturaSoftware.md` | Orientações de arquitetura | Material operacional versionado. | [Mesmo caminho](../../.agents/Skill/UML/SKILL_ArquiteturaSoftware.md) |
| `.agents/Skill/UML/SKILL_diagram-architect.md` | Orientações de modelagem | Material operacional versionado. | [Mesmo caminho](../../.agents/Skill/UML/SKILL_diagram-architect.md) |
| `workers/worker1/INSTRUCOES_WORKER_01_SERN.md` | Ordem de trabalho | Instruções do Worker 01. | [Caminho atual](../Relatorio/historico-workers/INSTRUCOES_WORKER_01_SERN.md) |
| `workers/worker2/INSTRUCOES_WORKER_02_SERN.md` | Ordem de trabalho | Instruções do Worker 02. | [Caminho atual](../Relatorio/historico-workers/INSTRUCOES_WORKER_02_SERN.md) |

## Outras fontes e limites do inventário

- Na base, a monografia e os materiais de referência estão em LaTeX, PDF e DOCX. A entrega do Worker 06 permanece pendente. O capítulo de metodologia é a fonte do protocolo. [Metodologia em LaTeX](../../monografia/metodologia/metodologia.tex)
- Na Issue #12, os SVGs, fontes PlantUML e mockups permaneceram nos caminhos de origem. A migração na Issue #24 está registrada abaixo. [Monografia](../../monografia/) · [Referências](../../referencias/)
- Os registros locais de pré-revisão e parecer em `.ai-review/` pertencem ao fluxo operacional e são ignorados pelo Git. [Proteção dos documentos de revisão](../../.agents/AGENTS.md#7-documentos-locais-de-revisão-ai-review)
- Os snapshots das especificações preservam os bytes aos quais se referem os hashes dos relatórios. [v0.1 antes da reorganização](https://github.com/CarlosCESS23/SERN/blob/6ac95a047e3ec2b1a60fca4c77fbf379961f3561/workers/worker1/resultados/SERN_especificacao_software_requisitos_v01.md) · [v0.2 antes da reorganização](https://github.com/CarlosCESS23/SERN/blob/6ac95a047e3ec2b1a60fca4c77fbf379961f3561/workers/worker1/resultados/SERN_especificacao_software_requisitos_v02.md)
