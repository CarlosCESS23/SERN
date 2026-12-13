# Relatório de Execução — Worker 02

## 1. Identificação e versão das fontes

- **Responsabilidade** — Modelagem UML de casos de uso do SERN, especificações textuais e rastreabilidade.
- **Data** — 10 de dezembro de 2026, Manaus.
- **Status** — Concluído no escopo documental do TCC I.
- **Especificação vigente do Worker 01 efetivamente consultada** — `SERN_especificacao_software_requisitos_v02.md`, v0.2 de 10 de dezembro de 2026, documento-base oficial do Worker 02 por autorização do estudante. Caminho `workers/worker1/resultados/SERN_especificacao_software_requisitos_v02.md`. SHA-256 `489a4d86e01fbb673085d0244e8ffcf24e02a0c46ec0198e57755f03cc8a1bbd`. [Especificação vigente](https://github.com/CarlosCESS23/SERN/blob/6ac95a047e3ec2b1a60fca4c77fbf379961f3561/workers/worker1/resultados/SERN_especificacao_software_requisitos_v02.md)

| Outras fontes consultadas | Trechos e uso |
| --- | --- |
| [Instruções do Worker 02](INSTRUCOES_WORKER_02_SERN.md) | Leitura integral para confirmar o escopo, as entregas e a precedência das fontes. |
| [Especificação v0.1](https://github.com/CarlosCESS23/SERN/blob/6ac95a047e3ec2b1a60fca4c77fbf379961f3561/workers/worker1/resultados/SERN_especificacao_software_requisitos_v01.md) | Leitura integral na etapa inicial. Comparação com a v0.2 para identificar a atualização e confirmar a continuidade de requisitos, critérios e protocolo. |
| [Relatório do Worker 01](relatorio-worker-01.md) | O histórico registra a revisão tecnológica. A § 13 registra a adoção da v0.2, seu SHA-256 e o alcance da atualização. |
| [Parecer V6 do orientador](../../../referencias/Parecer_Orientacoes_TCC_I_Carlos_Souza_V6.docx), de 9 de dezembro de 2026 | Consulta textual às §§ 5.1–5.4 e ao checklist § 8 P0. A § 5.2 define o conteúdo mínimo das descrições e sugere os seis casos de uso. |
| [TalentHire FASE 1 rev. 1](../../../referencias/TCC_TalentHire_FASE1_rev1.docx) | Consulta textual à § 3.3.1 e ao Apêndice A para referência de organização da fronteira e dos fluxos. |
| [Metodologia do TCC I](../../../monografia/metodologia/metodologia.tex) | Conferência dos trechos sobre delineamento, dados, partições, condições, avaliação, incerteza e interface nas §§ 4.1, 4.3, 4.5, 4.6 e 4.8.2. |

## 2. Objetivo e escopo recebido

Modelar o comportamento do SERN acessível ao Pesquisador e disponibilizar uma referência comum para a revisão do projeto e o desenvolvimento dos artefatos de classes, sequência e interface. A entrega cobre operações, restrições experimentais, falhas e a rastreabilidade para requisitos, critérios e telas.

## 3. Atividades efetivamente realizadas

1. Localizei a v0.1 em três cópias com SHA-256 idêntico. Registrei o impedimento inicial porque a especificação identificava-se como proposta para revisão. Com a instrução posterior do estudante, a revisão pontual foi publicada no Worker 01 como v0.2.
2. Conferi integralmente a base v0.2 pelo conteúdo lido na v0.1 e pela revisão de todas as diferenças. Confirmei a igualdade da § 4.1, das §§ 8–9 e das linhas UC/RF/RNF da § 10. A v0.2 formaliza a referência para a modelagem, o uso de T01–T04 e os gatilhos previstos na § 5.
3. Modelei as seis associações do Pesquisador na fronteira do SERN, produzi o código PlantUML e renderizei o SVG.
4. Especifiquei os seis casos com entradas, validações, fluxos numerados, alternativas, exceções, pós-condições e critérios de referência. Cruzei requisitos funcionais e não funcionais com casos e telas.
5. Conferi sintaxe PlantUML, nomes e associações no XML do SVG, identidade entre duas renderizações e legibilidade em prévia rasterizada. Verifiquei a cobertura de 12 RF, 8 RNF e 20 critérios de aceite e a correspondência das quatro telas com a v0.2. Conferi a estrutura dos seis casos e os links locais dos artefatos.
6. Comparei os hashes da árvore do projeto antes e depois. As alterações ficaram restritas aos entregáveis do Worker 02 e à atualização pontual de dois arquivos do Worker 01 autorizada pelo estudante.

## 4. Arquivos entregues e verificação de existência

Os quatro arquivos foram entregues originalmente em `workers/worker2/resultados/`. A tabela aponta para os caminhos atuais.

| Arquivo | Conteúdo | Verificado? |
| --- | --- | --- |
| [SERN_casos_de_uso_especificacoes_v01.md](../../uml/DiagramCasosUsos/SERN_casos_de_uso_especificacoes_v01.md) | Decisões UML, seis especificações textuais, matriz UC/RF/RNF/tela e critérios de aceite. | Sim. Presença, estrutura, cobertura e referências. |
| [SERN_casos_de_uso_v01.puml](../../uml/DiagramCasosUsos/SERN_casos_de_uso_v01.puml) | Fonte editável de um diagrama de casos de uso. | Sim. Presença, sintaxe e correspondência com o SVG. |
| [SERN_casos_de_uso_v01.svg](../../uml/DiagramCasosUsos/SERN_casos_de_uso_v01.svg) | Renderização vetorial de 701 × 515, com texto selecionável. | Sim. Presença, XML, reprodução e inspeção visual. |
| [relatorio-worker-02.md](relatorio-worker-02.md) | Relatório de execução e verificação. | Sim. Presença, 12 seções e links locais. |

## 5. Matriz de atendimento

| UC | RF associados | RNF relevantes | Tela | Evidência produzida | Status |
| --- | --- | --- | --- | --- | --- |
| UC01 | RF01–RF03 | RNF02, RNF03, RNF04, RNF06–RNF08 | T02 | Descrição de origens, validação, partições, manifesto e bloqueio de entradas inválidas. | Conferido no projeto |
| UC02 | RF04, RF05 | RNF01, RNF03, RNF06 | T02 | Matriz dos fatores, seleção, controles e registro da configuração. | Conferido no projeto |
| UC03 | RF05–RF07 | RNF01–RNF07 | T03, T01 | Disparo, etapas, piloto, reajuste, falhas e vínculo de nova tentativa. | Conferido no projeto |
| UC04 | RF08, RF09 | RNF01–RNF07 | T03, T04 | Avaliação após reajuste, ranking integral, segregação de rótulos e tratamento de população vazia. | Conferido no projeto |
| UC05 | RF10, RF11 | RNF03, RNF06, RNF07 | T04 | Pareamento, sete contrastes, intervalos e bloqueio de lotes incompletos ou incompatíveis. | Conferido no projeto |
| UC06 | RF07, RF11, RF12 | RNF01, RNF03, RNF04, RNF06–RNF08 | T01, T04 | Histórico, inspeção por impressão, exportação com vínculo e diagnóstico de falhas. | Conferido no projeto |

A matriz detalhada e os critérios transversais estão na § 3 das [especificações textuais](../../uml/DiagramCasosUsos/SERN_casos_de_uso_especificacoes_v01.md). Os critérios AC descrevem ensaios da implementação no TCC II. O status nesta tabela refere-se à conferência documental.

## 6. Revisão técnica de UML

- **Ator e limite do sistema** — Um Pesquisador, externo ao retângulo SERN — Sistema Experimental de Recomendação de Notícias.
- **Consistência das associações** — Seis associações simples, uma por objetivo. Em UC04 e UC05, a associação representa acompanhar ou consultar os resultados das etapas encadeadas pelo motor.
- **Justificativa de `include` e `extend`** — O diagrama expressa participação. O encadeamento condicionado das etapas e o comportamento interno estão nas descrições e nas pré-condições.
- **Correspondência entre fonte e figura** — PlantUML 1.2025.2, UTF-8, Smetana. O comando `-checkonly` terminou com sucesso. A renderização `-tsvg` e a segunda geração por `-tsvg -pipe` foram idênticas byte a byte. A análise XML conferiu ator, limite, nomes e associações. A prévia rasterizada permitiu conferir os rótulos completos, as elipses e a separação visual das seis linhas de associação.

## 7. Conformidade com o TCC

| Controle | Evidência documental |
| --- | --- |
| MIND-small e ranking de candidatos expostos | UC01 preserva as listas e o histórico dos registros. UC04 pontua e ordena todos os candidatos de cada impressão. |
| Condições A/B/C/D | UC02 registra a matriz dos fatores, com histórico nas quatro condições, hora em B/D e menções tipadas em C/D. UC03 preserva os controles de comparabilidade. |
| Separação temporal e isolamento do teste | UC01 aplica as partições. UC03 usa treino e validação para selecionar e congelar as escolhas, e a execução final reajusta usando 09–14/11. UC04 avalia 15/11 com o modelo reajustado e usa cliques após pontuação e ordenação. |
| Métricas e avaliação | UC04 usa NDCG@10 como principal e Recall@10 como complementar na população avaliável comum. UC05 documenta efeitos, interação e IC percentílicos por bootstrap pareado por usuário. |
| Tecnologia | Núcleo neural em Python com TensorFlow/Keras. Streamlit é a preferência registrada para o painel local. |
| Requisitos do Worker 01 | Nomes, vínculos, telas e códigos conferidos com as §§ 8–10 da v0.2. O disparo e o encadeamento seguem a § 5. |

## 8. Problemas, conflitos e limitações

- **Base inicialmente indisponível.** A revisão aprovada faltava na consulta inicial. A publicação da v0.2 como base oficial para o Worker 02 resolveu o impedimento documental.
- **Redação sobre interface.** A metodologia § 4.8.2 ainda exclui a implementação de interface gráfica. O parecer V6 § 5.4 pede mockups para as operações do sistema, e a v0.2 D01/D08 adota T01–T04 para a modelagem. A entrega representa o painel como proposta de projeto. A decisão sobre a incorporação à monografia e o escopo de implementação permanece sujeita à validação editorial prevista em D01. [Metodologia vigente](https://github.com/CarlosCESS23/SERN/blob/047683c4c20eefc428d3051fba02f1441d31c8a5/monografia/metodologia/metodologia.tex#L2426)
- **Validação do software.** As verificações desta entrega foram documentais e gráficas. Ensaios de software, medições de recursos, treino e avaliação experimental pertencem ao TCC II.

## 9. Alterações de escopo sugeridas (não aprovadas)

Nenhuma alteração de escopo proposta pelo Worker 02. D01–D08 seguem as definições e decisões em aberto registradas na v0.2.

## 10. Pendências

- Na revisão de integração, decidir a redação da monografia sobre o painel e seu mínimo funcional conforme D01, com a coordenação e o orientador.
- Na implementação, fechar os contratos do motor, formatos, política de retomada e controles operacionais conforme D02 e D04–D06. Validar o tratamento estatístico pendente de D07 antes da análise experimental.
- Aplicar os 20 critérios de aceite à implementação, incluindo piloto TensorFlow/Keras, diagnóstico de falhas, controle de acesso aos rótulos de teste e conteúdo de exportação. A revisão acadêmica dos artefatos cabe à coordenação.

## 11. Autoavaliação fundamentada

**Atendido integralmente no escopo documental do Worker 02.** A v0.2 foi identificada como base, o diagrama foi gerado e inspecionado, os seis casos foram descritos e a rastreabilidade foi conferida. O estado editorial do painel e a futura verificação do software estão registrados como pendências no projeto.

## 12. Recomendações para os Workers 03, 04 e 05

- **Worker 03.** Usar a v0.2 e os contratos descritos nos casos de uso para identificar configuração, tentativa, modelo, avaliação e comparação, preservando a separação dos rótulos.
- **Worker 04.** Usar UC02–UC03 para configuração e treino e UC04–UC05 para avaliação e comparação. Mostrar o encadeamento do motor e as alternativas de bloqueio.
- **Worker 05.** Vincular histórico a T01, configuração a T02, acompanhamento a T03 e consulta/exportação a T04. Identificar estados parciais, falhas e dados ilustrativos quando usados.
