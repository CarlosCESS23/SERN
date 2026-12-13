# Ordem de Trabalho — Worker 01
## Definição do Software, Arquitetura Conceitual e Engenharia de Requisitos — SERN

**Projeto:** TCC I — *Contribuição do Contexto e do Conhecimento Semântico-Relacional na Recomendação de Itens: uma Avaliação Experimental 2 × 2*  
**Sistema proposto (nome provisório):** SERN — Sistema Experimental de Recomendação de Notícias  
**Responsabilidade:** Worker 01 — especificação-base do software  
**Estado desta instrução:** ordem de trabalho; **não** equivale a especificação aprovada  
**Dependência:** as entregas deste Worker serão revisadas antes de orientar os Workers 02 a 06.

---

## 1. Missão

Produzir a **especificação de análise do software SERN**, suficiente para servir de fonte única de escopo aos futuros artefatos de Engenharia de Software: casos de uso, diagramas UML de classes e sequência, mockups e matriz de rastreabilidade/riscos. A especificação deve demonstrar **qual software será proposto**, **para quem**, **quais operações ele permitirá**, **quais dados processará**, **quais são os limites da solução** e **como seus requisitos poderão ser verificados no TCC II**.

**Regra de entrega:** além da especificação, produzir obrigatoriamente um **relatório próprio em Markdown**, com evidências, pendências e verificação explícita de atendimento ao escopo. A autodeclaração de conclusão não significa aprovação automática.

## 2. Fontes a examinar antes de escrever

Como o Worker atua no projeto **TCC**, consultar as versões **mais recentes e efetivamente disponíveis** dos documentos abaixo, nesta ordem:

1. **`Parecer_Orientacoes_TCC_I_Carlos_Souza_V6.docx`** — referência primária das **exigências do orientador**. Examinar especialmente as seções **3**, **5.1**, **5.2**, **5.3**, **5.4**, **6**, **8 (P0)** e **9**.
2. **TCC I atual** (PDF/LaTeX ou outros arquivos disponíveis no projeto) — fonte primária para a metodologia realmente definida, escopo experimental, restrições e cronograma; não presumir que uma versão anterior seja a última.
3. **`TCC_TalentHire_FASE1_rev1.docx`** — **referência de organização e nível de detalhamento**, especialmente **3.1, 3.2, 3.3, 3.4 e Apêndice A**. **Não copiar** domínio, requisitos, tecnologias nem arquitetura do TalentHire para o SERN.
4. Relatórios de inspeção do MIND-small e demais documentos do projeto, quando necessários para confirmar a existência ou o significado de campos.

**Se alguma fonte não estiver acessível:** declarar o nome da fonte e a limitação no relatório. **Não alegar tê-la lido.** Conflitos entre materiais devem ser registrados e fundamentados, nunca resolvidos silenciosamente. As exigências explícitas do orientador prevalecem sobre sugestões genéricas do exemplo TalentHire; o protocolo de pesquisa atual não pode ser alterado por iniciativa própria.

## 3. Contexto do TCC — restrições que devem ser preservadas

- **Objeto científico:** comparação da qualidade da **reordenação retrospectiva de notícias já expostas** em impressões do **MIND-small**. O sistema **não** é um portal comercial que recomenda notícias em produção para leitores externos.
- **Público principal:** um **pesquisador/operador** que prepara dados, configura, executa, acompanha e analisa os experimentos. Não inventar requisitos de contas, autenticação, usuários consumidores ou multiempresa.
- **Quatro condições do delineamento fatorial 2 × 2:**
  - **A:** histórico de interações;
  - **B:** histórico + contexto temporal (hora registrada da impressão);
  - **C:** histórico + representação semântico-relacional (vínculos tipados de menção notícia–entidade em **título** e **resumo**);
  - **D:** histórico + contexto + semântica.
- **Modelo científico:** arquitetura neural com embeddings, agregação de histórico e pontuação por produto interno; quatro configurações comparáveis e treinadas separadamente. Não substituir automaticamente a baseline por KGAT, PING, GNN ou outro modelo.
- **Grafo:** estrutura **bipartida de vínculos tipados entre notícias e entidades anotadas**, sem exploração automática do grafo completo do Wikidata.
- **Avaliação:** listas completas de candidatos por impressão, **NDCG@10 como métrica principal**, Recall@10 complementar, contrastes fatoriais, interação e estimativa de incerteza. Não apresentar resultados fictícios como dados reais.
- **Particionamento temporal e ausência de vazamento:** respeitar treinamento, validação interna, reajuste e teste final especificados na metodologia; dados de teste não podem orientar treinamento nem escolha de hiperparâmetros.
- **Implementação prevista:** Python para os módulos experimentais (PyTorch é opção compatível com a metodologia); **interface local em painel web é proposta**, com **Streamlit como alternativa a avaliar, não decisão irrevogável**. Se a versão atual do TCC disser apenas CLI/linha de comando, registrar a **alteração de escopo proposta** e os pontos do texto/cronograma que precisam ser adequados, sem fingir que já foram alterados.
- **Infraestrutura:** máquina disponível com **GTX 1650, 4 GB de VRAM**, com ajustes de lote e alternativa em CPU se necessário; não prometer desempenho, tempo de execução ou cabimento em VRAM sem teste.
- **Etapas:** TCC I = **projeto e documentação**; TCC II = implementação, testes, treinamento, avaliação e apresentação de resultados. Mockups não são telas já desenvolvidas.
- **Uso do MIND-small:** observar as condições oficiais de utilização; não pressupor autorização de redistribuição dos arquivos originais.

Se houver divergências em relação ao texto científico mais atual, **registrar uma questão para decisão**, em vez de substituir o conteúdo por suposição.

## 4. Escopo exclusivo do Worker 01

**Você deve:**

1. Definir a **visão do produto**, sua finalidade, problema operacional que resolve, público e contexto de execução.
2. Especificar **escopo positivo e exclusões**, separando o protótipo acadêmico de sistemas externos ou de produção.
3. Identificar **atores/papéis** relevantes, evitando inflar a quantidade de usuários.
4. Descrever o **fluxo operacional ponta a ponta** do pesquisador, do MIND-small à exportação dos resultados, incluindo validações e falhas principais.
5. Elaborar um **catálogo de requisitos funcionais (RF)** e **não funcionais (RNF)**, com descrições inequívocas, prioridade, origem e **critérios verificáveis de aceitação**.
6. Descrever uma **arquitetura lógica/conceitual** em módulos, responsabilidades e relações (interface, preparação dos dados, configurações, orquestração, modelos, treinamento, avaliação, persistência e exportação), sem assumir implementação já pronta.
7. Identificar **entidades/dados persistidos de maneira conceitual** (por exemplo, experimento, configuração, execução, artefato, métrica e relatório), mas **sem** elaborar diagrama de classes formal ou DER completo — responsabilidades futuras dos demais Workers.
8. Criar uma **matriz inicial de rastreabilidade** entre RF/RNF, operações esperadas, futuro caso de uso UC01–UC06, futuras telas e evidências de aceitação. Os demais Workers aprofundarão essa matriz.
9. Identificar **decisões em aberto e impactos no TCC** decorrentes da nova interface e da separação em módulos; apontar trechos do documento que provavelmente precisarão mudar.
10. Produzir os **dois arquivos Markdown exigidos** e quaisquer anexos estritamente necessários.

**Você não deve:**

- Criar os diagramas UML finais, os mockups finais ou a matriz completa de riscos — são atividades dos Workers **02–06**.
- Implementar uma aplicação, treinar os modelos, simular resultados como reais ou criar números científicos novos.
- Redefinir dataset, hipóteses, divisão temporal, equação neural, métricas ou arquitetura científica sem autorização.
- Copiar funcionalidades do TalentHire que não tenham relação com execução e análise de experimentos.
- Inserir novas exigências de cadastro/login, banco de dados remoto, API pública, painel de notícias para consumidores, inferência online, serviço em nuvem ou múltiplos perfis sem necessidade justificada e aprovação.

## 5. Catálogo inicial de requisitos — base a consolidar

Use os identificadores abaixo **sem renumerá-los arbitrariamente**. Este é um **ponto de partida**, a ser confrontado com os documentos e refinado. Alterações necessárias devem aparecer em uma **tabela de propostas de mudança**, com motivação e impacto; não presumir aprovação.

### 5.1 Requisitos funcionais propostos

| ID | Capacidade exigida | Evidência de aceitação a detalhar |
|---|---|---|
| **RF01** | Indicar/localizar os arquivos locais necessários do MIND-small. | Entrada e origem dos arquivos explicitadas; não supor upload público obrigatório. |
| **RF02** | Verificar presença, integridade estrutural e campos necessários dos arquivos. | Resultado de validação e mensagens de erro identificáveis. |
| **RF03** | Preparar dados e partições temporais preservando históricos, impressões e listas de candidatos. | Procedimento rastreável e separação treinamento/validação/teste. |
| **RF04** | Configurar condições A, B, C e D, mostrando os componentes ativos. | Seleção compatível com o desenho 2 × 2. |
| **RF05** | Informar e registrar hiperparâmetros, sementes e orçamento de execução. | Configuração persistida e passível de consulta. |
| **RF06** | Iniciar e acompanhar o treinamento/etapas do experimento, registrando status, logs e falhas. | Mudanças de estado observáveis e erros compreensíveis. |
| **RF07** | Registrar e consultar histórico de execuções, configurações e artefatos reproduzíveis. | Execução identificada unicamente e resultados associados. |
| **RF08** | Avaliar rankings nas listas completas de candidatos do teste, sem empregar rótulos no treinamento/pontuação. | Avaliação isolada de treinamento e validação. |
| **RF09** | Calcular NDCG@10 e Recall@10 por impressão e como agregados. | Métricas e critérios de impressão avaliável documentados. |
| **RF10** | Comparar configurações A–D com contrastes fatoriais, interação e intervalos de incerteza. | Resultados comparáveis das mesmas impressões. |
| **RF11** | Consultar resultados em visualizações e tabelas. | Tela de análise acessível a uma execução concluída. |
| **RF12** | Exportar parâmetros, métricas e relatórios das execuções. | Artefatos reabríveis e ligados à execução correta. |

### 5.2 Requisitos não funcionais propostos

| ID | Categoria | O que tornar verificável |
|---|---|---|
| **RNF01** | Reprodutibilidade | Registro de sementes, versões, parâmetros, partições e artefatos. |
| **RNF02** | Integridade metodológica | Barreiras contra uso indevido do teste e vazamento temporal. |
| **RNF03** | Rastreabilidade | Identificador de execução, origem dos dados, histórico de estados e vínculos com resultados. |
| **RNF04** | Robustez e diagnóstico | Tratamento de entradas inválidas, erros e falta de recursos com mensagens adequadas. |
| **RNF05** | Viabilidade computacional | Operação planejada considerando GPU de 4 GB e alternativa CPU, sem garantias não testadas. |
| **RNF06** | Usabilidade | Fluxos claros para pesquisador, interface consistente e distinção entre status/dados ilustrativos e reais. |
| **RNF07** | Manutenibilidade | Separação entre interface, dados, treino, modelos, avaliação e relatórios. |
| **RNF08** | Governança dos dados | Respeito aos termos de uso do MIND-small e não redistribuição indevida. |

**Exigência de qualidade:** para cada requisito, incluir no documento final pelo menos **ID, declaração, justificativa/origem, prioridade, pré-condições ou dependências quando relevantes e critério de aceitação observável**. Evitar requisitos vagos como “ser rápido” ou metas quantitativas inventadas. Se alguma medição exigir piloto no TCC II, registrar *a definir e medir no piloto*, com o método de verificação.

## 6. Contrato para os demais Workers — IDs que devem ser respeitados

As próximas equipes trabalharão a partir desta especificação. Proponha uma associação inicial, sem produzir os artefatos delas:

| Caso de uso sugerido pelo orientador | Objetivo | Relação inicial |
|---|---|---|
| **UC01 — Preparar conjunto de dados** | Localizar, validar e particionar dados. | RF01–RF03 |
| **UC02 — Configurar experimento** | Selecionar A–D, parâmetros e sementes. | RF04–RF05 |
| **UC03 — Treinar modelo** | Executar e acompanhar treino. | RF06–RF07 |
| **UC04 — Avaliar modelo** | Gerar rankings e calcular métricas. | RF08–RF09 |
| **UC05 — Comparar configurações** | Contrastes, interação e incerteza. | RF10–RF11 |
| **UC06 — Consultar/exportar resultados** | Histórico, detalhes e exportações. | RF07, RF11–RF12 |

**Telas previstas para os mockups (mínimo do orientador):**

- **T01:** painel/histórico de experimentos;
- **T02:** configuração do dataset, condições A–D e hiperparâmetros;
- **T03:** acompanhamento da execução, logs, estados e falhas;
- **T04:** comparação, visualização e exportação de resultados.

A associação requisito–caso–tela deve ser **indicativa e coerente**; o Worker 02 definirá os casos de uso completos, e o Worker 05 definirá as telas finais. Caso um requisito não precise de interface visível, identificá-lo como operação interna em vez de inventar uma tela.

## 7. Entregáveis obrigatórios

Entregar os dois arquivos abaixo em **Markdown verdadeiro (`.md`)**, na área acessível do projeto, com links/caminhos exatos na resposta final.

### Arquivo A — `SERN_especificacao_software_requisitos_v01.md`

Estrutura mínima:

1. Identificação, versão e estado **“proposta para revisão”**.
2. Fontes efetivamente consultadas e diferenças de versão relevantes.
3. Visão geral, problema operacional, objetivos e usuário principal.
4. Escopo dentro/fora, pressupostos, restrições e fronteira do sistema.
5. Fluxo de uso ponta a ponta, com cenários de sucesso e falha.
6. Arquitetura lógica: módulos, interfaces entre eles e decisões ainda abertas.
7. Modelo conceitual dos registros/artefatos (sem DER final).
8. Catálogo completo RF com critérios de aceitação e prioridades.
9. Catálogo completo RNF com critérios de verificação e prioridades.
10. Matriz inicial de rastreabilidade RF/RNF ↔ UC ↔ tela ↔ evidência.
11. Relação com os requisitos do orientador e com o exemplo TalentHire.
12. Impactos no TCC atual, especialmente a passagem de CLI para interface local e ajustes necessários de planejamento.
13. Decisões pendentes e propostas de melhoria **não aprovadas**.

### Arquivo B — `relatorio-worker-01.md`

Usar **exatamente** estes títulos, preenchendo com evidências reais:

```markdown
# Relatório de Execução — Worker 01

## 1. Identificação
- Projeto: SERN — TCC I
- Worker: 01 — Software e requisitos
- Data:
- Status geral: Concluído / Parcial / Pendente

## 2. Objetivo recebido

## 3. Fontes efetivamente consultadas
| Fonte | Seção consultada | Contribuição | Limitações de acesso |
|---|---|---|---|

## 4. Escopo autorizado e exclusões

## 5. Atividades efetivamente realizadas

## 6. Artefatos entregues
| Arquivo | Local/caminho | Conteúdo | Status |
|---|---|---|---|

## 7. Verificação dos requisitos e critérios de aceite
| Item da ordem | Evidência verificável (seção/arquivo) | Estado | Observações |
|---|---|---|---|

## 8. Conformidade com o TCC e o parecer V6

## 9. Inconsistências ou riscos identificados

## 10. Mudanças de escopo propostas (não aprovadas)

## 11. Pendências e limitações

## 12. Parecer do próprio Worker
- Classificação: Atendido integralmente / parcialmente / não atendido
- Justificativa:
- Próximas ações recomendadas:
```

**Importante:** no item 7 do relatório, usar evidências concretas, como `SERN_especificacao_software_requisitos_v01.md, seção 8, RF03`, e não apenas “atendido”. Distinguir **produzido**, **revisado**, **testado** e **aprovado**; não afirmar revisão/aprovação por terceiros sem evidência.

## 8. Critérios para aceitação pela coordenação do TCC

O Worker 01 só poderá ser considerado **pronto para revisão** se:

- [ ] Entregou **ambos** os arquivos `.md` e informou os caminhos reais.
- [ ] Examinou o parecer V6, a metodologia atual disponível e o TalentHire, **ou** declarou precisamente as fontes inacessíveis.
- [ ] Descreveu usuário principal, propósito, escopo positivo, exclusões e fluxo de uso.
- [ ] Refinou os **12 RF** e **8 RNF**, preservando os IDs ou explicando qualquer proposta de alteração.
- [ ] Cada RF/RNF tem um critério de aceitação/checagem verificável, e dependências/limitações pertinentes.
- [ ] Definiu arquitetura lógica coerente com **Python, MIND-small, A–D, validação e avaliação**.
- [ ] Manteve a separação **TCC I (projeto) / TCC II (implementação e resultados)**.
- [ ] Criou rastreabilidade inicial **RF/RNF → UC01–UC06 → T01–T04** (onde aplicável).
- [ ] Registrou riscos de escopo e ajustes necessários na metodologia/cronograma pelo acréscimo da interface.
- [ ] Não criou resultados de ML fictícios, UML/mockups finais nem funcionalidades não autorizadas.
- [ ] O relatório identifica pendências, decisões abertas e justificativa de atendimento.

**Critério de qualidade adicional:** os RF e RNF devem poder orientar os outros workers **sem que cada um tenha de inventar o funcionamento do sistema**. Se houver escolhas ainda abertas, apresentá-las com alternativas e registrar qual decisão depende de validação do estudante/orientador.

## 9. Formato da resposta final ao concluir

Informar de maneira objetiva:

1. Nome e caminho do arquivo de especificação.
2. Nome e caminho do relatório do Worker.
3. Síntese das decisões tomadas, separando definições consolidadas e propostas ainda não aprovadas.
4. Pendências identificadas e referências exatas às seções pertinentes.
5. Parecer: **pronto para revisão** ou **parcial**, nunca “aprovado definitivamente” por iniciativa própria.

**Não encaminhar alterações automaticamente para o LaTeX do TCC nem para os outros Workers antes da revisão dos dois arquivos.**

---

**Resumo do contrato:** seu trabalho é transformar a metodologia experimental existente em uma **especificação verificável de software**, preservando a ciência e documentando o que será efetivamente implementado no TCC II. O relatório Markdown é parte obrigatória da entrega.
