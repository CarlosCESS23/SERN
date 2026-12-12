# SERN — Matriz de rastreabilidade da interface

**Versão** — v0.1, 10 de dezembro de 2026. Os vínculos funcionais e as telas seguem a § 10 da v0.2. A matriz distingue a evidência visível, sua ausência na captura e as operações internas que podem sustentar a informação mostrada. Cada captura é identificada pelo número e título registrados no inventário. [Especificação oficial v0.2](../requisitos/SERN_especificacao_software_requisitos_v02.md) · [Inventário e análise](../../workers/worker5/resultados/SERN_auditoria_mockups_v01.md)

## 1. Elementos, operações e cobertura

**Presente** indica representação estática visível. **Parcial** identifica uma representação incompleta ou ambígua. **Ausente** indica que o elemento esperado não está no quadro examinado. **Sem base** indica controle visível cuja ação voluntária não está especificada. A coluna de RNF identifica a propriedade aplicável. Os estados da matriz se referem à captura.

| Visão e evidência | Elemento ou operação | RF | RNF | UC | Cobertura na captura |
| --- | --- | --- | --- | --- | --- |
| Todas as seis visões | Faixa de dados fictícios e interface proposta | — | RNF06 | — | **Presente.** O recorte 04_01 também identifica dados fictícios. |
| 01 · T01 | Menu Visão geral, Configuração, Execução, Resultados, Rankings e Arquitetura | RF07, RF11 | RNF06 | UC03, UC06 | **Parcial.** As entradas são visíveis. A ligação com histórico e o comportamento real da navegação ficaram sem teste. |
| 01 · T01 | “Configurar experimento” | RF01–RF05 no destino | RNF06 | UC01, UC02 | **Presente.** O botão sinaliza entrada no percurso de T02. |
| 01 · T01 | Condições, partições e métricas | RF03, RF04, RF09 | RNF02, RNF06 | UC01, UC02, UC04 | **Presente.** Resumo de leitura dos invariantes. |
| 01 · T01 | Histórico com seleção de lote e tentativa | RF07, RF11 | RNF01, RNF03, RNF06 | UC03, UC06 | **Ausente.** A visão geral não mostra lista de execuções ou acesso por registro. Pendência 01. |
| 02 · T02 | Identificação da base MIND-small e das origens `train`/`dev` | RF01 | RNF03, RNF06, RNF08 | UC01 | **Parcial.** Nome da base visível. Campos das duas origens locais e identificação dos TSVs ausentes. Pendência 02. |
| 02 · T02 | Validar, identificar inconsistências e impedir avanço | RF02 | RNF02–RNF04, RNF06 | UC01 | **Ausente.** Nenhum estado ou diagnóstico de validação visível. Pendência 02. |
| 01 e 02 · T01 e T02 | Cortes temporais, manifesto e partições preparadas | RF03 | RNF01–RNF03, RNF06 | UC01 | **Parcial.** Períodos no T01 e menção ao corte no T02. Identificação, contagens e evidência do manifesto não aparecem. Pendência 02. |
| 02 · T02 | Matriz A–D, marcações e distinção da seleção | RF04 | RNF02, RNF03, RNF06 | UC02 | **Parcial.** Os fatores e as quatro marcações conferem. Seleção individual, restrições e retorno de validação ficaram sem evidência. Pendência 03. |
| 02 · T02 | Lista de sementes, pares, seleção pela NDCG@10 e controles editáveis | RF05 | RNF01–RNF03, RNF06 | UC02, UC03 | **Parcial.** Lista comum e controles do protocolo são descritos. Valores, hiperparâmetros, busca e orçamento não estão visíveis. Pendência 03. |
| 02 · T02 e 03 · T03 | Confirmar configuração e iniciar execução | RF05, RF06 | RNF01, RNF03, RNF06 | UC02, UC03 | **Parcial.** “Iniciar execução” está em T02 e T03 mostra o lote em curso. O ponto de disparo conforme TR1 não está demonstrado. Pendência 04. |
| 03 · T03 | ID do lote, condições, etapa atual, progresso, estado e “Na fila” | RF06, RF07 | RNF03, RNF04, RNF06 | UC03, UC06 | **Parcial.** Há estado por condição e totais. Semente ou ID de tentativa e equivalência com **Aguardando** ficam implícitos. Pendência 05. |
| 03 · T03 | Cartão de etapas, “Progresso geral” e disponibilidade da avaliação | RF06, RF09, RF10 | RNF02–RNF04, RNF06 | UC03, UC04, UC05 | **Parcial.** A/B avaliadas e etapa global com teste em branco permitem leituras conflitantes. A unidade dos 50% precisa ser explícita. Pendência 05. |
| 03 · T03 | Registro com horários, eventos e tempo decorrido | RF06, RF07 | RNF01, RNF03, RNF04, RNF05, RNF06 | UC03, UC06 | **Parcial.** Progresso e eventos ficam visíveis. O tempo decorrido não demonstra medição de recursos no piloto nem a recuperação dos registros. |
| 03 · T03 | “Pausar” e “Cancelar” | — | — | — | **Sem base.** Controles visíveis sem ação voluntária especificada. O contexto é RF06/RF07 e UC03. Pendência 06. |
| 03 · T03 | Estado **Falhou/Interrompida**, diagnóstico e nova tentativa | RF06, RF07 | RNF03, RNF04, RNF06 | UC03 | **Ausente.** A captura mostra processamento normal. Pendência 07. |
| 03 e 04 · T03 e T04 | Estado da avaliação e saída por condição | RF08, RF09 | RNF02, RNF03, RNF06 | UC04 | **Parcial.** O estado e a métrica são observáveis. A ordenação, a separação dos rótulos e a persistência pertencem ao motor. |
| 04 · T04 | Tabela, gráfico, destaques e identificação do lote/teste | RF09, RF11 | RNF01–RNF03, RNF06 | UC04, UC05, UC06 | **Parcial.** As duas métricas estão identificadas. Semente, Q, denominador e exclusões não aparecem. Pendência 08. |
| 04 · T04 | Contrastes, interação, aviso de IC e disponibilidade | RF10, RF11 | RNF02, RNF03, RNF06 | UC05, UC06 | **Parcial.** As fórmulas conferem nos valores mostrados. ICs somente anunciados. Sem distinção explícita entre o lote completo ilustrado e o instante de T03. Pendência 08. |
| 04 · T04 | “Inspecionar rankings” | RF11 | RNF06 | UC06 | **Presente.** O atalho representa a transição para a subvisão de T04. |
| 04 · T04 | Exportar parâmetros, métricas e relatório | RF12 | RNF01, RNF03, RNF04, RNF06, RNF08 | UC06 | **Ausente.** Controle, estado de exportação, destino gravável e diagnóstico não foram demonstrados. Pendência 09. |
| 05 · T04, Rankings | Chave `dev / SIM-042`, hora, 12 candidatos, dois cliques e seletor | RF11 | RNF02, RNF03, RNF06, RNF08 | UC06 | **Presente.** Seleção e contexto da impressão estão representados. |
| 05 e 04_01 · T04, Rankings | Mesmas linhas visíveis para A–D, posições e “Clique observado” | RF08 como saída interna, RF11 como consulta | RNF02, RNF03, RNF06, RNF08 | UC04, UC06 | **Parcial.** Cinco de 12 candidatos e posições conferidos. As demais páginas ficam sem evidência. Pendência 10. |
| 05 e 04_01 · T04, Rankings | Busca por título, filtros Condição/Clique, limpar filtros, itens por página e paginação | RF11 | RNF02, RNF06, RNF08 | UC06 | **Presente.** Controles propostos de apresentação. Sem teste de comportamento. Pendência 10. |
| 05 · T04, Rankings | “Voltar aos resultados” e atalho lateral Rankings | RF11 | RNF06 | UC06 | **Presente.** Entradas e saídas visíveis da subvisão de T04. |
| 06 · Arquitetura complementar | Pesquisador, painel local, motor e consulta de saídas | — | RNF06, RNF07 | — | **Parcial.** Explica a separação, mas reúne CLI e núcleo e omite TensorFlow/Keras e a preferência por Streamlit. Pendência 11. |
| 06 · Arquitetura complementar | Entrada MIND-small, rótulos e persistência local | RF03, RF07, RF08, RF09 como responsabilidades internas | RNF01, RNF02, RNF03, RNF07, RNF08 | UC01, UC03, UC04, UC06 como contexto | **Parcial.** Uma seta geral deixa a segregação implícita. Os arquivos ilustram persistência local, cujo formato permanece em D04. Pendências 12 e 13. |

## 2. Cobertura das operações do Pesquisador

| Caso | Vínculos principais na v0.2 | Evidência e lacuna |
| --- | --- | --- |
| UC01 — Preparar conjunto de dados | RF01–RF03, T02 | Nome da base e referência ao protocolo. Seleção local, validação e diagnóstico em aberto no mockup. Captura 02. |
| UC02 — Configurar experimento | RF04–RF05, T02 | Matriz correta. Registro de sementes, parâmetros e escolhas e confirmação da configuração precisam de representação. Captura 02. |
| UC03 — Treinar modelo | RF05–RF07, T03 com histórico em T01 | Acompanhamento e eventos são visíveis. Disparo, estados por tentativa e falha exigem os alinhamentos documentados. Capturas 01, 02 e 03. |
| UC04 — Avaliar modelo | RF08–RF09, estado em T03 e saídas em T04 | Estado “Avaliação final”, métricas e posições observáveis. Sem comprovação do acesso segregado a rótulos, da população Q ou do ranking integral. Capturas 03, 04 e 05. |
| UC05 — Comparar configurações | RF10–RF11, T04 | Sete contrastes conferidos na ilustração. IC, semente e disponibilidade global ainda precisam de representação. Capturas 03 e 04. |
| UC06 — Consultar e exportar resultados | RF07, RF11, RF12, T01 e T04 | Consulta ilustrada, histórico e exportação sem controle visível. Capturas 01, 04 e 05. |

As oito dimensões RNF01–RNF08 aparecem nos vínculos aplicáveis. A avaliação de usabilidade, integridade metodológica, persistência e desempenho como propriedades do software depende da implementação. [Pendências e propostas](../../workers/worker5/resultados/SERN_pendencias_mockups_v01.md) · [Verificações e limitações](../../workers/worker5/resultados/relatorio-validacao-ui.md)
