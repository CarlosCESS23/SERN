# Relatório do Worker 06 — Riscos e rastreabilidade do SERN

**12 de dezembro de 2026 · Issue #14 · Base `dec7e08` · Branch `docs/14-riscos-rastreabilidade-sern`.** O trabalho consolida a modelagem e as evidências do TCC I para revisão independente e futura integração editorial. [Issue #14](https://github.com/CarlosCESS23/SERN/issues/14)

## Fontes e estado de revisão

| Fonte | Versão ou evidência | Uso nesta entrega |
| --- | --- | --- |
| [Especificação de requisitos](../../requisitos/SERN_especificacao_software_requisitos_v02.md) | v0.2, referência oficial do projeto. O alinhamento da issue #1 foi revisado em `d60afe9` e integrado pelo [PR #2](https://github.com/CarlosCESS23/SERN/pull/2). A issue #12 moveu o Markdown e ajustou links. | Catálogo dos 12 RF, oito RNF, critérios AC, protocolo e decisões D01–D08. |
| [Casos de uso](../../uml/DiagramCasosUsos/SERN_casos_de_uso_especificacoes_v01.md) · [Diagrama](../../uml/DiagramCasosUsos/SERN_casos_de_uso_v01.svg) | v0.1, presente na base e usado nos Workers 03 e 04. O parecer específico do artefato integral não foi localizado. | UC01–UC06, atores, pré-condições, etapas, exceções e telas. |
| [Modelagem estrutural](../../arquitetura/SERN_modelagem_estrutural_v01.md) | v0.1, parecer favorável em `4d5a72a`, integrado pelo [PR #4](https://github.com/CarlosCESS23/SERN/pull/4). | Classes, componentes e os contratos Operação local, Rótulos do teste e Registros e artefatos. |
| [Sequências](../../uml/DiagramSequencial/SERN_especificacao_sequencias_v01.md) | v0.1, parecer favorável em `423ce0a`, integrado pelo [PR #6](https://github.com/CarlosCESS23/SERN/pull/6). | TR1–TR4 e AV1–AV4, estados, guardas, exceções e persistência. |
| [Auditoria original](../../interfaces/auditoria/SERN_auditoria_mockups_v01.md) · [Rastreabilidade da interface](../../interfaces/SERN_matriz_rastreabilidade_ui_v01.md) | v0.1, parecer favorável para o conteúdo auditado no commit `a2ecd2c`. Os PNGs originais foram adicionados em `b3ca4a7`, posterior a esse parecer. As sete impressões digitais coincidem com as do relatório da auditoria. | Referência visual de T01–T04 e da subvisão Rankings. A figura de arquitetura é material complementar. |
| [Fechamento da revisão visual](../../interfaces/SERN_matriz_fechamento_pendencias_ui_v02.md) · [Comparativo](../../interfaces/SERN_comparativo_antes_depois_v01.md) | v0.2, cópias integradas pelo [PR #11](https://github.com/CarlosCESS23/SERN/pull/11) em `6ac95a0`. A consulta ao PR não mostrou parecer específico. O relatório do Worker 05 registra ensaio em modo Apresentar pendente. | Evidência suplementar em estado **Aguardando revisão**. Mapeamento dos itens 01–14 e suas capturas. |
| [Metodologia vigente](../../../monografia/metodologia/metodologia.tex) · [Parecer V6 do orientador](../../../referencias/Parecer_Orientacoes_TCC_I_Carlos_Souza_V6.docx) | Fonte LaTeX da base e parecer de 9 de dezembro de 2026. No V6, §§ 4–6 e 8–9 orientam riscos, artefatos de projeto e rastreabilidade. | Invariantes científicos, critérios acadêmicos, limitações, infraestrutura e plano de mitigação. |
| [Índice técnico](../../README.md) · [Organização documental](../issues/relatorio_reorganizacao_v01.md) | O [PR #13](https://github.com/CarlosCESS23/SERN/pull/13) integrou a issue #12 em `dec7e08`. | Caminhos vigentes das fontes e entrada de navegação do Worker 06. |

As orientações de [arquitetura](../../../.agents/Skill/UML/SKILL_ArquiteturaSoftware.md) foram usadas para conferir independência do motor, contratos e separação de responsabilidades. O [guia de diagramas](../../../.agents/Skill/UML/SKILL_diagram-architect.md) orientou a leitura de participantes, mensagens e alternativas de falha. A revisão consultou as fontes PlantUML e os SVGs existentes.

## Entregáveis

- [Matriz de riscos](../../qualidade/SERN_matriz_riscos_v01.md) — escalas, cálculo, justificativas, sinais, respostas, responsáveis e exposição residual.
- [Matriz de rastreabilidade](../../qualidade/SERN_matriz_rastreabilidade_final_v01.md) — 20 requisitos, casos de uso, classes, componentes, sequências, telas e critérios AC.
- [Relatório de lacunas](../../qualidade/SERN_relatorio_lacunas_v01.md) — cobertura, elementos sem vínculo, divergências, pendências e dependências da integração editorial.
- O índice técnico aponta para os resultados do Worker 06 nos caminhos em que foram entregues. A descrição para o verificador está em `.ai-review/issue-14/PR.md`, ignorada pelo Git.

## Resultado da análise

A prioridade é o produto de probabilidade e impacto em escalas de 1 a 5. As faixas qualitativas e os escores são decisões de planejamento desta entrega. Devem ser recalibrados com evidências do piloto e das revisões.

| Categoria | Baixa | Moderada | Alta | Crítica | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Dados | 0 | 0 | 5 | 0 | 5 |
| Metodologia | 0 | 1 | 7 | 2 | 10 |
| Computacional | 0 | 0 | 6 | 0 | 6 |
| Software | 0 | 1 | 6 | 0 | 7 |
| Projeto | 0 | 1 | 5 | 0 | 6 |
| **Total** | **0** | **3** | **29** | **2** | **34** |

Os dois riscos críticos são o vazamento temporal (MET-01) e diferenças não controladas entre A–D (MET-03). Cada escore é acompanhado de justificativa e de uma resposta verificável. O risco de passagem dos cliques para a pontuação (MET-02) tem barreira de integridade, independentemente da faixa. [Critérios e respostas](../../qualidade/SERN_matriz_riscos_v01.md#método-de-classificação)

Dos 20 requisitos, 17 ficaram com síntese **Parcial** e três **Aguardando revisão**. O denominador é cada RF e RNF do catálogo contado uma vez. A síntese usa os vínculos aplicáveis na referência validada. O caso de uso formal sem parecer específico e a representação incompleta ou ausente são registrados em dimensões distintas. A auditoria original tem quatro vínculos visuais ausentes. [Leitura de cobertura](../../qualidade/SERN_matriz_rastreabilidade_final_v01.md#leitura-da-cobertura)

## Verificações executadas

| Critério | Evidência verificada | Resultado |
| --- | --- | --- |
| Completude | Comparação dos IDs das duas matrizes com a v0.2 e os seis UC do Worker 02. Cruzamento entre requisitos, critérios AC e papéis no fluxo. | 12 RF, oito RNF e seis UC localizados. Um registro por requisito. |
| Integridade dos vínculos e tabelas | Resolução dos links relativos, fragmentos e números de linha. Comparação de classes e participantes com PlantUML, leitura XML dos SVGs e verificação de SHA-256 das capturas. | 373 links relativos válidos. Os 20 elementos estruturais, 14 componentes/contratos e 11 linhas de vida têm justificativa. Conferidos 15 SVGs, sete hashes das capturas da auditoria e 12 hashes dos PNGs do comparativo. |
| Prioridade e resposta | Validação automatizada de P e I, do produto, da faixa, da unicidade dos IDs e da correspondência entre cada risco e sua resposta. Leitura de causa, consequência, indicador, mitigação e contingência. | 34 registros e 34 respostas correspondentes. |
| Integridade científica | Conferência de [condições e datas](../../requisitos/SERN_especificacao_software_requisitos_v02.md#L44), [modelo e avaliação](../../uml/DiagramSequencial/SERN_especificacao_sequencias_v01.md#L43-L63), [relevância restrita a métricas](../../../monografia/metodologia/metodologia.tex#L900), [interação e bootstrap](../../../monografia/metodologia/metodologia.tex#L1092-L1143) e [motor em Python com TensorFlow/Keras](../../../monografia/metodologia/metodologia.tex#L1192). | A usa histórico, B acrescenta hora, C acrescenta menções tipadas e D usa ambos. `train` de 09–13/11 para treino, 14/11 para validação e 09–14/11 para reajuste. `dev` de 15/11/2019 para teste. A pontuação usa candidatos originalmente expostos sem rótulos. NDCG@10 é principal e Recall@10 complementar, com Q comum e média por impressão. Sete contrastes e IC percentílico de 95% com bootstrap pareado por usuário, com reposição e 1.000 reamostragens iniciais. |
| Escopo Git | `git status`, `git diff --stat`, `git diff --check` e `git diff --find-renames`, com inspeção do conteúdo e comparação com a base. | Escopo restrito aos quatro Markdown de resultados e aos links do índice `docs/README.md`. Os artefatos de origem foram preservados. |

## Limitações e critérios pendentes

- A validação desta issue é documental. Os testes dos requisitos, o piloto, os resultados empíricos e a governança física de exportação são atividades previstas para o TCC II.
- Intervalos, sementes operacionais, formatos, política de checkpoints e hipóteses formais adicionais dependem das decisões registradas na v0.2. A integração editorial depende da seleção das versões e da leitura dos artefatos na futura monografia. [Decisões D01–D08](../../requisitos/SERN_especificacao_software_requisitos_v02.md#L287-L298) · [Dependências editoriais](../../qualidade/SERN_relatorio_lacunas_v01.md#dependências-para-integração-editorial)
- As matrizes e relatórios estão preparados para conferência. O parecer independente do Antigravity e a liberação de integração permanecem pendentes.
