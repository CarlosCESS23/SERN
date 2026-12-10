# Relatório de Execução — Worker 01

## 1. Identificação

- Projeto: SERN — TCC I
- Worker: 01 — Software e requisitos
- Data: 10 de dezembro de 2026
- Status geral: Concluído

## 2. Objetivo recebido

Produzir a especificação-base do SERN e um relatório auditável das atividades. A especificação deveria transformar o protocolo experimental vigente em operações, módulos, requisitos verificáveis e vínculos iniciais para os trabalhos seguintes de Engenharia de Software. A monografia, os artefatos das demais etapas e o experimento definitivo pertencem a entregas próprias.

## 3. Fontes efetivamente consultadas

| Fonte | Seção consultada | Contribuição | Limitações de acesso |
|---|---|---|---|
| [INSTRUCOES_WORKER_01_SERN.md](/home/carloscess/INSTRUCOES_WORKER_01_SERN.md) | 231 linhas, leitura integral | Definiu o escopo, os 20 identificadores, a rastreabilidade e os dois entregáveis. | Arquivo original acessível após envio nesta conversa. |
| [Parecer_Orientacoes_TCC_I_Carlos_Souza_V6.docx](/home/carloscess/Downloads/Parecer_Orientacoes_TCC_I_Carlos_Souza_V6.docx) | Texto e tabelas do parecer, com foco nas §§ 3, 4, 5.1–5.4, 6, 8 P0/P1 e 9 | Confirmou as exigências do orientador, os casos de uso sugeridos, o mínimo de quatro mockups e o planejamento. | Acesso ao arquivo original. |
| [TCC I, main.pdf](/home/carloscess/Documentos/TCC/TCCLat/main.pdf) e [metodologia.tex](/home/carloscess/Documentos/TCC/TCCLat/metodologia/metodologia.tex) | §§ 1.1.1, 1.3, 4.2–4.8 e caps. 5–6. Compilação de 09/12/2026 às 18h43 em Manaus, 66 páginas. | Fonte mais recente encontrada para o protocolo, escopo do instrumento, infraestrutura e cronograma. A fonte LaTeX confirmou a frase sobre interface da § 4.8.2. | Acesso aos dois arquivos. |
| [TCC_6_Carlos_Souza_2612091820](/home/carloscess/Documentos/TCC/TCC_6_Carlos_Souza_2612091820) | Comparação com a compilação das 18h43, incluindo o protocolo e a § 4.8.2. Metadados de 09/12/2026 às 18h23 em Manaus, 66 páginas. | Cópia local em PDF com o nome-base do documento citado no parecer. Confirmou a continuidade do protocolo e da exclusão da interface gráfica. | Cópia local sem extensão. A identidade byte a byte com o arquivo recebido pelo orientador não foi verificada. |
| TalentHire FASE 1 rev. 1, anexo da [conversa de origem](chatgpt-conversation://6b12177b-3ff4-83e8-b7b7-724f522b2b00) | §§ 3.1, 3.2, 3.3, 3.4 e Apêndice A, incluindo quadros e descrições. | Referência de estrutura, especificação de requisitos, fluxo com exceções e ligação entre requisitos, casos de uso e telas. | Original acessível nesta sessão em uma cópia temporária do anexo. A análise concentrou-se no conteúdo textual e tabular. |
| [Relatório de inspeção MIND-small](analise-mind-small/relatorio-mind-small.md), [MINDsmall_train.zip](/home/carloscess/Documentos/TCC/dataset/MINDsmall_train.zip) e [MINDsmall_dev.zip](/home/carloscess/Documentos/TCC/dataset/MINDsmall_dev.zip) | Relatório §§ 1–5. Inventário dos ZIPs, número de campos dos TSVs em todas as linhas e contagem de impressões por data. | Confirmou a estrutura de entrada e as contagens brutas das partições. | Acesso aos ZIPs. Nesta etapa a verificação direta foi estrutural e cronológica. |
| [Briefing visual](proposta-visual-tcc/briefing-interface-tcc-i.md) e [texto e planejamento](proposta-visual-tcc/texto-e-planejamento-tcc-i.docx) | Percurso de cinco telas, arquitetura local, requisitos provisórios e ajustes no cronograma. | Identificou a proposta de motor por linha de comando, a vista de rankings e o conflito de IDs com a Ordem. | Propostas de apoio. O conteúdo científico de referência é o da compilação atual do TCC. |
| [Distribuição oficial MIND](https://msnews.github.io/#download) e [documentação Microsoft Learn](https://learn.microsoft.com/en-us/azure/open-datasets/dataset-microsoft-news) | Download e descrição de `behaviors.tsv` e `news.tsv`. | Conferência da origem e dos campos. A distribuição oficial vincula a obtenção da base aos Termos de Licença de Pesquisa da Microsoft. | O PDF integral dos termos, que está vinculado na página, não abriu na consulta. O requisito de uso e compartilhamento segue o texto vigente do TCC (§ 4.7.2) e aponta para a fonte oficial. |
| Definição tecnológica do estudante, nesta conversa | Mensagem de 10/12/2026 sobre o núcleo em Python e a interface local. | Define TensorFlow e Keras para o núcleo neural e Streamlit como preferência para a interface. | A compatibilidade do ambiente e a integração serão verificadas no TCC II. |

### Identificação das cópias consultadas

| Arquivo | SHA-256 |
| --- | --- |
| Ordem original do Worker 01 | `7773b1b853b3ac22d9eca33d312411523360e114f469dc492a9c216e984d6f26` |
| Parecer V6 | `ec4393c311ef4d181cb0ac274dcc5d1aad0214c8699880d6da1e829013b48845` |
| TCC I, `main.pdf` | `9e4ba5d5833df9fd5ab49e54dc0a82830eb7ddaf8b1c9ca4dee1acb601aedd9f` |
| TCC I, `metodologia.tex` | `19759b9d0241bbd9f02eb97e66e8119c9d3e283768dc112abfb8cb62e41457c3` |
| TCC I, exportação local com nome-base do parecer | `1897302c263a22026b2b199c0607c31eff0900756424d1f36cfff46e2e9226fc` |
| TalentHire FASE 1 rev. 1 | `e43c64af227f2143a7505641beb5e662e0f80b1bca4aef0c093700867424be7d` |
| `MINDsmall_train.zip` | `a966e5138ad103376e9817e02395719bf1c62ec56e6e98c30d46fbb991a7fafa` |
| `MINDsmall_dev.zip` | `b315cde1c9b9d45008b5a7c4b2e1f87647659f09f74892ae3899c0005d5d6155` |

## 4. Escopo autorizado e exclusões

Visão do produto, ator e fronteira, fluxo operacional e diagnóstico, arquitetura lógica e registros, refinamento dos RF01–RF12 e RNF01–RNF08, rastreabilidade indicativa UC01–UC06/T01–T04 e identificação de impactos e decisões para o TCC II.

Ficaram fora desta ordem a edição da monografia, o desenvolvimento da aplicação, a realização do piloto e dos experimentos, os diagramas e descrições formais UML, os mockups e a matriz operacional completa de riscos.

## 5. Atividades efetivamente realizadas

1. Li a ordem original e conferi diretamente o parecer V6, a versão mais recente do TCC I localizada e os trechos pertinentes do TalentHire.
2. Comparei a compilação das 18h43 com a cópia local de nome-base citado pelo orientador. O texto extraído apresentou diferenças de composição em fórmulas e na Figura 9. As regras do protocolo confrontadas e a frase da § 4.8.2 sobre interface coincidem.
3. Inventariei os ZIPs do MIND-small e contei os campos e as datas dos registros. Os dois ZIPs contêm `behaviors.tsv`, `news.tsv`, `entity_embedding.vec` e `relation_embedding.vec`. Foram contadas cinco colunas em todas as linhas dos arquivos de impressões e oito em todas as linhas dos arquivos de notícias.

| Evidência estrutural | `train` | `dev` |
| --- | --- | --- |
| Linhas de notícias | 51.282 | 42.416 |
| Linhas de impressões | 156.965 | 73.152 |
| Distribuição temporal das impressões | 126.695 de 09 a 13/11/2019 e 30.270 em 14/11/2019 | 73.152 em 15/11/2019 |

4. Especifiquei a operação do pesquisador, a segregação do teste, o registro da configuração e dos artefatos, a avaliação, a comparação e a exportação. Propus prioridades, estados operacionais, vínculo entre tentativas e evidências de verificação.
5. Registrei o conflito entre a monografia e a proposta de interface, e a correspondência entre a numeração da proposta visual e a da ordem oficial do Worker 01. Detalhei os impactos na monografia e no cronograma.
6. Verifiquei no Markdown produzido a presença das 13 seções da especificação, dos 12 títulos prescritos do relatório, a unicidade dos 20 IDs e seus critérios AC, a cobertura na matriz e os vínculos entre os dois arquivos. A conferência documental e a inspeção dos ZIPs são as verificações realizadas nesta etapa.
7. Na revisão tecnológica da v0.1, registrei a escolha de TensorFlow e Keras e a preferência por Streamlit. Ajustei as responsabilidades dos módulos, a verificação do ambiente no piloto e os pontos de integração na monografia, conforme as §§ 6, 9, 12 e 13 da especificação.

## 6. Artefatos entregues

| Arquivo | Local/caminho | Conteúdo | Status |
|---|---|---|---|
| SERN_especificacao_software_requisitos_v01.md | [Especificação](/home/carloscess/.codex/.chatgpt-projects/g-p-6a8de14eceb48191b7899f9ca063f470/SERN_especificacao_software_requisitos_v01.md) | Proposta v0.1 com revisão tecnológica, 13 seções, 20 requisitos verificáveis, arquitetura, rastreabilidade e decisões. | Produzido e conferido pelo Worker 01. Proposta para revisão. |
| relatorio-worker-01.md | [Este relatório](/home/carloscess/.codex/.chatgpt-projects/g-p-6a8de14eceb48191b7899f9ca063f470/relatorio-worker-01.md) | Fontes, resultados da inspeção, evidências, limitações e parecer de atendimento. | Produzido e conferido pelo Worker 01. Disponível para auditoria. |

A especificação entregue corresponde ao SHA-256 `58bc9cdbb2ed746b5da8aec0f98289c38aadfd0b421579a30de0286c003ecde2`.

## 7. Verificação dos requisitos e critérios de aceite

As referências a seções e requisitos na tabela são da [especificação v0.1](SERN_especificacao_software_requisitos_v01.md). **Atendido na documentação** indica que a ordem do Worker foi satisfeita pelo texto entregue. A execução de AC-RF e AC-RNF depende da implementação no TCC II.

| Item da ordem | Evidência verificável (seção/arquivo) | Estado | Observações |
|---|---|---|---|
| Entregar dois arquivos nos caminhos reais | Relatório, § 6, com vínculos aos dois arquivos | Atendido na documentação | Ambos são arquivos Markdown separados. |
| Consultar as fontes e registrar conflitos | Especificação § 2. Relatório §§ 3, 5 e 9 | Atendido na documentação | Ordem integral, parecer V6, TCC I atual e TalentHire consultados diretamente. |
| Definir finalidade, ator, fronteira e fluxo | Especificação §§ 3–5 | Atendido na documentação | Da primeira validação à exportação, incluindo cinco estados operacionais e falhas. |
| Definir arquitetura e registros conceituais | Especificação §§ 6–7 | Atendido na documentação | Entradas, saídas, responsabilidade dos módulos, vínculos e decisões abertas. |
| RF01–RF03, ingestão e preparação | Especificação § 8, RF01–RF03 e AC-RF01–AC-RF03 | Atendido na documentação | Arquivos locais, validação estrutural, manifesto e conferência do corte temporal. |
| RF04–RF07, configuração, execução e registro | Especificação § 8, RF04–RF07 e AC-RF04–AC-RF07 | Atendido na documentação | Matriz, configuração congelada, pares compartilhados, checkpoints e histórico por tentativa. |
| RF08–RF10, ranking, métricas e comparação | Especificação § 8, RF08–RF10 e AC-RF08–AC-RF10 | Atendido na documentação | Ranking completo, população comum, NDCG@10, Recall@10, sete contrastes e bootstrap pareado. |
| RF11–RF12, consulta e exportação | Especificação § 8, RF11–RF12 e AC-RF11–AC-RF12 | Atendido na documentação | Validação da visualização e verificação do pacote reaberto. |
| RNF01–RNF04, reprodução, integridade, rastreabilidade e robustez | Especificação § 9, RNF01–RNF04 e AC-RNF01–AC-RNF04 | Atendido na documentação | Manifesto, rastreio, isolamento de rótulos e casos de erro com estados verificáveis. |
| RNF05–RNF08, viabilidade, usabilidade, manutenção e governança | Especificação § 9, RNF05–RNF08 e AC-RNF05–AC-RNF08 | Atendido na documentação | Piloto GPU/CPU, ensaio de uso, separação do motor e inspeção da exportação. |
| Rastrear requisitos a operações, UC, telas e evidências | Especificação § 10 | Atendido na documentação | 20 linhas de requisitos, seis UC, quatro telas e indicação de operações internas. |
| Relacionar a proposta ao orientador e ao exemplo | Especificação § 11. Relatório § 8 | Atendido na documentação | V6 cruzado com cada eixo de Engenharia de Software. TalentHire como referência de estrutura. |
| Separar as fases do TCC e apontar impactos | Especificação § 4 e §§ 12–13 | Atendido na documentação | Interface e cronograma com pontos de revisão explicitados. A elaboração do software e os resultados ficam para o TCC II. |
| Respeitar o limite desta etapa | Especificação §§ 4, 10–11. Relatório §§ 4 e 11 | Atendido na documentação | A entrega consiste na especificação e neste relatório. |

## 8. Conformidade com o TCC e o parecer V6

- **Objetivos e método do TCC.** Os objetivos de M § 1.3.2 e Quadro 1 estão representados pelas etapas de preparação (RF01–RF03), fatores e execução (RF04–RF07), avaliação (RF08–RF09) e análise (RF10–RF12). As regras científicas foram preservadas na § 4.1 e nas verificações de RF03, RF04, RF06 e RF08–RF10. A análise mantém NDCG@10 como principal, Recall@10 como complementar e o teste de 15/11/2019 reservado. Foram mantidos os contrastes simples, os efeitos médios, a interação e o bootstrap por usuário.
- **Parecer V6, §§ 3, 5.1 e 8 P0.** A especificação oferece evidências para o item “definir o sistema experimental, público usuário, funcionalidades, limites e requisitos”. Esse item está pronto para revisão da coordenação. O checklist P0 completo inclui artefatos ainda previstos para os outros Workers.
- **Parecer V6, §§ 5.2–5.4 e 6.** A § 10 fornece os vínculos para os futuros UC, diagramas e telas. As §§ 6–7 sustentam a modelagem estrutural. Os controles de vazamento, comparabilidade, capacidade e falhas fornecem entradas para a matriz de riscos do Worker 06.
- **Parecer V6, §§ 4, 8 P1 e 9.** Hiperparâmetros iniciais, recursos, vazamento, opções estatísticas e planejamento têm pontos de verificação e decisão. A monografia editável, capítulo integrado, diagramas, mockups, plano de riscos e plano final do TCC II pertencem à entrega coordenada ao orientador.
- **TalentHire.** A organização do capítulo 3 e o vínculo entre requisitos, fluxos e telas informaram as §§ 3, 6, 8–11 da especificação. O SERN conserva seu próprio ator, protocolo, módulos e ambiente de execução.

## 9. Inconsistências ou riscos identificados

| Achado | Evidência | Impacto e encaminhamento |
|---|---|---|
| A monografia exclui interface gráfica e o parecer pede mockups do sistema | M § 4.8.2, p. 60. V §§ 5.1 e 5.4. P propõe interface local e motor por linha de comando. | Avaliar D01 e conferir as alterações nas §§ 4.7.1, 4.8.1 e 4.8.2 do TCC antes da integração. |
| Proposta visual anterior tem cinco cenas e outra numeração de RF | Briefing, “Percurso pelas cinco telas”. DOCX da proposta, “Requisitos funcionais mínimos”. Ordem §§ 5–6. | A § 13 da especificação traz a equivalência. T01 é histórico e T04 contempla a inspeção dos rankings como vista proposta. A decisão D08 preserva espaço para o Worker 05. |
| Relatório preliminar sugeria opções de métrica e semântica que evoluíram | D §§ 4–5, comparados com M §§ 4.5.5 e 4.6.2. | A especificação segue o texto atual, com NDCG@10 e Recall@10 e agregação das entidades no vocabulário aprendido. |
| Alternativas estatísticas e comparador externo aparecem no parecer | V §§ 4.1–4.2. M §§ 1.1.1 e 4.6.3. | D07 remete a formulação da hipótese nula de interação e as escolhas estatísticas à revisão científica. O comparador opcional fica fora do fatorial, se aprovado. |
| GPU de 4 GB, custo desigual e possíveis falhas de gravação | M § 4.8.2 e V § 6. | RF05 e RNF04–RNF05 preveem medição por condição, diagnóstico e contingência. A viabilidade depende de piloto. |
| Exposição de dados na exportação | M § 4.7.2 e distribuição oficial. | RF12 e RNF08 estabelecem o pacote padrão sem registros brutos. A divulgação de derivados por impressão exige conferência das condições de uso. |

## 10. Mudanças de escopo propostas (não aprovadas)

| Proposta | Motivação e efeito | Localizador |
| --- | --- | --- |
| Acrescentar o painel local, preferencialmente em Streamlit, e conservar a linha de comando como entrada do motor | Adequar a operação ao parecer V6 e compatibilizar o texto do TCC. Afeta interface, cronograma e capítulos de projeto. | Especificação §§ 6 e 12, D01–D02. |
| Organizar a inspeção de rankings em T04 e reconciliar os IDs da proposta visual | Evitar a duplicação de requisitos com o mesmo código e manter histórico e comparação em seus fluxos. | Especificação § 10 e D08, incluindo a tabela de correspondência de IDs. |
| Integrar o capítulo de Análise e Projeto e inserir marcos de contrato, integração e verificação | Disponibilizar evidências de projeto e reservar testes do painel em relação ao cronograma de cinco meses. | Especificação § 12. |

As prioridades Crítica/Alta, os estados da execução e o vínculo entre novas tentativas são decisões de projeto propostas pelo Worker 01. A escolha de Python com TensorFlow e Keras está registrada em D03 como definição do estudante. A preferência por Streamlit está em D01. Permanecem em avaliação o contrato entre painel e motor, as versões e a compatibilidade do ambiente, o formato físico, a retomada e os controles do piloto. As propostas de software preservam a base, a equação neural, as partições, as métricas e as hipóteses.

## 11. Pendências e limitações

- **Revisão da coordenação e do orientador.** Validar o catálogo e as prioridades, D01 sobre a inclusão do painel e D08 sobre a correspondência das telas antes de integrar a especificação ao trabalho dos Workers seguintes.
- **TCC II.** Verificar a integração do painel com o motor, a compatibilidade e as versões de Python, TensorFlow e Keras em GPU/CPU, a persistência e a recuperação previstas em D02–D06. Medir capacidade e custo no piloto e aplicar os 20 critérios AC à implementação. Os ensaios do produto e os resultados experimentais ainda dependem do desenvolvimento.
- **Protocolo científico.** Confirmar D07 em revisão com o orientador, incluindo redação da hipótese nula específica de interação e eventual necessidade de testes formais adicionais.
- **Compartilhamento do MIND-small.** Conferir os termos oficiais integrais antes de compartilhar artefatos derivados. A limitação de acesso ao PDF de licença está registrada na § 3.
- **Demais artefatos do TCC I.** Casos de uso completos e diagramas, mockups, matriz operacional de riscos e consolidação de rastreabilidade seguem as atribuições dos Workers 02–06. A integração na monografia pertence à revisão coordenada.

## 12. Parecer do próprio Worker

- Classificação: Atendido integralmente.
- Justificativa: Os dois arquivos foram produzidos e verificados na área do projeto. A especificação atende à ordem do Worker 01 com 12 RF, 8 RNF, critérios observáveis e rastreabilidade inicial. As divergências e pendências estão identificadas por fonte, seção e decisão. O estado da proposta é **pronto para revisão**.
- Próximas ações recomendadas: Revisar os dois arquivos com atenção à § 12 e às decisões D01, D07 e D08. Após validação pela coordenação, adotar os IDs e vínculos da especificação como base dos demais artefatos.


## 13. Atualização pontual para v0.2 — 10 de dezembro de 2026

Por solicitação do estudante, a [especificação v0.2](SERN_especificacao_software_requisitos_v02.md) passa a ser o documento-base oficial do Worker 02. As seções anteriores deste relatório registram a execução original e a revisão tecnológica v0.1.

A atualização registra o painel e T01–T04 como referências para modelagem, mantendo em D01 a conciliação com a redação vigente da monografia. A § 5 explicita o disparo da execução pelo Pesquisador e o encadeamento da avaliação e da comparação pelo motor, conforme os requisitos e as condições de cada etapa.

A conferência entre versões mostrou conteúdo idêntico no protocolo da § 4.1, no catálogo e critérios das §§ 8–9 e nas linhas de rastreabilidade UC/RF/RNF da § 10. A v0.1 permanece disponível como histórico. O núcleo continua definido em Python com TensorFlow/Keras. A aprovação acadêmica do painel e os testes do software seguem os encaminhamentos originais.

SHA-256 da v0.2 — `489a4d86e01fbb673085d0244e8ffcf24e02a0c46ec0198e57755f03cc8a1bbd`.
