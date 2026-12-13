# Revisão acadêmica e concisão da monografia do SERN

**12/12/2026 · [Issue #22](https://github.com/CarlosCESS23/SERN/issues/22).** A branch
`docs/22-revisao-concisao-monografia` parte do merge `29289ce` da `main`, que
contém `05a457c`, entrega da Issue #20 aprovada tecnicamente pelo Antigravity.
Foram consultados o PDF das orientações de 25/11 disponibilizado pelo autor,
o [Parecer V6](../../referencias/Parecer_Orientacoes_TCC_I_Carlos_Souza_V6.docx),
os pareceres independentes locais e os relatórios das
[Issues #16](relatorio-saneamento-ressalvas-sern.md),
[#18](relatorio-integracao-monografia-sern.md) e [#20](relatorio-adequacoes-cientificas-sern.md).
O PDF de novembro permitiu confrontar as recomendações originais. A cópia em
Markdown mencionada na issue não foi localizada. O Parecer V6 é a referência
mais recente para pontos atualizados.

## Adequações e observações complementares

| Pendência | Resultado da revisão |
| --- | --- |
| INC-04 | Corrigida a junção “teste.A escolha” na § 2.1. O texto foi revisto em português, com concordância, pontuação e padronização de títulos. |
| INC-05 | O capítulo 6 usa NDCG@10 como métrica principal e Recall@10 como complementar. O SERN é o instrumento projetado no TCC I, com implementação e avaliação previstas para o TCC II. Ganhos, perdas e resultados inconclusivos permanecem possíveis. |
| INC-06 | Resumo e Abstract apresentam problema, objetivo, método e contribuição, em parágrafos equivalentes. O projeto do SERN aparece na correspondência entre objetivos e evidências, nos resultados esperados e nas considerações finais. |
| INC-07 | A teoria foi concentrada em recomendação de notícias, contexto observável, relações tipadas, vetores e ranking. A comparação com o PING preserva as ablações e a distinção de dados, tarefa e contribuição. |
| INC-08 | Conferidos metadados e chamadas, normalizados os links das obras citadas e corrigida a declaração da bibliografia. Os avisos de caixa foram eliminados. O Quadro 6, identificado por `qua:met-hiperparametros`, passou a usar a indicação de fonte à esquerda. A âncora do planejamento aponta para o título da seção. |

Na versão-base, as expressões “representar propriedades e relações” em duplicidade,
“benecíficos”, “Particularidades do Domínios” e “DIsponibilidade e Confiabildiade”
não apareciam nos fontes vigentes. Os objetivos já estavam em seção própria.
A revisão conferiu o parágrafo de definição de recomendador, preservou essa
organização e uniformizou “Resultados Esperados” e “Considerações Finais” no
texto e no sumário.

## Distribuição de páginas e estratégias

Os totais contam folhas físicas. Os intervalos entre parênteses são páginas
impressas. A edição de referência teve 129 folhas e encerrou na página
impressa 128. A edição candidata tem 95 folhas e encerra na página
impressa 94. A redução é de 34 folhas (26,4%).

| Capítulo ou elemento | Páginas anteriores | Páginas posteriores | Redução | Estratégia aplicada |
| --- | ---: | ---: | ---: | --- |
| Pré-textuais | 9 | 10 | −1 | Inclusão do Abstract e regeneração de sumário e listas. |
| Introdução | 6 (9–14) | 4 (10–13) | 2 | Contextualização e justificativa reduzidas. Atividades e evidências reunidas no Quadro 1. |
| Fundamentação teórica | 12 (15–26) | 3 (14–16) | 9 | Consolidação de definições e retirada de ilustrações e quadros que repetiam o texto. |
| Trabalhos relacionados | 7 (27–33) | 2 (17–18) | 5 | Comparação crítica em texto e quadro, com síntese da contribuição frente ao PING. |
| Metodologia | 32 (34–65) | 20 (19–38) | 12 | Consolidação de seleção, preparação, representações, limitações e cronograma; remissão às fórmulas e à definição do modelo. |
| Análise e Projeto do Sistema Experimental | 17 (66–82) | 15 (39–53) | 2 | Apresentação integrada dos fluxos do painel e seis mockups em três páginas. |
| Resultados Esperados | 1 (83) | 1 (54) | 0 | Entrega documental e hipóteses de resultado articuladas com o protocolo. |
| Considerações Finais | 2 (84–85) | 1 (55) | 1 | Síntese do escopo, artefatos, limitações e continuidade. |
| Referências | 3 (86–88) | 3 (56–58) | 0 | Normalização de links e datas, com 22 obras citadas. |
| Apêndice A · Casos de uso | 9 (89–97) | 9 (59–67) | 0 | Ator comum declarado uma vez e listas com espaço entre itens ajustado localmente. |
| Apêndice B · UML | 12 (98–109) | 11 (68–78) | 1 | Vistas de treino e avaliação na mesma página; as vistas altas mantêm página própria. |
| Apêndice C · Riscos | 11 (110–120) | 9 (79–87) | 2 | Campos corridos por risco e legenda de categorias, com cabeçalhos de continuação. |
| Apêndice D · Rastreabilidade e aceite | 8 (121–128) | 7 (88–94) | 1 | Cabeçalho e siglas compartilhados para a matriz, com os critérios completos. |
| **Total** | **129** | **95** | **34** | Fontes gerais, margens e entrelinha do modelo preservadas. |

As três figuras audiovisuais foram retiradas do PDF. Os dois fluxos
genéricos de recomendação e os esquemas de fluxo geral, processamento do
contexto e arquitetura do modelo também foram consolidados em texto,
equações e quadros. Permanecem a figura das partições e a estrutura
notícia–entidade. As imagens originais e os 15 diagramas UML aprovados
continuam no projeto. Nos capítulos curtos, a abertura em nova página foi
preservada conforme o modelo. As vistas com texto denso receberam páginas
próprias para assegurar legibilidade.

## Preservação científica e documental

A comparação dos fontes confirmou a preservação das equações operacionais,
com retirada de uma apresentação redundante da codificação cíclica, das
hipóteses e dos sete contrastes. A pergunta de pesquisa e o objetivo geral
foram preservados. A escolha do MIND-small, a unidade impressão, a definição
de (Q), o produto interno, a perda e os efeitos fatoriais permanecem no
texto. A tabela de hiperparâmetros e as regras de busca, parada e reajuste
conservam o conteúdo da #20, inclusive sementes, 1.000 reamostragens,
piloto de 10% por dia, 32 ajustes iniciais e 12 reajustes. O teste de 15/11
continua isolado do treino, da seleção e da pontuação.

O cotejo dos apêndices conferiu o conteúdo dos seis casos de uso, todos os
campos dos 34 riscos e os vínculos e testes dos 20 critérios de aceite. A
comparação Git confirmou que os artefatos oficiais dos Workers, os
diagramas, as imagens e a especificação v0.2 são idênticos à base.
Os oito itens P0 e os oito P1 foram conferidos na
[tabela de atendimento](tabela-atendimento-orientador.md).

## Normalização e metadados

Foram consultados o [Manual de Trabalhos Acadêmicos do IFAM, 1ª edição](https://www2.ifam.edu.br/pro-reitorias/ensino/proen/biblioteca/arquivos/ManualTCCIFAM1edioFinal.pdf)
e as edições de referência descritas pela [Biblioteca da UFES](https://biblioteca.ufes.br/normalizacao)
e pelo [guia da UECE](https://www.uece.br/biblioteca/wp-content/uploads/sites/27/2026/05/GUIA-UECE-2026-Atualizado-1.pdf).
A conferência usou a NBR 14724:2024 para estrutura, 10520:2023 para citações,
6023:2025 para referências, 6028:2021 para resumo, 6024:2012 para seções e
6027:2012 para sumário. O manual público do IFAM é de 2018 e foi aplicado em
conjunto com as orientações posteriores do professor e com o modelo vigente.
O manual prevê resumo em língua estrangeira e trata a lista de siglas como
opcional. A candidata inclui Abstract e define as siglas no texto. A íntegra
das normas ABNT e eventuais instruções locais posteriores exigem conferência
institucional. O modelo do projeto mantém Liberation Sans. A edição é
candidata para revisão do TCC I, anterior aos elementos de aprovação da
entrega acadêmica definitiva.

Conferiram-se autoria, títulos, tipos de publicação, veículos, anos de
edição, volumes, números, intervalos de páginas ou identificadores e
endereços das 22 obras citadas. Nos registros com publicação antecipada,
usou-se a edição final quando confirmada. O DOI ficou como identificador e
o endereço resolvível foi registrado em `url`; datas de consulta já
documentadas foram preservadas e os novos endereços receberam a data desta
revisão. A referência de Rendle et al. conserva os metadados dos anais e o
endereço do trabalho original. Foram corrigidos o sobrenome Chain em
Khan et al. e o sobrenome composto Shem Tov. As remissões autor-data
seguem a capitalização do modelo existente.

| Conferência bibliográfica | Fontes dos registros citados |
| --- | --- |
| Artigos, capítulos e artigos de evento com DOI | [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) e [ACL Anthology](https://aclanthology.org/2020.acl-main.331/) (MIND). As datas finais foram corroboradas para [Adomavicius e Tuzhilin](https://dblp.org/rec/reference/rsh/AdomaviciusT11.html) e [Meng et al.](https://dblp1.uni-trier.de/pid/45/1591.html?view=by-year). |
| Registros com fonte complementar | [Villegas et al. na editora](https://www.sciencedirect.com/science/article/pii/S0950705117305075), [Musto et al. no repositório da Universidade de Bari](https://ricerca.uniba.it/retrieve/61886673-34bb-4e7b-9803-9b3b76155bcb/1-s2.0-S0950705117303726-main%20%28versione%20Post-print%29.pdf), [KuaiRec em DBLP](https://dblp.org/rec/conf/cikm/GaoLLCLJ0MC22.html) e [publicações de Dugang Liu](https://dgliu.github.io/) para PING. |
| Capítulo e anais sem DOI registrado | [Motta et al.](https://sistemascolaborativos.uniriotec.br/sistemas-de-recomendacao/) e [anais da UAI de 2009](https://www.auai.org/uai2009/proceedings.html) para Rendle et al. |

As 15 entradas restantes continuam na base BibTeX. São elas
`kulkarni2020`, `santana2020`, `seyednezhad2018`, `adomavicius2005`,
`karatzoglou2010`, `baltrunas2012`, `sejwal2021`, `zhang2016cke`,
`wang2018ripplenet`, `wang2019kgcn`, `veras2015`, `song2012`,
`alam2021`, `alhamid2013` e `liu2025rclkg`.

## Compilação, inspeção e critérios de aceite

| Verificação | Base | Versão candidata |
| --- | ---: | ---: |
| Código de saída do comando de compilação | 0 | 0 |
| Páginas físicas / última página impressa | 129 / 128 | 95 / 94 |
| Referências utilizadas | 26 | 22 |
| Figuras / quadros / tabelas | 31 / 14 / 5 | 23 / 9 / 5 |
| Avisos Overfull | 19 | 0 |
| Erros fatais, citações e referências cruzadas indefinidas | 0 | 0 |

A compilação usou `python3 docs/processos/compilar_monografia.py`,
XeLaTeX e BibTeX. O comando bibliográfico usa `\bibliography{referencias}`.
Permanecem os avisos preexistentes de versão do LaTeX, depreciação de
`brazil` e do pré-processador de sumário do memoir, além da mensagem
do `xdvipdfmx` sobre objeto da primeira página. Os logs e os renders
das 95 páginas estão em `.ai-review/issue-22/`. A conferência visual
cobriu margens, títulos, equações, paginação, quebras, tabelas corridas,
vistas UML e mockups agrupados. `git status`, `git diff --check`,
`git diff --stat` e a comparação integral com a base foram usados para
revisar o escopo. O PDF antigo em `monografia/main.pdf` é histórico.

O desenvolvimento conferiu INC-04 a INC-08, a compactação, o conteúdo
dos apêndices, os controles científicos, a compilação e os materiais.
A verificação normativa integral depende do acesso institucional. O responsável
dispensou o encaminhamento ao Antigravity para esta entrega. D06 permanece ligada
à validação operacional no piloto; D07, ao plano de inferência e ao
comparador opcional. O ensaio manual em modo Apresentar no Figma e os
ensaios de implementação do TCC II continuam registrados separadamente.

## Materiais para entrega

| Material | Localização |
| --- | --- |
| PDF candidato | `.ai-review/issue-22/monografia-candidata-tcc-i.pdf`, compilado dos fontes revisados. |
| Monografia editável | [Documento principal](../../monografia/main.tex), fontes e bibliografia sob `monografia/`. |
| PlantUML e vistas vetoriais | [Índice UML](../README.md#uml-e-casos-de-uso) e [vistas da monografia](../../monografia/analise-projeto/apendices/vistas-uml.tex). Os PlantUML estão nos resultados dos Workers 02–04. |
| Mockups revisados | [Inventário de telas e links do Figma](../../workers/worker5/resultados/SERN_comparativo_antes_depois_v01.md). |
| Riscos e mitigação | [Matriz oficial do Worker 06](../../workers/worker6/resultados/SERN_matriz_riscos_v01.md) e apêndice C (pp. 79–87). |
| Inspeção do MIND-small | § 4.2 (pp. 19–21) e síntese abaixo. |
| Especificação dos modelos | §§ 4.4–4.5 (pp. 23–31), Quadro 5 e [requisitos](../requisitos/SERN_especificacao_software_requisitos_v02.md). |
| Cronograma | § 4.8 (pp. 37–38), Quadro 7. |
| Recomendações do orientador | [Tabela de atendimento](tabela-atendimento-orientador.md). |

**Síntese da inspeção MIND-small.** A etapa documentada do TCC I examinou
Amazon-Book, Last-FM, LDOS-CoMoDa e MIND-small. O MIND-small foi escolhido
por oferecer, em cada impressão, histórico, hora, candidatos expostos,
cliques e menções tipadas em títulos e resumos. A inspeção conjunta de
`train` e `dev` registrou 94.057 usuários, 65.238 notícias, 230.117
impressões, 8.584.442 exposições e 347.727 cliques. As menções cobrem
87,46% das notícias catalogadas e 79,67% das exposições em `dev`.
As estatísticas são descritivas. A seleção do modelo usa a validação
interna e o teste permanece reservado. A capacidade do ambiente será
medida no piloto.
