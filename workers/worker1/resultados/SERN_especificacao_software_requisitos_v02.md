# SERN — Especificação de software e requisitos

## 1. Identificação

- **Projeto** — TCC I, *Contribuição do Contexto e do Conhecimento Semântico-Relacional na Recomendação de Itens: uma Avaliação Experimental 2 × 2*.
- **Produto proposto** — SERN, Sistema Experimental de Recomendação de Notícias. Worker 01.
- **Versão** — v0.2, atualização pontual de 10 de dezembro de 2026.
- **Estado** — documento-base oficial para o Worker 02, conforme autorização do estudante de 10 de dezembro de 2026. Os critérios descrevem verificações a executar no TCC II.
- **Histórico** — atualização da [v0.1, revisão tecnológica](SERN_especificacao_software_requisitos_v01.md). A v0.2 explicita o escopo do painel na modelagem, os gatilhos do fluxo e a referência de rastreabilidade.
- **Relatório de execução** — [relatorio-worker-01.md](relatorio-worker-01.md).

## 2. Fontes e versões

| Ref. | Fonte efetivamente consultada | Uso nesta especificação |
| --- | --- | --- |
| O | [Ordem de Trabalho do Worker 01](/home/carloscess/INSTRUCOES_WORKER_01_SERN.md), leitura integral | Escopo, IDs, entregáveis e critérios desta etapa. |
| V | [Parecer V6 do orientador](/home/carloscess/Downloads/Parecer_Orientacoes_TCC_I_Carlos_Souza_V6.docx), de 09/12/2026, especialmente §§ 3, 4, 5.1–5.4, 6, 8 e 9 | Exigências de projeto de software e continuidade do TCC I. |
| M | [TCC I, compilação local main.pdf](/home/carloscess/Documentos/TCC/TCCLat/main.pdf), 66 páginas, 09/12/2026 às 18h43 em Manaus. §§ 1.1.1, 1.3, 4.2–4.8 e caps. 5–6, com conferência no [LaTeX da metodologia](/home/carloscess/Documentos/TCC/TCCLat/metodologia/metodologia.tex) | Referência do protocolo científico e localizadores das alterações propostas. A numeração citada é a impressa. |
| M0 | [Exportação local com o nome-base citado no parecer](/home/carloscess/Documentos/TCC/TCC_6_Carlos_Souza_2612091820), PDF de 66 páginas, às 18h23 | Contraprova de versão. A cópia local está sem extensão. A comparação textual com M revelou diferenças de composição em fórmulas e na Figura 9, sem divergência identificada nas regras do protocolo ou na exclusão da interface gráfica. |
| T | TalentHire FASE 1 rev. 1, §§ 3.1–3.4 e Apêndice A, anexo da [conversa de origem](chatgpt-conversation://6b12177b-3ff4-83e8-b7b7-724f522b2b00) | Referência de organização, nível de detalhe e vínculos entre requisitos e artefatos. |
| D | [Inspeção do MIND-small](analise-mind-small/relatorio-mind-small.md), §§ 1–5, e inspeção estrutural dos ZIPs locais `MINDsmall_train.zip` e `MINDsmall_dev.zip` | Campos, distribuições, contagens e cobertura. O teste do TCC corresponde à distribuição oficial `dev`. |
| P | [Briefing visual](proposta-visual-tcc/briefing-interface-tcc-i.md) e [proposta de texto e planejamento](proposta-visual-tcc/texto-e-planejamento-tcc-i.docx), de dezembro de 2026 | Antecedentes da interface, do motor por linha de comando e do planejamento, sujeitos à conciliação das propostas nas §§ 12–13. |
| MS | [Distribuição oficial e acesso aos termos do MIND](https://msnews.github.io/#download) e [referência de campos da Microsoft](https://learn.microsoft.com/en-us/azure/open-datasets/dataset-microsoft-news#newstsv) | Origem, finalidade de pesquisa e descrição dos campos. A listagem oficial enumera oito campos de notícias, confirmados nos ZIPs locais. |
| U | Definição tecnológica informada pelo estudante nesta conversa, em 10/12/2026 | Python com TensorFlow e Keras no núcleo experimental. Streamlit como tecnologia preferencial da interface local. |

V define as exigências acadêmicas de software. M rege as regras experimentais. O orienta o trabalho do Worker 01. T, D e P dão apoio documental. Quando um material anterior sugere opções que divergem de M, a regra vigente do experimento vem de M. As mudanças propostas para a monografia estão registradas nas §§ 12–13.

## 3. Visão, finalidade e ator

O pesquisador precisa conduzir um experimento de ponta a ponta e demonstrar quais entradas, parâmetros e etapas produziram cada ranking, métrica e contraste. O SERN reúne essas operações em uma ferramenta local, registra as decisões antes do teste e permite recuperar os resultados com sua origem.

O **pesquisador**, também operador do protótipo, indica os arquivos, revisa dados e configurações, inicia e acompanha a execução, inspeciona resultados e exporta evidências. O orientador e a banca podem revisar os artefatos da pesquisa. No uso previsto, há um único papel na interface. Os usuários anonimizados presentes em `behaviors.tsv` são sujeitos registrados na base. MIND-small é a fonte de dados e o sistema de arquivos local fornece entradas e armazena saídas.

## 4. Escopo, fronteira e protocolo

**Dentro do escopo.** Preparar e validar o MIND-small, configurar o desenho A–D, treinar e reajustar os modelos, acompanhar o processamento, produzir rankings e métricas, analisar contrastes e incerteza, recuperar histórico e exportar evidências. Para a modelagem do TCC I, o painel local do pesquisador é representado pelas telas T01–T04, com Streamlit como preferência tecnológica. A incorporação dessa proposta à monografia, o mínimo funcional e a integração do painel seguem as decisões D01 e D02.

**Fora do escopo.** Portal de notícias, leitores como usuários, cadastro e autenticação, perfis múltiplos, recomendação online, geração de candidatos, coleta adicional de dados, exploração do grafo completo do Wikidata, API pública, serviços de nuvem ou banco remoto obrigatórios e redistribuição dos dados brutos.

**Contexto de execução.** Entradas sob licença, em armazenamento local. Motor modular em Python com TensorFlow e Keras para definição, treinamento e avaliação dos modelos neurais. O pesquisador usará a mesma máquina para operar o protótipo e consultar os resultados. O piloto avaliará GPU GeForce GTX 1650 de 4 GB de VRAM, alternativas em CPU e ajustes de lote. O calendário de M1–M5 continua relativo ao TCC II.

**Fases.** O TCC I documenta a análise, o projeto e a inspeção preliminar da base. O TCC II contempla implementação, integração, piloto, testes do software, treinamento, avaliação e resultados empíricos. Qualquer exemplo de interface para o TCC I deve identificar seu caráter ilustrativo.

### 4.1 Condições e invariantes

| Condição | Histórico de interações | Hora registrada da impressão | Vínculos tipados de menção |
| --- | --- | --- | --- |
| A | Sim | Ausente | Ausente |
| B | Sim | Sim | Ausente |
| C | Sim | Ausente | Sim |
| D | Sim | Sim | Sim |

A unidade experimental é a **impressão**, identificada pela origem `train` ou `dev` e pelo ID original. As quatro condições reordenam retrospectivamente a mesma lista completa de notícias expostas. A hora é a do registro original, codificada ciclicamente conforme M §§ 4.4.1 e 4.5.4. A semântica usa o grafo bipartido de notícias e entidades anotadas, com tipos distintos para menção em título e em resumo. O modelo usa embeddings aprendidos, agregação de histórico e uma função de pontuação de produto interno com viés, segundo M §§ 4.5.3–4.5.7, equações 4.2–4.10. Os pesos são ajustados separadamente. As condições compartilham a função objetivo, a dimensão das representações, o protocolo de seleção e, por etapa e semente, os pares de treino.

| Etapa | Origem e datas de 2019 | Regra |
| --- | --- | --- |
| Treino inicial | `train`, 09–13/11 | Ajustar representações e pesos. Gerar um par com negativo exposto sem clique por positivo, na própria impressão, conforme M § 4.5.7. Compartilhar os pares por semente entre A–D e mantê-los fixos nas épocas da execução. |
| Validação interna | `train`, 14/11 | Avaliar listas completas. Selecionar hiperparâmetros e número de épocas pela NDCG@10, conforme critérios fixados no piloto. |
| Reajuste final | `train`, 09–14/11 | Reiniciar o treinamento com as escolhas congeladas, incluindo os rótulos de 14/11 na aprendizagem. Regenerar os pares para esse período com a mesma regra e controle de sementes. |
| Teste final | `dev`, 15/11 | Pontuar com o modelo reajustado e congelado. Os cliques só entram no cálculo das métricas, depois da pontuação e ordenação. |

O histórico vem do arquivo, com as ocorrências repetidas preservadas. Histórico vazio recebe vetor nulo. Notícia de ID não visto no ajuste recebe identidade e viés neutros, podendo ainda contribuir com seus vínculos válidos em C/D. Para cada tipo de menção, entidades fora do vocabulário aprendido no ajuste ficam fora da média e a agregação é nula quando o conjunto válido está vazio. Nenhuma dessas ausências elimina candidato ou impressão. O desempenho diz respeito à reordenação nas exposições observadas e ao recorte de teste. Clique serve como referência binária observada, com as limitações do viés de exposição e de posição.

## 5. Fluxo operacional do pesquisador

1. **Preparar os dados.** Indicar as duas origens locais e verificar estrutura, campos, datas e vínculos com notícias. O motor registra as entradas, produz o manifesto temporal e informa inconsistências. Arquivo ausente, campo obrigatório inválido ou data fora da distribuição esperada impedem o avanço enquanto a inconsistência estiver aberta. Ausências válidas têm tratamento documentado.
2. **Configurar.** Conferir a matriz A–D, as partições, as sementes, a dimensão comum, os hiperparâmetros e o orçamento comparável. Cada disparo referencia uma configuração registrada. Alterações posteriores ficam associadas a uma nova configuração e, se executadas, a um novo registro, preservando o histórico da anterior.
3. **Executar e acompanhar.** O motor registra as etapas por condição e semente, incluindo preparação, treino, validação, reajuste, avaliação e comparação quando aplicável. A interface exibe estado, etapa corrente, registros e falhas. O piloto usa apenas treino e validação. O teste final depende do congelamento das escolhas e da conclusão do reajuste correspondente.
4. **Avaliar e comparar.** O avaliador materializa rankings completos e métricas por impressão. A comparação fatorial só fica disponível com A–D completas, sementes e protocolo compatíveis e as mesmas impressões avaliáveis, listas e referências de relevância. Se um componente falhar, as evidências preservadas são identificadas como parciais e o relatório fatorial fica indisponível.
5. **Consultar e exportar.** Pelo histórico, recuperar o lote, suas execuções e resultados. Em uma execução avaliada, consultar tabelas e gráficos e inspecionar, dentro da análise, as posições de uma impressão por origem e ID. Exportar parâmetros, métricas e relatórios com a identificação da origem experimental. Falhas de armazenamento ou de exportação exibem diagnóstico e preservam a versão anterior dos resultados.

**Gatilhos para a modelagem.** O pesquisador indica os dados, confirma a configuração, inicia a execução em T03 e acompanha seu estado. Na execução de piloto, o motor usa treino e validação. Na execução final, o motor realiza o reajuste com as escolhas congeladas e encadeia a avaliação após o reajuste válido. A comparação é calculada quando estão disponíveis avaliações compatíveis de A–D por semente. O pesquisador acompanha a avaliação em T03, consulta a avaliação e a comparação em T04 e solicita a exportação quando houver evidências disponíveis. UC04 e UC05 descrevem essas etapas observáveis da execução e da consulta aos resultados.

A execução terá os estados propostos **Aguardando**, **Em andamento**, **Concluída**, **Falhou** e **Interrompida**. O lote indica progresso por condição e semente e só representa uma comparação concluída após o registro consistente de seus resultados. Uma nova tentativa fica vinculada ao registro anterior. A recuperação a partir de um checkpoint depende da compatibilidade do artefato e da decisão D05.

## 6. Arquitetura lógica

| Módulo | Entrada e responsabilidade | Saída e relação com os demais |
| --- | --- | --- |
| Interface local | Camada de apresentação, preferencialmente em Streamlit. Revisa configuração, solicita execução, consulta estado e exibe resultados. | Envia solicitações ao motor por um contrato de integração e consome os estados e resultados produzidos por ele. Renderiza as telas T01–T04. |
| Configuração e protocolo | Referências aos dados, A–D, sementes, parâmetros, orçamento e modo de execução. Valida escolhas e congela a configuração usada. | Configuração identificada e validada para o orquestrador. |
| Preparação de dados | `behaviors.tsv` e `news.tsv` de cada origem. Valida, cria a chave composta e organiza candidatos, históricos, vínculos e partições. | Manifesto e conjuntos separados por etapa. Entradas de pontuação e rótulos ficam em trilhas distintas. |
| Orquestração | Configuração validada, partições e identidade do lote. Encadeia etapas, impõe pré-condições e registra transições. | Tarefas e estados por condição e semente. Encaminha falhas ao registro, inibe saídas incompletas e só habilita comparação com entradas compatíveis. |
| Modelos e representações | Modelos neurais definidos com TensorFlow e Keras. Usam histórico, identidade da notícia e, conforme A–D, hora e menções tipadas. | Escores por impressão e candidato. Recebe parâmetros aprendidos pelo treinador e expõe pontuação ao avaliador. |
| Treinamento, validação e reajuste | Rotinas em Python com TensorFlow e Keras. Usam partições autorizadas, pares por etapa e semente e a especificação neural de M. | Parâmetros aprendidos, métricas internas, escolhas congeladas, checkpoints e diagnósticos. A validação interna usa as mesmas regras de métricas e listas completas. |
| Avaliação | Modelo reajustado e congelado, históricos, hora, metadados permitidos e listas completas. | Rankings gerados antes de acessar os rótulos do teste. A rotina de métricas recebe rankings e rótulos para produzir valores por impressão e agregados. |
| Comparação | Métricas de A–D, identidade das impressões e agrupamento por usuário. | Contrastes, interação, intervalos e diagnósticos de incompatibilidade, vinculados às execuções e às sementes. |
| Persistência | Configurações, eventos, partições, modelos, rankings e análises. | Registros e artefatos locais, consultáveis por identificador e estágio de completude. Publica apenas artefatos finalizados como evidência de conclusão. |
| Exportação | Resultados persistidos, configuração, identificação e categorias autorizadas de conteúdo. | Pacote local reabrível, com manifesto de origem e falhas de escrita identificáveis. |

O núcleo em Python usa TensorFlow e Keras para definir, treinar e avaliar os modelos neurais. O motor é responsável pelo protocolo experimental, incluindo pontuação, métricas e análise estatística. A interface local, preferencialmente em Streamlit, é responsável pela apresentação e pelas ações do pesquisador. Propõe-se preservar uma entrada por linha de comando para reprodução e integração. O painel poderá acionar o motor como processo local e ler seus arquivos de estado e resultado, ou usar um adaptador interno com contrato equivalente. A execução continua consultável quando a interface for recarregada. As versões do ambiente, a integração e a persistência física serão verificadas no TCC II (§ 13).

## 7. Registros conceituais e vínculos

| Registro ou artefato | Conteúdo mínimo e vínculos |
| --- | --- |
| Dados e partições | Origem, arquivos, versão ou impressões digitais, regras e períodos, contagens e relatório de validação. A impressão tem chave composta, usuário anonimizado para agrupamento interno, horário, histórico e candidatos. Os rótulos têm acesso restrito ao estágio autorizado. A notícia tem ID e menções vinculadas ao tipo título ou resumo. |
| Experimento e configuração | Identificação, versão do protocolo, referência aos dados, condições, sementes, parâmetros, orçamento, regras e escolhas congeladas. Uma configuração pode originar novos lotes. |
| Lote, execução e evento | Identificador do lote e identificador individual por tentativa, condição e semente. Ligação à configuração, partições, ambiente, versão do código, estado, etapa, horários e mensagens. O lote reúne as execuções de comparação. |
| Modelo e demais artefatos | Identidade e origem da execução, etapa, arquivos de pares ou referência reproduzível, representação aprendida, checkpoint e resultado de validação, com integridade verificável. |
| Ranking e métrica | Origem e ID da impressão, execução, condição, semente e posição/escore por candidato. A métrica referencia a impressão avaliável ou o agregado, com conjunto avaliado, denominador e motivos das exclusões. |
| Comparação e relatório | Ligações às quatro condições e às sementes correspondentes, estimativas e intervalos, método e semente do bootstrap. A exportação registra os itens incluídos, a referência da execução ou do lote e a versão do formato. |

## 8. Requisitos funcionais

**Prioridades propostas.** Crítica indica risco à validade experimental, ao uso autorizado ou à conclusão rastreável. Alta indica uma capacidade obrigatória de operação ou entrega. As duas prioridades integram o aceite. Os códigos AC identificam critérios para o TCC II.

### RF01 — Indicar as fontes locais

**Declaração.** Permitir indicar as pastas locais com os arquivos de `train` e `dev`, preservando origem e referências dos arquivos. **Prioridade.** Alta. **Origem e razão.** O § 5.1, V § 5.1 e M §§ 4.2–4.3.1 exigem entradas identificáveis. **Dependências.** O pesquisador dispõe das distribuições MIND-small e de acesso local de leitura.

**AC-RF01.** Indicar duas pastas locais e conferir a identificação de cada origem, dos dois TSV por origem e de seus caminhos ou referências locais. Informar origem ausente ou caminho ilegível e mostrar qual entrada deve ser corrigida. A interface pode aceitar ZIP como conveniência se a decisão D04 a incluir.

### RF02 — Validar estrutura, integridade e campos

**Declaração.** Verificar presença e legibilidade, estrutura TSV, campos obrigatórios, formato de horário, chaves, rótulos binários e correspondência entre os IDs de histórico/candidatos e os metadados. Distinguir histórico vazio ou conjunto vazio de anotações, que são válidos, de campos corrompidos ou faltantes. **Prioridade.** Crítica. **Origem e razão.** O § 5.1, V § 5.2, M § 4.3.1 e D § 1 sustentam a integridade da preparação. **Dependências.** RF01.

**AC-RF02.** Em uma entrada estruturalmente válida, registrar sucesso e contagens. Repetir com arquivo ausente, linha truncada, timestamp inválido, chave duplicada na mesma origem, JSON de menções malformado ou referência de notícia inválida. Esperar diagnóstico da origem, arquivo e linha ou chave, e bloqueio do processamento enquanto houver inconsistência impeditiva. O mesmo ID de impressão em origens diferentes, histórico vazio e anotações vazias devem ser aceitos.

### RF03 — Preparar partições temporais e dados da impressão

**Declaração.** Aplicar os períodos da § 4.1, preservar chave, histórico e candidatos e registrar as contagens e regras no manifesto. Segregar dados disponíveis para aprendizagem, validação, reajuste e teste. **Prioridade.** Crítica. **Origem e razão.** O § 5.1 e M §§ 4.3.1–4.3.3 protegem o corte temporal e as unidades comparáveis. **Dependências.** RF02, RNF02.

**AC-RF03.** Conferir a alocação nos limites de 13, 14 e 15/11, inclusive o reúso do dia 14 apenas no reajuste posterior à seleção. Comparar chaves, listas e históricos antes e depois da preparação, incluindo repetições e ausências válidas. Na cópia MIND-small inspecionada, reconciliar 126.695 registros no treino inicial, 30.270 na validação interna, 156.965 no reajuste e 73.152 no teste bruto. Registrar divergência de data ou de origem como erro, e distinguir as contagens brutas das avaliáveis pelo RF09.

### RF04 — Configurar A, B, C e D

**Declaração.** Apresentar e selecionar as condições com os dois fatores fixados pela matriz da § 4.1. Identificar a execução de uma condição individual e o lote de comparação A–D. **Prioridade.** Crítica. **Origem e razão.** O § 5.1, V §§ 4.2 e 5.2 e M §§ 4.5.2–4.5.7 definem o contraste controlado. **Dependências.** RF03 e configuração válida no RF05 antes do disparo.

**AC-RF04.** Conferir a apresentação e o registro dos fatores de A (0,0), B (1,0), C (0,1) e D (1,1). Rejeitar uma configuração carregada que associe a condição a fatores incompatíveis. Com parâmetros controlados, confrontar os escores de A–D com a função de M § 4.5.6, incluindo histórico vazio, ID novo e menções distintas por tipo. Identificar uma seleção parcial e impedir que ela seja apresentada como lote fatorial concluído.

### RF05 — Registrar hiperparâmetros, sementes e orçamento

**Declaração.** Registrar sementes, valores iniciais, espaço e orçamento de busca, dimensão comum, otimizador, taxa de aprendizado, regularização, lote e critérios de épocas/parada. Registrar valores selecionados, épocas por condição e semente, recursos e número de parâmetros treináveis. Fixar os controles comuns antes do teste e permitir valores selecionados de modo compatível com o protocolo de validação. **Prioridade.** Crítica. **Origem e razão.** O § 5.1, V §§ 4.2 e 8 P1 e M §§ 4.5.7 e 4.7.1 exigem comparabilidade e reconstrução das decisões. **Dependências.** RF04 para os fatores, piloto para faixas e valores definitivos, e RF07 para persistência.

**AC-RF05.** Salvar e reabrir uma configuração e conferir parâmetros, sementes e orçamento. Recusar disparo com semente ausente, valor fora das regras de configuração ou dimensão incompatível com o protocolo comum. Demonstrar que a escolha de hiperparâmetros e épocas referencia o resultado de validação interna por condição e semente, fica registrada antes do teste e permanece recuperável após alterações em uma configuração posterior.

### RF06 — Iniciar e acompanhar a execução

**Declaração.** Iniciar o processamento com entradas válidas, registrar a transição de estados por etapa, condição e semente, mostrar mensagens de andamento e falha e associar checkpoints aos seus estágios. Executar treino inicial, validação e reajuste na ordem definida. **Prioridade.** Crítica. **Origem e razão.** O § 5.1, V §§ 5.2–5.4 e M §§ 4.5.7 e 4.7.1 definem a trilha do processamento. **Dependências.** RF02–RF05, RF07 e RNF04.

**AC-RF06.** Disparar um lote piloto válido e observar ID, etapas, estados e mensagens em T03. Conferir que, por semente e etapa de ajuste, A–D usam o mesmo conjunto de pares, fixo nas épocas, com modelos independentes. Em ensaio sem dados do teste oficial, verificar que o reajuste reinicia com as escolhas registradas. Provocar uma falha durante o processamento e conferir etapa, condição, semente e diagnóstico, preservando estado e checkpoints válidos e sem publicar a saída parcial como concluída.

### RF07 — Persistir e recuperar histórico e artefatos

**Declaração.** Registrar experimentos, lotes, execuções e tentativas com IDs únicos e vínculos aos registros da § 7. Permitir a consulta dos estados, configurações e artefatos, inclusive depois de encerrar e reabrir a interface. **Prioridade.** Crítica. **Origem e razão.** O § 5.1, V § 5.1 e M § 4.7.1 exigem histórico reproduzível. **Dependências.** RF05–RF06, RNF01 e RNF03.

**AC-RF07.** Gerar duas tentativas com a mesma configuração, incluindo uma com falha. Reabrir o histórico e recuperar IDs distintos, estados, logs e referências corretas à configuração, aos modelos e aos resultados disponíveis. Simular interrupção durante uma gravação e verificar que um arquivo incompleto não aparece como artefato validado e que o histórico anterior pode ser lido.

### RF08 — Gerar rankings nas listas completas do teste

**Declaração.** Pontuar, com o modelo reajustado e congelado, todos os candidatos registrados do teste e ordenar por escore, com desempate determinístico por ID, independente de clique e posição original. Usar metadados e históricos admitidos, mantendo candidatos já presentes no histórico, com ID novo ou sem menções válidas. Entregar os rankings à etapa de cálculo de métricas. **Prioridade.** Crítica. **Origem e razão.** O § 5.1, V § 4.1 e M §§ 4.3.2–4.3.3 e 4.6.1 fixam a tarefa e o isolamento do teste. **Dependências.** RF03, RF06, RNF02.

**AC-RF08.** Com massa de teste controlada e modelo congelado, comparar as listas fonte e ranqueadas por chave e verificar presença de todos os candidatos, sem amostragem na avaliação. Alterar apenas rótulos e a ordem original em um caso de empate e verificar que escores e posições permanecem iguais. Demonstrar bloqueio da avaliação final se o modelo não estiver reajustado ou a configuração estiver descongelada.

### RF09 — Calcular NDCG@10 e Recall@10

**Declaração.** Calcular NDCG@10 principal e Recall@10 complementar por impressão com relevância binária, usando até dez posições e o ideal da mesma lista. Formar o conjunto comum Q com impressões com candidatos e pelo menos um clique, registrar exclusões e agregar por média aritmética das impressões de Q. **Prioridade.** Crítica. **Origem e razão.** O § 5.1 e M § 4.6.2, equações 4.11–4.15, fixam fórmulas e denominador. **Dependências.** RF08 e armazenamento de rankings e rótulos separados antes do cálculo.

**AC-RF09.** Conferir com cálculo manual a NDCG@10 e a Recall@10 em entradas de verificação com menos de dez candidatos, mais de dez candidatos, múltiplos cliques, ausência de candidatos ou ausência de clique. Confirmar o mesmo conjunto avaliável em A–D, motivo da exclusão e média por impressão. Se Q estiver vazio, registrar métricas indisponíveis com justificativa, sem substituir por zero.

### RF10 — Comparar A–D e estimar incerteza

**Declaração.** Parear os resultados pela mesma métrica, semente e chave de impressão em A–D no mesmo protocolo, mantendo as mesmas listas, rótulos, Q e regras. Produzir contrastes simples B−A, D−C, C−A e D−B. Produzir o efeito médio da hora `((B−A)+(D−C))/2`, o efeito médio da semântica `((C−A)+(D−B))/2` e a interação `D−C−B+A`. Estimar IC percentílico de 95% para métricas e contrastes com bootstrap pareado por agrupamento de usuário, inicialmente com 1.000 reamostragens com reposição e semente registrada. Preservar a multiplicidade de usuários sorteados e recalcular médias por impressão em cada reamostragem. Apresentar resultados por semente. **Prioridade.** Crítica. **Origem e razão.** O § 5.1, V §§ 4.1 e 5.2 e M § 4.6.3, equações 4.16–4.18, definem a análise. **Dependências.** RF07–RF09; quatro condições comparáveis e dados de agrupamento disponíveis.

**AC-RF10.** Verificar os sete contrastes com dados de referência e conferir uma sequência controlada de reamostragens com usuários de tamanhos diferentes e repetição de agrupamento. Repetir a análise com mesma entrada e mesma semente para conferir os intervalos. Retirar uma condição ou alterar a lista ou a população de uma execução e verificar que a comparação é bloqueada com causa identificável. Se forem adotados testes de hipóteses para múltiplos contrastes, verificar a correção definida no plano científico, conforme M § 4.6.3 e D07.

### RF11 — Consultar e visualizar resultados e rankings

**Declaração.** Exibir tabelas e gráficos com a origem do resultado, condição, semente e tamanho de Q. Dar destaque à NDCG@10, apresentar a Recall@10 como complementar e mostrar contrastes e intervalos quando a comparação estiver concluída. Permitir a inspeção de rankings por impressão no âmbito de T04, com posições lado a lado quando A–D estiverem disponíveis. **Prioridade.** Alta. **Origem e razão.** O §§ 5.1 e 6, V §§ 5.2 e 5.4, M § 4.7.1 e P ligam o registro ao uso pelo pesquisador. **Dependências.** RF07–RF10 conforme a vista consultada.

**AC-RF11.** Abrir uma execução concluída pelo histórico, verificar IDs, denominador e valores de duas métricas nos registros de origem e localizar uma impressão pela chave composta. Conferir posições dos mesmos candidatos e a distinção entre posição e clique, quando a indicação de clique estiver visível na consulta local de avaliação. Em lote incompleto, exibir estados ou resultados parciais identificados, sem apresentar contrastes finais.

### RF12 — Exportar parâmetros, métricas e relatórios

**Declaração.** Exportar artefatos reabríveis com configuração, métricas disponíveis e relatório, vinculados ao ID da execução ou do lote, ao protocolo, à semente e ao estado da avaliação. Incluir contrastes e intervalos quando finalizados e aplicar as restrições de RNF08. **Prioridade.** Alta. **Origem e razão.** O § 5.1, V §§ 5.2 e 5.4 e M §§ 4.7.1–4.7.2 sustentam documentação e reprodução. **Dependências.** RF07, RF09, RF10 quando houver comparação, RNF08 e destino local gravável.

**AC-RF12.** Exportar execução avaliada e lote concluído, reabrir o pacote com leitor compatível e confrontar IDs, parâmetros, métricas, denominadores e disponibilidade dos contrastes com os registros fonte. Testar destino sem permissão e confirmar diagnóstico sem indicação de sucesso ou sobrescrita de um pacote anterior. Os formatos propostos estão em D04.

## 9. Requisitos não funcionais

### RNF01 — Reprodutibilidade

**Declaração.** Tornar reconstituível cada execução por configuração congelada, partições e insumos identificados, sementes, regras de preparação e empates, versão do código e ambiente, dispositivo, parâmetros e artefatos do modelo. **Prioridade.** Crítica. **Origem e razão.** O § 5.2, V §§ 5.1 e 6 e M §§ 4.7.1 e 4.8.2. **Dependências.** RF03, RF05–RF07, RF12.

**AC-RNF01.** Em outro diretório, reconstruir uma execução piloto com os insumos autorizados e o manifesto, comparando partições, pares, configurações e saídas com as originais. Documentar o ambiente, o nível de concordância e eventuais diferenças numéricas. Definir e medir a tolerância no piloto, conforme D06.

### RNF02 — Integridade metodológica

**Declaração.** Isolar as interfaces de dados de treino, validação, pontuação e cálculo de métricas do teste, limitando o ajuste de parâmetros e transformações ao período autorizado. Proteger a escolha dos parâmetros contra consulta aos resultados de teste. **Prioridade.** Crítica. **Origem e razão.** O §§ 3 e 5.2, V §§ 4.1 e 6 e M §§ 4.3.2 e 4.6.1. **Dependências.** RF03, RF05, RF06 e RF08.

**AC-RNF02.** Rastrear a origem de dados e transformações em cada etapa. Injetar rótulos de teste e registros fora da janela em testes de integração e verificar rejeição nos caminhos de ajuste ou seleção. Verificar que a interface de pontuação recebe candidatos sem rótulo e que as escolhas estavam congeladas antes da abertura do teste final.

### RNF03 — Rastreabilidade de ponta a ponta

**Declaração.** Associar dados, configuração, versão do protocolo, eventos, escolhas, rankings, métricas, comparações e exportações aos identificadores corretos, com histórico de mudanças de estado e tentativas. **Prioridade.** Crítica. **Origem e razão.** O § 5.2, V §§ 5.1 e 8 P0 e M § 4.7.1. **Dependências.** RF03 e RF05–RF12.

**AC-RNF03.** Selecionar uma métrica e um contraste exportados e seguir a trilha até a configuração, cada execução, partições, semente e respectivos eventos. Verificar que uma nova tentativa referencia a anterior, sem reutilizar ID ou sobrescrever o histórico.

### RNF04 — Robustez e diagnóstico

**Declaração.** Tratar entradas inválidas, falta de memória, interrupção e falhas de escrita com estado durável, mensagens acionáveis e preservação de evidências válidas. **Prioridade.** Crítica. **Origem e razão.** O § 5.2, V §§ 5.1 e 6 e M § 4.8.2. **Dependências.** RF02, RF06–RF07 e RF12.

**AC-RNF04.** Executar ensaios de arquivo ilegível, memória insuficiente, interrupção e falha de escrita. Conferir que o pesquisador consegue identificar a etapa, origem do problema e ação possível. Reabrir o histórico e verificar a coerência de estado e artefatos antes e depois de uma nova tentativa.

### RNF05 — Viabilidade computacional

**Declaração.** Permitir piloto local nas quatro condições, registrar dispositivo, recursos e custo observados e prever ajuste de lote ou execução em CPU com critérios comparáveis e documentados. **Prioridade.** Alta. **Origem e razão.** O §§ 3 e 5.2, V §§ 4.2 e 6 e M §§ 4.7.1 e 4.8.2. **Dependências.** RF05–RF06, ambiente disponível e piloto.

**AC-RNF05.** No piloto autorizado, registrar as versões de Python, TensorFlow e Keras, o dispositivo efetivamente utilizado, o tempo por etapa, o pico de RAM e de VRAM quando aplicável, o armazenamento, o lote e o número de parâmetros por condição. Ensaiar alternativa em CPU no recorte piloto caso a GPU limite o fluxo e registrar efeito sobre tempos, recursos e comparabilidade. Fixar metas ou limites operacionais depois das medições previstas em D06.

### RNF06 — Usabilidade do fluxo local

**Declaração.** Organizar a navegação pelas operações de histórico, configuração, acompanhamento e resultados, com rótulos de estados, erros e dados ilustrativos. Permitir ao pesquisador identificar a execução em que está e a ação disponível. **Prioridade.** Alta. **Origem e razão.** O §§ 5.2 e 6, V § 5.4 e P. **Dependências.** RF01–RF12 nos fluxos visíveis e decisão D01.

**AC-RNF06.** Em ensaio de uso, pedir ao pesquisador que localize uma execução, identifique o estado, configure um lote, interprete uma falha, reencontre o resultado e o exporte. Registrar onde o pesquisador se perde, revisar o fluxo e verificar a distinção explícita entre valores ilustrativos, parciais e concluídos. Nenhum estado dependerá apenas de cor para ser compreendido.

### RNF07 — Manutenibilidade e separação de responsabilidades

**Declaração.** Manter a lógica experimental nos módulos da § 6, com contratos explícitos para chamar o motor e consultar seus estados e resultados. **Prioridade.** Alta. **Origem e razão.** O §§ 4 e 5.2, V §§ 5.1 e 5.3 e M §§ 4.7.1 e 4.8.2. **Dependências.** arquitetura lógica e decisões D02–D04.

**AC-RNF07.** Inspecionar as dependências e executar preparação, treino piloto e avaliação controlada por meio do motor sem iniciar a interface gráfica. Conferir que interface e exportação consomem saídas do motor, e que a leitura de rótulos de teste está no caminho de avaliação e métricas autorizado.

### RNF08 — Governança dos dados do MIND-small

**Declaração.** Usar os registros localmente para a pesquisa acadêmica conforme os termos de utilização do MIND-small. Controlar o conteúdo dos pacotes de resultados e qualquer compartilhamento de artefatos derivados. **Prioridade.** Crítica. **Origem e razão.** O §§ 3 e 5.2, M § 4.7.2 e MS. **Dependências.** RF01, RF07, RF12 e confirmação do conteúdo autorizado antes de compartilhar.

**AC-RNF08.** Inspecionar o conteúdo de um pacote de exportação e confirmar a presença de parâmetros, identificação da base e resultados autorizados. Verificar que os ZIPs, TSVs, textos originais, históricos e identificadores de usuário dos registros brutos ficam fora do pacote padrão. A consulta detalhada permanece local. Antes de disponibilizar artefatos derivados por impressão, documentar sua finalidade, conteúdo e condições de compartilhamento.

## 10. Rastreabilidade para a modelagem

| Caso de uso | Operação esperada | Tela prevista |
| --- | --- | --- |
| UC01 — Preparar conjunto de dados | Indicar, validar e particionar. | T02 — configuração do dataset, condições e parâmetros. |
| UC02 — Configurar experimento | Revisar A–D, sementes, hiperparâmetros e comparabilidade. | T02 |
| UC03 — Treinar modelo | Disparar, acompanhar treino, validação e reajuste, consultar falhas e artefatos. | T03 — acompanhamento. T01 — histórico. |
| UC04 — Avaliar modelo | Parear modelo congelado com o teste, ranquear e calcular métricas. | T03 para estado. T04 — resultados para consulta. |
| UC05 — Comparar configurações | Parear avaliações, calcular e apresentar contrastes e incerteza. | T04 |
| UC06 — Consultar/exportar resultados | Recuperar histórico, resultados e rankings, e exportar evidências. | T01 e T04 |

T01 é o painel e histórico, T02 a configuração, T03 a execução e T04 os resultados. Operação interna indica que a evidência é gerada pelo motor ou pela análise, com a tela listada apenas quando ela expõe estado ou saída. Os critérios AC das §§ 8–9 dão o procedimento de verificação.

| ID | Operação ou controle | UC | Tela ou operação interna | Evidência de aceite |
| --- | --- | --- | --- | --- |
| RF01 | Indicar origens | UC01 | T02 | AC-RF01, referências por origem. |
| RF02 | Validar campos e integridade | UC01 | T02 e validação interna | AC-RF02, diagnóstico, contagens e bloqueio. |
| RF03 | Aplicar partições | UC01 | Interna, resumo em T02 | AC-RF03, manifesto temporal e conservação de históricos e listas. |
| RF04 | Conferir fatores A–D | UC02 | T02 | AC-RF04, matriz e seleção validada. |
| RF05 | Fixar controles e registrar escolhas | UC02, UC03 | T02, registro interno de seleção | AC-RF05, configuração e registro de escolhas anteriores ao teste. |
| RF06 | Disparar, processar e monitorar | UC03 | T03 | AC-RF06, estados, pares, log e checkpoint. |
| RF07 | Registrar e recuperar | UC03, UC06 | T01, T03 e T04 | AC-RF07, histórico reaberto e referências por tentativa. |
| RF08 | Ordenar candidatos completos | UC04 | Interna, estado em T03 | AC-RF08, ranking integral e teste de isolamento dos rótulos. |
| RF09 | Calcular métricas e população | UC04 | Interna, saída em T04 | AC-RF09, conferência manual e denominador comum. |
| RF10 | Calcular contrastes e intervalos | UC05 | Interna, saída em T04 | AC-RF10, conferência de pareamento, contrastes e reamostragem. |
| RF11 | Visualizar métricas e posições | UC05, UC06 | T04, entrada por T01 | AC-RF11, tabelas, gráficos e consulta por impressão. |
| RF12 | Exportar evidências | UC06 | T04 | AC-RF12, pacote reaberto e conferido. |
| RNF01 | Reconstituir execução | UC02, UC03, UC04, UC06 | Interna, registros consultáveis em T01 e T04 | AC-RNF01, reprodução piloto e manifesto. |
| RNF02 | Controlar cortes e acesso ao teste | UC01, UC03, UC04 | Interna | AC-RNF02, auditoria de dados por etapa e teste de acesso indevido. |
| RNF03 | Rastrear dados a exportação | UC01–UC06 | T01–T04 e registros internos | AC-RNF03, trilha reconstruída até os insumos. |
| RNF04 | Diagnosticar falhas e preservar estado | UC01, UC03, UC04, UC06 | T02, T03 e T04 | AC-RNF04, registros de falhas provocadas e recuperação. |
| RNF05 | Medir recursos no piloto | UC03, UC04 | Interna, resumo de execução em T03 | AC-RNF05, medições por condição e dispositivo. |
| RNF06 | Completar o fluxo local | UC01–UC06 | T01–T04 | AC-RNF06, registro de ensaio com o pesquisador. |
| RNF07 | Verificar módulos independentes | UC01, UC03, UC04, UC05, UC06 | Interna | AC-RNF07, revisão de dependências e motor executado isoladamente. |
| RNF08 | Controlar uso e exportação dos dados | UC01, UC06 | T02, T04 e controle interno | AC-RNF08, inspeção do pacote e registro das condições. |

## 11. Correspondência com o parecer V6 e TalentHire

| Exigência ou referência | Evidência nesta proposta | Encaminhamento |
| --- | --- | --- |
| V §§ 3, 5.1 e 8 P0, definição do sistema | §§ 3–9, com operador, fronteira, arquitetura, dados e requisitos verificáveis. | Base do capítulo de Análise e Projeto, pendente de revisão e integração. |
| V §§ 5.2–5.4 e 8 P0, coerência dos artefatos | §§ 5–7 e 10 vinculam operações, módulos, UC e telas. | Casos de uso, diagramas e mockups pertencem às etapas dos Workers 02–05. |
| V §§ 6 e 8 P0, mitigação e rastreabilidade | RF03, RF05–RF08 e RNF01–RNF05 registram controles e evidências iniciais. | Matriz operacional e rastreabilidade consolidada pertencem ao Worker 06. |
| V §§ 4, 8 P1 e 9, preparação do TCC II | §§ 4–5 e 12–13 ligam o protocolo a marcos operacionais e a decisões do piloto. | Validar pendências científicas expressas em D06–D07. O capítulo, as fontes dos demais artefatos e as versões finais da monografia integram a entrega coordenada. |
| T §§ 3.1–3.4 e Apêndice A | O encadeamento visão → arquitetura → requisitos → rastreabilidade orienta a estrutura. | Os Workers seguintes podem usar o padrão de amarrar fluxos e exceções a requisitos e telas, conforme o domínio do SERN. |

## 12. Impactos propostos no TCC I e no planejamento do TCC II

| Localização atual em M | Ajuste a validar e evidência esperada |
| --- | --- |
| § 1.3.2 e Quadro 1, pp. 9–10 | Acrescentar remissão à especificação do instrumento, requisitos e evidências de implementação, preservando a redação dos objetivos científicos. |
| Sumário e estrutura em `main.tex` | Incluir capítulo próprio de **Análise e Projeto do Sistema Experimental**, com esta especificação como base e espaço para os demais artefatos. Atualizar numeração, referências cruzadas, legendas e apêndices após a integração. |
| § 4.7.1, pp. 55–56 | Indicar Python com TensorFlow e Keras para a definição, o treinamento e a avaliação dos modelos neurais. Explicitar a operação do motor por linha de comando e pelo painel local, preferencialmente em Streamlit. Remeter à arquitetura e aos registros e manter as remissões às regras de § 4.3.2, § 4.5.7 e § 4.6. |
| § 4.8.2, pp. 59–60 | Rever a frase da p. 60 que exclui expressamente a implementação de interface gráfica. Descrever a camada local prevista para o pesquisador, o registro das versões de Python, TensorFlow e Keras e a verificação do ambiente em GPU/CPU. Validar a redação na integração indicada em D01. |
| § 4.8.1, Quadro 11, pp. 58–59 | Em M1–M2, definir contrato de configuração, estados e saídas durante o desenvolvimento do motor. Em M3–M4, integrar e testar o fluxo do painel com entradas de treino e validação, após a verificação do contrato no piloto. Manter a sequência de validação, reajuste e teste final. Em M4–M5, documentar ambiente, versões, saídas e operação. Datas e encaixes sujeitos ao calendário e ao piloto. |
| Cap. 5, p. 61, e cap. 6, pp. 62–63 | Distinguir a entrega planejada de software das evidências empíricas a obter no TCC II. Alinhar a ordem de apresentação das métricas com § 4.6.2 e referenciar o capítulo de projeto. |

## 13. Decisões registradas e propostas em aberto

| ID | Proposta ou alternativas | Motivo e impacto | Decisão e evidência esperada |
| --- | --- | --- | --- |
| D01 | Representar o painel local nas telas T01–T04 do projeto, com Streamlit como preferência, e conservar a linha de comando como entrada prevista do motor. | A preferência por Streamlit vem da definição U. O painel atende à operação pedida por V § 5.4 e exige conciliação com a redação vigente da p. 60 de M. | A representação do painel orienta a modelagem do TCC I. Validar a inclusão na monografia e o mínimo funcional antes da integração editorial. No TCC II, verificar disparo, atualização de estado, reabertura e leitura de resultados por meio do contrato com o motor. |
| D02 | Integrar o painel a um processo local e seus registros, ou usar chamada interna por contrato equivalente. | Isola a interface das regras de treino e evita que seu ciclo de execução modifique o experimento. Afeta orquestração, recuperação e RNF07. | Estudante avalia integração, persistência de estado e diagnóstico de interrupção. |
| D03 | Usar Python com TensorFlow e Keras para definir, treinar e avaliar os modelos neurais. | Tecnologia definida pelo estudante em U para implementar a formulação de M. Afeta ambiente, reprodutibilidade e uso de GPU/CPU. | No TCC II, verificar a compatibilidade do ambiente e executar o piloto nas quatro condições antes de registrar e fixar as versões usadas no experimento. |
| D04 | Avaliar manifesto local em JSON, tabelas em CSV e relatório em Markdown. Avaliar armazenamento local organizado por execução ou catálogo local se a consulta justificar. Priorizar a leitura de pastas descompactadas. Aceite de ZIP direto pode ser adicionado se a integração justificar. | Fixa o contrato de RF01, RF07 e RF12 e o limite do pacote compartilhável. | Estudante valida reabertura, portabilidade, tamanho e exclusão dos conteúdos brutos. A coordenação valida o conteúdo divulgado. |
| D05 | Escolher entre reiniciar uma etapa com nova tentativa ou retomar a partir de checkpoint compatível. | Evita misturar resultados e permite diagnosticar falhas sem prometer retomada automática. | Estudante define política de retomada e identifica em ensaio o que constitui compatibilidade de parâmetros, partição e código. |
| D06 | Definir controles do piloto, lista de sementes, faixa e orçamento de busca, tolerância de reprodução e limites operacionais. Fixar uma ordem determinística de IDs para desempates e documentar o encaminhamento de entradas de treino sem um par positivo-negativo possível, caso apareçam. | V §§ 4.2 e 8 P1 pedem condições iniciais e medição de custo. M remete escolhas operacionais ao piloto e à validação interna. | Estudante registra controles antes da busca, mede custo por condição e valida com o orientador as escolhas operacionais. Teste final reservado. |
| D07 | Confirmar a formulação explícita da hipótese nula específica da interação e a opção por testes formais e correção quando houver múltiplos contrastes. Comparador externo por popularidade é opção citada pelo orientador. | V § 4 pede explicitação da hipótese nula e justificação da baseline. M mantém H2 separada e prevê correção se houver testes múltiplos. | Estudante e orientador fecham a redação científica. O comparador, se aprovado, fica fora do 2 × 2. A proposta atual aplica o contraste e os intervalos de M, sem alterar hipóteses ou métricas. |
| D08 | Adotar T01–T04 na modelagem. A inspeção de rankings é uma vista de T04 e o histórico fica em T01. | P tem cinco cenas e usa RF01–RF05 com significados próprios. O Apêndice e as legendas precisam convergir com os IDs desta ordem. | Coordenação e Worker 05 revisam a composição e o número final de mockups. A revisão de IDs usa a equivalência abaixo. |

**Correspondência com a numeração anterior de P**

| ID em P | Capacidade no material anterior | Referência nesta proposta |
| --- | --- | --- |
| RF01 | Consultar protocolo | RF03–RF05, T02. |
| RF02 | Configurar lote | RF04–RF05, T02. |
| RF03 | Executar e registrar | RF06–RF07, T01 e T03. |
| RF04 | Comparar resultados | RF09–RF11, T04. |
| RF05 | Consultar ranking por impressão | RF11, com rankings de RF08, em T04. |
