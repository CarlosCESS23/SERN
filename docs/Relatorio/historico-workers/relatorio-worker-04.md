# Relatório de execução — Worker 04

## 1. Identificação e base

- **Responsabilidade** — Modelagem UML de sequência de treinamento, avaliação e comparação do SERN.
- **Data** — 10 de dezembro de 2026, Manaus.
- **Estado** — Desenvolvimento documental concluído. Revisão independente pendente.
- **Issue** — [#5 — Elaborar dois diagramas UML de sequência do SERN](https://github.com/CarlosCESS23/SERN/issues/5).
- **Base** — `origin/main` em `5fcf086c7241ea415cd36d3275c73bf7324c9e03`. A issue #3 foi integrada pelo PR #4. Confirmei que `4d5a72a`, do Worker 03, é ancestral da base. [PR #4](https://github.com/CarlosCESS23/SERN/pull/4)

| Fonte consultada | Aplicação |
| --- | --- |
| [Especificação v0.2 do Worker 01](https://github.com/CarlosCESS23/SERN/blob/6ac95a047e3ec2b1a60fca4c77fbf379961f3561/workers/worker1/resultados/SERN_especificacao_software_requisitos_v02.md) | §§ 4–10 e § 13, protocolo, arquitetura, requisitos e critérios. SHA-256 `489a4d86e01fbb673085d0244e8ffcf24e02a0c46ec0198e57755f03cc8a1bbd`, igual ao registrado nos relatórios anteriores. |
| [Casos de uso do Worker 02](../../uml/DiagramCasosUsos/SERN_casos_de_uso_especificacoes_v01.md) | UC01–UC06, pontos de disparo, retornos, exceções e telas. |
| [Modelagem do Worker 03](../../arquitetura/SERN_modelagem_estrutural_v01.md) | Classes, componentes, interfaces e responsabilidades incorporados à base. |
| [Metodologia da monografia](../../../monografia/metodologia/metodologia.tex) | Particionamento, ajuste e seleção, protocolo de avaliação e comparações fatoriais. |
| [Parecer V6](../../../referencias/Parecer_Orientacoes_TCC_I_Carlos_Souza_V6.docx) | § 5.3, que solicita os dois diagramas com participantes, mensagens, retornos e falhas. |
| [TalentHire](../../../referencias/TCC_TalentHire_FASE1_rev1.docx) | § 3.3.3, referência de apresentação dos participantes e mensagens UML. |
| [AGENTS](../../../.agents/AGENTS.md), [guia GitFlow](../../../.agents/Skill/GUIA_GITFLOW_AGENTES.md) e [guia de diagramas](../../../.agents/Skill/UML/SKILL_diagram-architect.md) | Isolamento em branch, pré-revisão local, organização e verificação dos diagramas. |

## 2. Trabalho realizado

1. Conferi a base integrada, a identidade da v0.2 e a correspondência das linhas de vida com os componentes do Worker 03 e o ator do Worker 02.
2. Modelei a sequência de treinamento com disparo, ajuste, validação, seleção, reajuste, estados, falhas e nova tentativa.
3. Modelei a sequência de avaliação com pontuação de candidatos expostos, ranking, métricas após acesso à relevância, comparação pareada, consulta e exportação.
4. Tratei a divergência de gatilho entre a descrição da issue e a v0.2. O estudante confirmou a avaliação automática após o reajuste válido. Registrei a interpretação na especificação e nas referências TR3 e AV1.
5. Dividi os dois diagramas em oito vistas para A4, renderizei as figuras e cruzei os vínculos de requisitos com os casos de uso.

## 3. Entregáveis

| Arquivo | Conteúdo |
| --- | --- |
| [SERN_sequencia_treinamento_v01.puml](../../uml/DiagramSequencial/SERN_sequencia_treinamento_v01.puml) | Fonte do diagrama 01 e estilo compartilhado. |
| [SERN_sequencia_treinamento_v01.svg](../../uml/DiagramSequencial/SERN_sequencia_treinamento_v01.svg) | TR1, disparo e validação das entradas. |
| [SERN_sequencia_treinamento_ajuste_v01.svg](../../uml/DiagramSequencial/SERN_sequencia_treinamento_ajuste_v01.svg) | TR2, ajuste e validação interna. |
| [SERN_sequencia_treinamento_reajuste_v01.svg](../../uml/DiagramSequencial/SERN_sequencia_treinamento_reajuste_v01.svg) | TR3, seleção, congelamento e reajuste. |
| [SERN_sequencia_treinamento_acompanhamento_v01.svg](../../uml/DiagramSequencial/SERN_sequencia_treinamento_acompanhamento_v01.svg) | TR4, acompanhamento e nova tentativa. |
| [SERN_sequencia_avaliacao_v01.puml](../../uml/DiagramSequencial/SERN_sequencia_avaliacao_v01.puml) | Fonte do diagrama 02. |
| [SERN_sequencia_avaliacao_v01.svg](../../uml/DiagramSequencial/SERN_sequencia_avaliacao_v01.svg) | AV1, início automático e ranking. |
| [SERN_sequencia_avaliacao_metricas_v01.svg](../../uml/DiagramSequencial/SERN_sequencia_avaliacao_metricas_v01.svg) | AV2, rótulos de teste e métricas. |
| [SERN_sequencia_avaliacao_comparacao_v01.svg](../../uml/DiagramSequencial/SERN_sequencia_avaliacao_comparacao_v01.svg) | AV3, pareamento, contrastes e intervalos. |
| [SERN_sequencia_avaliacao_consulta_v01.svg](../../uml/DiagramSequencial/SERN_sequencia_avaliacao_consulta_v01.svg) | AV4, consulta e exportação. |
| [SERN_especificacao_sequencias_v01.md](../../uml/DiagramSequencial/SERN_especificacao_sequencias_v01.md) | Fluxos, participantes, rastreabilidade e inserção na monografia. |
| [relatorio-worker-04.md](relatorio-worker-04.md) | Evidências, critérios e pendências. |

O `PR.md` de apresentação ao verificador está em `.ai-review/issue-5/PR.md`, caminho local ignorado pelo Git conforme o guia.

## 4. Critérios de aceite e evidências

| Critério | Verificação documental |
| --- | --- |
| Dois diagramas produzidos | Dois fontes com quatro vistas cada. A especificação identifica todos os quadros de referência. |
| Fontes renderizáveis | PlantUML 1.2025.2, UTF-8 e Java em modo headless. A opção `-checkonly` e a geração com `-tsvg` terminaram com sucesso. |
| SVGs correspondentes aos fontes | Os oito SVGs da segunda geração, em pasta temporária, foram idênticos aos entregues na comparação com `cmp`. |
| Treinamento representa UC03 | TR1–TR4 preservam validação de entradas, lote, pesos independentes, pares fixos, validação interna, congelamento de escolhas, reajuste e acompanhamento. |
| Avaliação representa UC04 e UC05 | AV1–AV3 encadeiam o ranking, métricas e comparação automática por semente quando há insumos válidos. AV4 cobre a consulta e exportação. |
| Consistência com RF e RNF | Conferência de 12 RF, 8 RNF, 6 UC e quatro telas com as fontes aprovadas. RF01 e RF02 aparecem como dependências da preparação. |
| Participantes correspondem ao SERN | Onze participantes conferidos com o ator do Worker 02 e os componentes do Worker 03. As classes ou contratos de referência estão na § 2 da especificação. |
| TensorFlow/Keras | O núcleo neural está identificado nas vistas de ajuste, reajuste e pontuação. |
| Protocolo temporal preservado | Treino inicial 09–13/11, validação 14/11, reajuste 09–14/11 e teste `dev` de 15/11/2019. |
| Isolamento dos rótulos de teste | A única solicitação de rótulos de teste está em AV2, após os rankings íntegros de AV1. TR1–TR4 restringem ajuste e validação às partições de `train`. |
| Caminhos de falha relevantes | Configuração ou base inválida, falha do TensorFlow ou GPU, interrupção e escrita, modelo inelegível, teste inconsistente, métrica indisponível, pareamento, consulta e exportação. |
| Adequação à monografia | Inspeção das oito prévias A4 em caixa de até 160 × 215 mm. Letras mínimas calculadas entre 9,01 e 10,04 pt e relações sem corte. |
| Relatório com evidências reais | Este relatório e o `PR.md` indicam as verificações, o alcance e as pendências. |
| Diff restrito ao escopo | Arquivos versionados sob `workers/worker4/resultados/`. A descrição local está fora do índice. |

## 5. Verificações executadas

- **Base** — `git merge-base --is-ancestor 4d5a72a origin/main` e `sha256sum` da v0.2. A base contém a modelagem estrutural e preserva a especificação.
- **UML** — Executei `-checkonly` e `-tsvg` nos dois fontes, copiei ambos para uma pasta temporária e repeti a renderização. Conferi o tipo de diagrama no XML e comparei os SVGs com `cmp`.
- **Impressão** — Usei `rsvg-convert`, `pdfinfo` e `pdftoppm` para renderizar e inspecionar as oito vistas em A4 a até 160 × 215 mm. Calculei a menor letra a partir do tamanho de fonte, do `viewBox` e do fator de escala.
- **Conteúdo** — Comparei em Python os vínculos RF–UC com a v0.2 e o Worker 02, conferi as linhas de vida com o Worker 03 e verifiquei no PlantUML as etapas, o gatilho automático, a retenção dos candidatos e a única entrada de rótulos de teste.
- **Escopo** — Revisei a lista e o diff dos arquivos, executei `git diff --check` e conferi que `git ls-files --cached` não inclui o `PR.md` local.

## 6. Pendências

- Revisão independente do Antigravity sobre o commit identificado no `PR.md`.
- Inserção efetiva das figuras durante a edição da monografia. A especificação indica a conversão vetorial e as dimensões verificadas.
- Implementação e ensaios no TCC II. Permanecem as decisões da v0.2 sobre integração painel–motor, formato físico dos registros, política de checkpoint e verificações do ambiente.

**Conclusão do desenvolvimento** — Os diagramas e documentos estão disponíveis para revisão com fontes editáveis, figuras dimensionadas e rastreabilidade.
