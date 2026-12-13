# Integração de análise e projeto do SERN à monografia

**12/12/2026 · [Issue #18](https://github.com/CarlosCESS23/SERN/issues/18).** A branch `docs/18-integracao-monografia-sern` partiu de `60fbfceb94a1f235a48f128e498e9986aa00b9bc`, merge do PR #17 na `main`. O Antigravity aprovou a Issue #16 no commit `1896bdd` e registrou a conferência interativa do Figma como ressalva não impeditiva. O parecer independente está na cópia local `.ai-review/gravity/relatorio/parecer-issue-16.md`.

## Referências e decisões editoriais

| Fonte consultada | Versão e uso |
| --- | --- |
| [Parecer do orientador](../../referencias/Parecer_Orientacoes_TCC_I_Carlos_Souza_V6.docx) | V6, 09/12/2026. A seção 8 define o checklist, e as §§ 5 e 6 especificam os artefatos obrigatórios. A estrutura `abntex2` existente foi adotada. Manual institucional específico não localizado entre as referências do checkout. |
| [Monografia LaTeX](../../monografia/main.tex), [metodologia](../../monografia/metodologia/metodologia.tex) e [bibliografia](../../monografia/referencias.bib) | Estado integrado em `60fbfce`. Introdução, problema, hipóteses, objetivos, fundamentação, trabalhos relacionados, cronograma e convenções do documento orientaram a inserção. O [TalentHire](../../referencias/TCC_TalentHire_FASE1_rev1.docx) é referência de organização acadêmica. |
| [Especificação v0.2](../requisitos/SERN_especificacao_software_requisitos_v02.md) e [casos de uso v0.1](../uml/SERN_casos_de_uso_especificacoes_v01.md) | Catálogo RF01–RF12/RNF01–RNF08, critérios de aceite e fluxos oficiais UC01–UC06. |
| [Modelagem estrutural v0.1](../arquitetura/SERN_modelagem_estrutural_v01.md) e [sequências v0.1](../uml/SERN_especificacao_sequencias_v01.md) | Contratos, cinco vistas de classes, componentes e duas sequências detalhadas em oito vistas. |
| [Comparativo dos mockups](../../workers/worker5/resultados/SERN_comparativo_antes_depois_v01.md), [fechamento da interface](../../workers/worker5/resultados/SERN_matriz_fechamento_pendencias_ui_v02.md) e [saneamento](relatorio-saneamento-ressalvas-sern.md) | Seis exportações revisadas v0.2. A inspeção estrutural e os destinos pela API constam do saneamento. A revisão independente registra o roteiro em Apresentar pendente, sem evidência posterior de execução localizada. |
| [Matriz de riscos](../../workers/worker6/resultados/SERN_matriz_riscos_v01.md), [rastreabilidade](../../workers/worker6/resultados/SERN_matriz_rastreabilidade_final_v01.md) e [lacunas](../../workers/worker6/resultados/SERN_relatorio_lacunas_v01.md) | Versões atualizadas na Issue #16. Foram preservadas as notas inerentes, os vínculos, as classificações e os encaminhamentos para o TCC II. |
| Orientações de desenvolvimento, auditoria de encerramento e parecer da Issue #16 | [AGENTS.md](../../.agents/AGENTS.md), [guia GitFlow](../../.agents/Skill/GUIA_GITFLOW_AGENTES.md) e [procedimento de revisão](../../.agents/Skill/PROMPT_AGENTE_VERIFICADOR_ISSUE.md). A auditoria e o parecer local confirmam a versão dos artefatos. |

A paginação abaixo usa os números impressos nas páginas. No arquivo PDF, a capa conta como a primeira página e a posição física dessas páginas é uma unidade maior. O capítulo foi inserido entre Metodologia e Resultado Esperado. O texto remete às seções do protocolo para os detalhes científicos. Foram acrescentadas uma seção breve sobre a organização do trabalho, a expansão de SERN na primeira ocorrência e uma remissão do cronograma para as entregas de projeto, mantendo os marcos M1–M5. As listas e o sumário são automáticos, e as referências e ligações internas continuam clicáveis no PDF.

## Organização da edição compilada

| Trecho | Conteúdo e evidência na monografia | Páginas |
| --- | --- | ---: |
| Capítulo 5 | [Análise e Projeto do Sistema Experimental](../../monografia/analise-projeto/analise-projeto.tex) | 65–81 |
| §§ 5.1–5.2 | Visão, fronteira e Tabelas 1 e 2 com RF01–RF12 e RNF01–RNF08 | 65–68 |
| § 5.3 | Figura 11 e Quadro 12 com o ator, a fronteira e a finalidade de UC01–UC06 | 69–70 |
| §§ 5.4–5.5 | Arquitetura, contratos, visão geral de classes e explicação dos dois fluxos de sequência | 70–73 |
| § 5.6 | Projeto visual do painel, quatro telas operacionais e duas visões complementares | 73–79 |
| §§ 5.7–5.8 | Riscos, faixa de prioridade, cobertura e verificação planejada | 79–81 |
| Apêndice A | Descrições completas de UC01–UC06 | 87–95 |
| Apêndice B | Quatro vistas de detalhe de classes e oito vistas das sequências TR e AV | 96–107 |
| Apêndice C | Escalas qualitativas e registro completo dos 34 riscos e suas respostas | 108–118 |
| Apêndice D | Matriz dos 20 requisitos e especificação dos 20 critérios de aceite futuros | 119–126 |

## Diagramas vetoriais

Cada PDF foi convertido diretamente do SVG aprovado com `rsvg-convert -f pdf <arquivo.svg> -o <arquivo.pdf>`. Os `.puml` permanecem como fontes editáveis. A inserção preserva proporções e usa até 160 mm de largura por 215 mm de altura, dentro da caixa útil da monografia. A menor fonte nominal calculada a partir dos SVGs na escala de inserção é 9,01 pt. As vistas e os respectivos arquivos são identificados abaixo.

| Vista | PlantUML de origem | SVG aprovado | PDF incorporado | Local e página |
| --- | --- | --- | --- | --- |
| Casos de uso | [Casos](../../workers/worker2/resultados/SERN_casos_de_uso_v01.puml) | [SVG](../../workers/worker2/resultados/SERN_casos_de_uso_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_casos_de_uso_v01.pdf) | § 5.3, Figura 11, p. 69 |
| Componentes | [Componentes](../../workers/worker3/resultados/SERN_diagrama_componentes_v01.puml) | [SVG](../../workers/worker3/resultados/SERN_diagrama_componentes_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_diagrama_componentes_v01.pdf) | § 5.4, Figura 12, p. 71 |
| Classes, visão geral | [Classes](../../workers/worker3/resultados/SERN_diagrama_classes_v01.puml) | [SVG](../../workers/worker3/resultados/SERN_diagrama_classes_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_diagrama_classes_v01.pdf) | § 5.4.1, Figura 13, p. 72 |
| Classes, dados | [Classes](../../workers/worker3/resultados/SERN_diagrama_classes_v01.puml) | [SVG](../../workers/worker3/resultados/SERN_diagrama_classes_dados_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_diagrama_classes_dados_v01.pdf) | § B.1, Figura 20, p. 96 |
| Classes, execução | [Classes](../../workers/worker3/resultados/SERN_diagrama_classes_v01.puml) | [SVG](../../workers/worker3/resultados/SERN_diagrama_classes_execucao_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_diagrama_classes_execucao_v01.pdf) | § B.1, Figura 21, p. 97 |
| Classes, treino | [Classes](../../workers/worker3/resultados/SERN_diagrama_classes_v01.puml) | [SVG](../../workers/worker3/resultados/SERN_diagrama_classes_treino_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_diagrama_classes_treino_v01.pdf) | § B.1, Figura 22, p. 98 |
| Classes, avaliação | [Classes](../../workers/worker3/resultados/SERN_diagrama_classes_v01.puml) | [SVG](../../workers/worker3/resultados/SERN_diagrama_classes_avaliacao_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_diagrama_classes_avaliacao_v01.pdf) | § B.1, Figura 23, p. 99 |
| TR1, disparo | [Treinamento](../../workers/worker4/resultados/SERN_sequencia_treinamento_v01.puml) | [SVG](../../workers/worker4/resultados/SERN_sequencia_treinamento_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_sequencia_treinamento_v01.pdf) | § B.2, Figura 24, p. 100 |
| TR2, ajuste e validação | [Treinamento](../../workers/worker4/resultados/SERN_sequencia_treinamento_v01.puml) | [SVG](../../workers/worker4/resultados/SERN_sequencia_treinamento_ajuste_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_sequencia_treinamento_ajuste_v01.pdf) | § B.2, Figura 25, p. 101 |
| TR3, congelamento e reajuste | [Treinamento](../../workers/worker4/resultados/SERN_sequencia_treinamento_v01.puml) | [SVG](../../workers/worker4/resultados/SERN_sequencia_treinamento_reajuste_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_sequencia_treinamento_reajuste_v01.pdf) | § B.2, Figura 26, p. 102 |
| TR4, acompanhamento | [Treinamento](../../workers/worker4/resultados/SERN_sequencia_treinamento_v01.puml) | [SVG](../../workers/worker4/resultados/SERN_sequencia_treinamento_acompanhamento_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_sequencia_treinamento_acompanhamento_v01.pdf) | § B.2, Figura 27, p. 103 |
| AV1, ranking | [Avaliação](../../workers/worker4/resultados/SERN_sequencia_avaliacao_v01.puml) | [SVG](../../workers/worker4/resultados/SERN_sequencia_avaliacao_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_sequencia_avaliacao_v01.pdf) | § B.3, Figura 28, p. 104 |
| AV2, métricas | [Avaliação](../../workers/worker4/resultados/SERN_sequencia_avaliacao_v01.puml) | [SVG](../../workers/worker4/resultados/SERN_sequencia_avaliacao_metricas_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_sequencia_avaliacao_metricas_v01.pdf) | § B.3, Figura 29, p. 105 |
| AV3, comparação | [Avaliação](../../workers/worker4/resultados/SERN_sequencia_avaliacao_v01.puml) | [SVG](../../workers/worker4/resultados/SERN_sequencia_avaliacao_comparacao_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_sequencia_avaliacao_comparacao_v01.pdf) | § B.3, Figura 30, p. 106 |
| AV4, consulta e exportação | [Avaliação](../../workers/worker4/resultados/SERN_sequencia_avaliacao_v01.puml) | [SVG](../../workers/worker4/resultados/SERN_sequencia_avaliacao_consulta_v01.svg) | [PDF](../../monografia/analise-projeto/figuras/SERN_sequencia_avaliacao_consulta_v01.pdf) | § B.3, Figura 31, p. 107 |

## Mockups, quadros e tabelas

| Exportação original v0.2 | Figura na seção 5.6 | Página |
| --- | --- | ---: |
| [T01, Visão geral](../../workers/worker5/mockups/revisados/01-visao-geral.png) | 14 | 74 |
| [T02, Configuração](../../workers/worker5/mockups/revisados/02-configuracao.png) | 15 | 75 |
| [T03, Execução](../../workers/worker5/mockups/revisados/03-execucao.png) | 16 | 76 |
| [T04, Resultados](../../workers/worker5/mockups/revisados/04-resultados.png) | 17 | 77 |
| [Rankings, subvisão de T04](../../workers/worker5/mockups/revisados/05-rankings.png) | 18 | 78 |
| [Arquitetura ilustrativa](../../workers/worker5/mockups/revisados/06-arquitetura.png) | 19 | 79 |

| Quadro ou tabela incorporada | Evidência | Páginas |
| --- | --- | ---: |
| Tabela 1 | Nomes, prioridades e declarações de RF01–RF12 | 66–67 |
| Tabela 2 | Nomes, prioridades e declarações de RNF01–RNF08 | 68 |
| Quadro 12 | Finalidade de UC01–UC06 e vínculos funcionais | 70 |
| Quadro 13 | Faixas de prioridade da matriz de riscos | 80 |
| Tabela 3 | Escalas de probabilidade e impacto | 108 |
| Tabela 4 | Causas, justificativas, notas, prioridades e respostas dos 34 riscos | 108–118 |
| Tabela 5 | Vínculos de requisitos com UC, classes e componentes, sequências, interface e critérios de aceite | 119–123 |

## Atendimento ao Parecer V6

### P0 da seção 8

| Recomendação do orientador | Artefato utilizado | Alteração realizada | Capítulo/seção | Página | Evidência | Situação |
| --- | --- | --- | --- | --- | --- | --- |
| Definir sistema, público, funcionalidades, limites e requisitos | Especificação v0.2 | Descritos o uso local, a fronteira do SERN e o catálogo de 20 requisitos | §§ 5.1–5.2 | 65–68 | Tabelas 1 e 2 | Atendido na integração |
| Incluir diagrama UML de casos de uso | Diagrama de casos aprovado | Inserida a figura vetorial com o Pesquisador e a fronteira | § 5.3 | 69 | Figura 11 | Atendido na integração |
| Incluir descrições dos casos, fluxos e exceções | UC01–UC06 oficiais | Incluídos identificação, atores, validações, fluxos, condições e vínculos | § 5.3 e Apêndice A | 69–70, 87–95 | Quadro 12 e §§ A.1–A.6 | Atendido na integração |
| Incluir diagrama UML de classes coerente com Python | Cinco vistas de classes e diagrama de componentes | Explicada a arquitetura lógica e inseridas as vistas com atributos, operações e relações | § 5.4 e § B.1 | 70–72, 96–99 | Figuras 12, 13 e 20–23 | Atendido na integração |
| Incluir pelo menos dois diagramas UML de sequência | Sequências de treino e de avaliação, TR1–TR4 e AV1–AV4 | Documentados os dois fluxos com falhas, isolamento e comparação | § 5.5 e §§ B.2–B.3 | 72–73, 100–107 | Figuras 24–31 | Atendido na integração |
| Incluir mockups das principais interfaces | Seis PNGs revisados v0.2 | Vinculadas T01–T04, Rankings e arquitetura ilustrativa | § 5.6 | 73–79 | Figuras 14–19 | Atendido para o projeto visual. Ensaio interativo pendente |
| Incluir matriz de riscos, probabilidade, impacto, mitigação e contingência | Matriz de riscos atualizada | Integrados os 34 registros, sinais, responsáveis e residuais | § 5.7 e Apêndice C | 79–80, 108–118 | Quadro 13 e Tabelas 3 e 4 | Atendido na integração |
| Vincular UC, requisitos, UML e mockups ao mesmo escopo | Matriz consolidada atualizada | Incluídos os vínculos, a cobertura visual e os ensaios planejados | § 5.8 e Apêndice D | 81, 119–126 | Tabela 5 e § D.2 | Atendido na integração |

### P1 e P2 em acompanhamento

| Item do Parecer V6 | Situação nesta edição |
| --- | --- |
| P1 · Baseline neural e eventual comparador simples (§ 4.2) | A baseline da § 4.5.1 foi preservada (p. 48). A justificativa adicional e a decisão sobre comparador externo permanecem para revisão científica. |
| P1 · Hiperparâmetros, ajuste e recursos (§ 4.2) | Os controles registrados e o planejamento do piloto foram mantidos (pp. 53–54, 62–64). Faixas iniciais, orçamento, tolerância e limites operacionais seguem D06. |
| P1 · Equivalência A–D (§ 4.2) | Os controles existentes são descritos na § 4.5 e ligados ao projeto na § 5.5. A verificação de custo, parâmetros treináveis e equivalência no piloto permanece para o TCC II. |
| P1 · Ausência de vazamento (§ 4.1) | O corte temporal e o isolamento estão especificados nas §§ 4.3.2 e 4.6 e nas vistas AV1/AV2. A verificação experimental e os ensaios de integração estão previstos para o TCC II. |
| P1 · Cobertura semântica e entidades ausentes (§ 4.3) | Mantidos a inspeção preliminar e os critérios de tratamento, com remissão à § 4.4.2 (pp. 46–47). A medição por partição e a avaliação de seus efeitos integram a etapa científica posterior. |
| P1 · Viés de exposição e interpretação dos cliques (§ 4.1) | Mantidas as limitações da § 4.7.2 (pp. 60–62) e ligadas aos riscos metodológicos. A análise final depende dos resultados do TCC II. |
| P1 · Hipótese de interação e controles estatísticos (§ 4.1) | A interação e os contrastes continuam conforme a § 4.6.3 (pp. 57–59). A hipótese nula específica e as decisões adicionais seguem para tratamento em issue própria (D07). |
| P1 · Compatibilização do cronograma (§ 4.2) | Compatibilização editorial incluída na § 4.8.1 (pp. 62–63). Validação de recursos, marcos de execução e plano final será revista com o orientador. |
| P2 · Linguagem e erros residuais (§ 7) | Revisado o conteúdo incorporado. A revisão integral dos capítulos anteriores, incluindo as passagens centradas em audiovisual, permanece pendente. |
| P2 · Citações, referências, ABNT e manual (§ 7) | Compilação, chamadas e bibliografia do documento conferidas. A revisão normativa integral permanece pendente. |
| P2 · Títulos, numeração, sumário e referências cruzadas (§ 7) | Listas e sumário recompostos. Rótulos e destinos conferidos na edição gerada. A conferência final será repetida após as demais revisões. |
| P2 · Legibilidade de tabelas, figuras, UML e mockups (§ 7) | As novas páginas foram verificadas visualmente e por inspeção de limites. A revisão final de toda a edição acadêmica permanece prevista. |

## Compilação e verificação

| Estado | Comando e ambiente | Resultado |
| --- | --- | --- |
| Base `60fbfce` | `python3 docs/processos/compilar_monografia.py` · TeX Live 2026, XeLaTeX, BibTeX 0.99e, latexmk 4.89 | Código 0, 66 páginas A4, 25 referências bibliográficas, nenhuma chamada indefinida. |
| Edição integrada | Mesmo comando e ambiente, com contorno local de `BIBINPUTS` | Código 0, 127 páginas A4, 25 referências bibliográficas, 125 rótulos únicos. Nenhuma referência ou citação indefinida e nenhum erro de BibTeX. O `.bbl` é idêntico ao da base. |

A edição contém 31 figuras, 13 quadros e cinco tabelas nas listas automáticas. Permaneceram os avisos de versão e depreciação do LaTeX, o aviso de objeto de página do `xdvipdfmx` e as 19 ocorrências de caixa larga já presentes na base. O capítulo e os apêndices novos compilaram sem avisos de estouro de caixa. As 57 páginas novas foram renderizadas com `pdftoppm` e inspecionadas, incluindo o início e o fim das tabelas que ocupam várias páginas, as legendas, fontes, margens e transições. Foram conferidas também as listas, o sumário e as páginas dos capítulos existentes. Os diagramas mantêm texto vetorial. Os mockups usam toda a largura permitida, e os rótulos mais finos podem ser ampliados no leitor de PDF.

O teste documental conferiu 20 requisitos, 20 critérios de aceite, seis casos de uso, 34 riscos e as classificações de cobertura. O teste de integridade reproduziu as conversões dos 15 SVGs, conferiu a incorporação dos seis PNGs revisados e comparou os documentos oficiais dos Workers com a base. O teste científico confrontou os períodos, os fatores, a preservação de candidatos, o conjunto $Q$, NDCG@10, Recall@10 e o isolamento dos rótulos com a metodologia. D02, D04, D05, D06 e D07 mantêm o estado da especificação. A implementação, os testes de software e os resultados empíricos seguem para o TCC II.

O PDF de entrega está na pasta local de revisão da issue, junto aos logs e às evidências. Os 15 PDFs vetoriais ficam junto aos fontes editáveis, pois são insumos da compilação. Os PDFs históricos continuam disponíveis no repositório. [Procedimento de compilação](compilacao_monografia.md)
