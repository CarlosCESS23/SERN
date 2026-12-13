# Relatório de validação da interface — Worker 05

## 1. Identificação

- **Data** — 10 de dezembro de 2026, Manaus.
- **Issue** — [#7 — Validar e alinhar mockups do SERN com requisitos e UML](https://github.com/CarlosCESS23/SERN/issues/7).
- **Branch e base** — `docs/7-auditoria-ui-sern`, criada de `origin/main` em `7f9aaef44bdfbe34440bb6b7ca7b54812dbcbf52`.
- **Estado** — Auditoria documental concluída. Representação visual parcialmente aderente. Revisão independente pendente.

## 2. Fontes e dependências

| Fonte | Evidência de versão e uso |
| --- | --- |
| [Especificação oficial v0.2](https://github.com/CarlosCESS23/SERN/blob/6ac95a047e3ec2b1a60fca4c77fbf379961f3561/workers/worker1/resultados/SERN_especificacao_software_requisitos_v02.md) | SHA-256 `489a4d86e01fbb673085d0244e8ffcf24e02a0c46ec0198e57755f03cc8a1bbd`. §§ 4–10 e 13 usados para protocolo, arquitetura, requisitos, vínculos e decisões abertas. |
| [Casos de uso e diagrama do Worker 02](../../uml/DiagramCasosUsos/SERN_casos_de_uso_especificacoes_v01.md) | UC01–UC06 e telas T01–T04. A fronteira e o papel do Pesquisador foram confrontados com o [diagrama do Worker 02](../../uml/DiagramCasosUsos/SERN_casos_de_uso_v01.svg). |
| [Modelagem estrutural do Worker 03](../../arquitetura/SERN_modelagem_estrutural_v01.md) | Commit `4d5a72a` integrado pelo [PR #4](https://github.com/CarlosCESS23/SERN/pull/4). Contrato de operação local, separação de componentes, tentativa e resultados. |
| [Sequências do Worker 04](../../uml/DiagramSequencial/SERN_especificacao_sequencias_v01.md) | Commit `423ce0a` integrado pelo [PR #6](https://github.com/CarlosCESS23/SERN/pull/6). TR1–TR4 e AV1–AV4 conferidos para disparo, avaliação automática, consulta, falhas e exportação. |
| [Metodologia do TCC](../../../monografia/metodologia/metodologia.tex) | Alinhamento da issue #1 incorporado pelo [PR #2](https://github.com/CarlosCESS23/SERN/pull/2). Confirmados TensorFlow/Keras, painel local proposto, cortes experimentais, métricas e bootstrap pareado. |
| [Parecer V6](../../../referencias/Parecer_Orientacoes_TCC_I_Carlos_Souza_V6.docx) | § 5.4, que prevê pelo menos quatro mockups identificados e coerentes com os casos de uso. |
| [AGENTS](../../../.agents/AGENTS.md) e [guia GitFlow](../../../.agents/Skill/GUIA_GITFLOW_AGENTES.md) | Branch isolada, escopo de commit, revisão independente e descrição do PR em caminho local excluído do índice. |
| [Comentário do responsável](https://github.com/CarlosCESS23/SERN/issues/7#issuecomment-7604262992) | Orientação para inspeção dos PNGs fornecidos em `workers/worker5/mockups/`. |

A integração das três dependências foi conferida na história Git da base. O Figma interativo ficou fora das superfícies disponíveis. Os PNGs de entrada permanecem no workspace, fora do diff da auditoria. A conferência em outro checkout requer acesso às mesmas evidências locais.

## 3. Atividades e entregáveis

1. Conferi a base, o estado inicial do Git e o comentário da issue. Atualizei a base por avanço direto e criei a branch da auditoria.
2. Abri as sete imagens e classifiquei as seis visões e o recorte de Rankings pelo título, menu selecionado e conteúdo. Identifiquei dois nomes de arquivo diferentes dos indicados no comentário.
3. Comparei elementos, ações, estados e dados ilustrativos com a v0.2, os casos de uso, a arquitetura e as sequências. Registrei lacunas e os testes que a evidência estática permite.
4. Especifiquei os ajustes de apresentação e a correspondência T01–T04. Os originais foram conferidos novamente por SHA-256.
5. Revisei o diff documental e preparei a descrição local para o Antigravity.

| Entregável | Conteúdo |
| --- | --- |
| [SERN_auditoria_mockups_v01.md](../../interfaces/auditoria/SERN_auditoria_mockups_v01.md) | Inventário, análise por visão, aritmética ilustrativa e parecer técnico. |
| [SERN_matriz_rastreabilidade_ui_v01.md](../../interfaces/SERN_matriz_rastreabilidade_ui_v01.md) | Elementos, requisitos, casos de uso, estados de cobertura e evidência. |
| [SERN_pendencias_mockups_v01.md](../../interfaces/auditoria/SERN_pendencias_mockups_v01.md) | Quatorze divergências ou alinhamentos classificados e condições de conferência. |
| [relatorio-validacao-ui.md](relatorio-validacao-ui.md) | Atividades, provas, testes e limites desta auditoria. |

A descrição local do PR está em `.ai-review/issue-7/PR.md`.

## 4. Impressões digitais das capturas locais

| Arquivo em `workers/worker5/mockups/` | SHA-256 |
| --- | --- |
| `01-visão-geral.png` | `da9ba8cfa15d7f68427f1921e8ba0d78e4974a35d20054520256db8a16492ce5` |
| `02-configuracao.png` | `52af7c28657954459dbafbe1da977df4d2841356f6584f6b6e591c73f725e780` |
| `03-execucao.png` | `991079611017b66d1eaa97f6de4388e0b547e8e6ba55c620561e31f5e493da7e` |
| `04-resultados.png` | `d530e29286d0546e5dcba771928004516c2f2b11c7f5cb8465ad2c346e433954` |
| `04_01-resultados.png` | `a1468a64a1ad76656d9f0fe7726da4b18dd41223c6e9656bc26a3ed6184c35c7` |
| `05-rankings.png` | `23c4a5f9e66b0b36e1196bfd2518a82ee21c3ad37abd84a8ed7730161df88fe8` |
| `06-resultados.png` | `9b3f1c3973231eb516b3800b5f66bddc5ffe7af1299344cf157807e5aa03c394` |

## 5. Verificações executadas

| Verificação | Procedimento | Resultado |
| --- | --- | --- |
| Dependências e versão | `git merge-base --is-ancestor` para `d60afe9`, `4d5a72a` e `423ce0a`, e `sha256sum` da v0.2. | Base e versão conferidas. |
| Integridade e legibilidade dos PNGs | `file`, `sha256sum`, leitura de dimensões e CRCs dos chunks em Python, abertura visual à resolução disponível e reconferência após a auditoria. | Sete PNGs válidos. Seis visões e um recorte identificados. A sobreposição de texto da captura 06 e o enquadramento do canvas foram registrados. |
| Cobertura documental | Confronto dos controles estáticos com RF, RNF, UC e UML. Conferência dos identificadores e dos vínculos com a v0.2. | 12 RF, 8 RNF, 6 UC e 4 telas rastreados. “Pausar” e “Cancelar” apontados como ações sem base aprovada. |
| Condições e protocolo | Leitura da visão geral, matriz e fase do lote contra a metodologia e v0.2. | A–D e cortes coerentes. Apresentação das etapas globais em T03 necessita de alinhamento. |
| Estados de execução | Conferência da tabela, totalizadores e quatro linhas de eventos de T03. | A/B concluídas, C em andamento e D aguardando são coerentes com os totais. Duas conclusões em quatro dão 50%. A legenda global permanece ambígua. |
| Valores de T04 | Transcrição de valores da captura 04, confronto do gráfico com a tabela e recálculo decimal dos sete contrastes de cada métrica. | 14 de 14 valores conferem. D e C são os destaques respectivos de NDCG@10 e Recall@10. |
| Ranking visível | Comparação da captura 05 com o recorte 04_01, leitura de chaves, candidatos, cliques, posições e paginação. | As cinco linhas coincidem, as posições D estão em ordem e 12/5 requer três páginas. A lista integral não ficou visível. |
| Navegação, filtros, exportação e estados reais | A inspeção teve apenas capturas. | **Não executado.** Foram verificadas a presença ou ausência da representação e sua relação com os requisitos. |
| Escopo e auditoria dos artefatos | `git diff --check`, revisão do diff, conferência de links locais e do índice. | Alterações de documentação restritas a `workers/worker5/resultados/`. Originais preservados e `PR.md` fora do índice. |

## 6. Critérios de aceite

| Critério | Situação e evidência |
| --- | --- |
| Seis visões inventariadas | **Verificado.** Sete PNGs, incluindo recorte auxiliar. |
| Mapeamento T01–T04 consistente | **Verificado na documentação.** Rankings é subvisão de T04 e Arquitetura é complementar. |
| Matriz RF/RNF/UC | **Entregue.** Elementos visíveis e lacunas identificados por visão. |
| Configuração atende aos requisitos | **Parcial no mockup.** Fontes, validação, controles e confirmação requerem os ajustes 02–04. |
| Estados individuais e globais coerentes | **Parcial no mockup.** Tabela e eventos de T03 conferem. O cartão global e a relação T03/T04 exigem a especificação 05. |
| Pausar e Cancelar fundamentados ou apontados | **Verificado.** Ambos apontados para retirada da representação ativa na pendência 06. |
| Arquitetura representa Python e TensorFlow/Keras | **Parcial no mockup.** Python aparece. TensorFlow/Keras, Streamlit preferencial e o papel da CLI foram corrigidos na orientação documental, com revisão visual pendente. |
| Interface identificada como proposta | **Verificado.** Os seis quadros trazem indicação de proposta para o TCC II. |
| Falhas representadas ou ausência documentada | **Verificado por documentação.** Ausência observada e cenário especificado na pendência 07. |
| Consulta e exportação verificadas | **Parcial no mockup.** Consulta visível. Controle de exportação ausente e documentado na pendência 09. |
| Dados fictícios identificados | **Verificado.** Faixa nos seis quadros e rodapé no recorte. |
| Requisitos e procedimentos científicos preservados | **Verificado.** Diff documental sem alterações nas fontes aprovadas. |
| Divergências classificadas, evidências e encaminhamentos | **Entregue.** Quatorze itens nas pendências, vinculados a capturas e fontes. |
| Documentação Markdown | **Entregue.** Quatro arquivos em resultados e `PR.md` local. |
| Diff revisado e restrito | **Verificado.** Arquivos versionados limitados à documentação do Worker 05. |
| Parecer independente do Antigravity | **Pendente.** O commit e as evidências constam no `PR.md`. |

## 7. Conclusão e pendências

A auditoria confirmou aderência parcial da representação. Foram aplicados o mapeamento e as correções documentais. Os ajustes de interface permanecem especificados para a futura edição visual, com destaque para preparação de dados, controle de estados, falhas, exportação e arquitetura. O material está pronto para revisão independente com acesso às mesmas capturas. A validação interativa e a incorporação das figuras à monografia são etapas distintas.
