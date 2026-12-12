# SERN — Especificação dos casos de uso

**Versão da modelagem** — v0.1, 10 de dezembro de 2026. **Base oficial** — especificação do Worker 01 v0.2, §§ 4–10 e decisões D01–D08. Este documento descreve o comportamento projetado para o SERN no TCC I. [Especificação de software e requisitos](../requisitos/SERN_especificacao_software_requisitos_v02.md)

## 1. Fronteira e decisões UML

O **Pesquisador** opera o SERN, ferramenta local para conduzir e consultar o experimento. As elipses representam os seis casos de uso da § 10 da v0.2. As associações representam a participação do Pesquisador, inclusive ao acompanhar a avaliação e consultar a comparação. Os gatilhos e a ordem das etapas são descritos nos fluxos. Por isso, o diagrama usa associações simples e dispensa relações `«include»` e `«extend»`. Particionamento, pontuação, cálculo de métricas e reamostragem são ações internas dos fluxos em que ocorrem.

O pesquisador indica os dados, configura e inicia a execução. O modo piloto usa treino e validação. Na execução final, o motor encadeia a avaliação após o reajuste válido e calcula a comparação quando há avaliações A–D compatíveis por semente. O pesquisador acompanha essas etapas e solicita a exportação. O núcleo neural usa Python com TensorFlow/Keras. As telas **T01 — Painel e histórico**, **T02 — Configuração**, **T03 — Execução** e **T04 — Resultados** representam o painel local previsto. Streamlit é a preferência tecnológica registrada para o painel. [Base oficial, §§ 4–6, 10 e 13](../requisitos/SERN_especificacao_software_requisitos_v02.md)

[Fonte PlantUML](../../workers/worker2/resultados/SERN_casos_de_uso_v01.puml) · [Diagrama SVG](../../workers/worker2/resultados/SERN_casos_de_uso_v01.svg)

## 2. Casos de uso

### UC01 — Preparar conjunto de dados

**Objetivo.** Validar as origens do MIND-small e obter partições rastreáveis. **Ator.** Pesquisador. **Gatilho.** Indica as duas pastas de origem em T02. **Pré-condição.** Dispõe de acesso local de leitura às distribuições.

**Entradas e validações.** Cada origem `train` ou `dev` fornece `behaviors.tsv` e `news.tsv`. O motor verifica presença, legibilidade, estrutura, campos obrigatórios, horários, chaves, rótulos binários, JSON de menções e referências aos metadados. A chave da impressão combina origem e ID original. O mesmo ID em origens distintas, históricos vazios e anotações vazias são válidos.

**Fluxo principal**

1. **Pesquisador** — Indica em T02 as pastas correspondentes a `train` e `dev`.
2. **SERN** — Identifica os dois arquivos por origem, registra as referências e valida estrutura, chaves, horários, menções e vínculos às notícias.
3. **SERN** — Prepara o treino inicial de 09–13/11/2019, a validação interna de 14/11 e o reajuste de 09–14/11, todos de `train`, e reserva o teste de 15/11 da origem `dev`.
4. **SERN** — Preserva o histórico fornecido, suas repetições e as listas de candidatos, segrega os rótulos do teste e registra regras, contagens e identificação dos insumos no manifesto.
5. **Pesquisador** — Confere o resumo e o diagnóstico em T02. Com a preparação válida, segue para UC02.

**Fluxos alternativos e de exceção**

- **UC01-A1, passo 2.** Origem distinta com ID coincidente, histórico vazio ou anotações vazias. O SERN conserva o registro conforme o protocolo e continua no passo 3 após concluir a validação.
- **UC01-E1, passos 2–3.** Origem ausente, TSV ilegível, campo truncado, data inválida ou incompatível, chave duplicada na origem, menções malformadas ou notícia inexistente. O SERN indica origem, arquivo e linha ou chave quando identificáveis e bloqueia a preparação. O pesquisador corrige a entrada e retorna ao passo 1.
- **UC01-E2, passo 4.** Falha ao gravar o manifesto ou a saída da preparação. O SERN indica a etapa e a falha, preserva os artefatos válidos anteriores e encerra a tentativa. Uma nova preparação começa no passo 1.

**Pós-condições.** Sucesso — partições identificadas, manifesto e resumo disponíveis. Falha — diagnóstico disponível e novo conjunto impedido de avançar.

**Telas e requisitos.** T02. RF01–RF03 e RNF02, RNF03, RNF04, RNF06, RNF07, RNF08.

**Aceite de referência.** AC-RF01 confere as duas origens e seus arquivos. AC-RF02 cobre entradas válidas e diagnósticos com bloqueio. AC-RF03 confere os cortes de data, as chaves e a preservação das listas e históricos. Na cópia inspecionada pelo Worker 01, as contagens de referência são 126.695 no treino inicial, 30.270 na validação, 156.965 no reajuste e 73.152 no teste bruto. A população avaliável é definida em UC04.

### UC02 — Configurar experimento

**Objetivo.** Registrar uma configuração válida e reproduzível para execução individual ou para o lote A–D. **Ator.** Pesquisador. **Gatilho.** Abre a configuração em T02 após preparar os dados. **Pré-condição.** Manifesto válido de UC01.

**Entradas e validações.** Referência ao manifesto, modo da execução, condições, sementes, dimensão comum, hiperparâmetros, orçamento, busca e regras de épocas/parada. O histórico está presente nas quatro condições. A usa o histórico, B acrescenta a hora da impressão, C acrescenta menções notícia–entidade tipadas por título ou resumo e D combina hora e menções.

**Fluxo principal**

1. **Pesquisador** — Abre a configuração associada às partições preparadas.
2. **SERN** — Apresenta os períodos, o protocolo e a matriz de fatores de A–D.
3. **Pesquisador** — Define condições, modo, sementes e controles de busca e execução.
4. **SERN** — Valida a matriz de fatores, parâmetros, sementes, dimensão e controles comuns. Identifica se a seleção caracteriza um lote fatorial completo.
5. **Pesquisador** — Confirma a configuração.
6. **SERN** — Registra a configuração com identificador e vínculo aos dados e ao protocolo. A execução referencia esse registro. Os valores e as épocas selecionados na validação passam pelo congelamento de UC03 antes do teste.

**Fluxos alternativos e de exceção**

- **UC02-A1, passos 3–4.** Seleção parcial compatível com o protocolo de execução. O SERN identifica as condições escolhidas e o caráter não fatorial da seleção. Continua no passo 5.
- **UC02-A2, passo 1.** O pesquisador parte de uma configuração registrada e altera parâmetros. O SERN conserva a configuração original e registra a nova ao concluir o passo 6.
- **UC02-E1, passo 4.** Fatores incompatíveis com A–D, semente ausente, dimensão incompatível ou parâmetro inválido. O SERN aponta os campos a corrigir e impede o disparo. Retorna ao passo 3.
- **UC02-E2, passo 6.** Falha de persistência. O SERN indica o problema e encerra sem disponibilizar a nova configuração para execução. Uma nova tentativa começa no passo 1.

**Pós-condições.** Sucesso — configuração identificada, recuperável e apta ao disparo. Falha — configuração inválida ou incompleta fica indisponível para execução e os registros anteriores permanecem recuperáveis.

**Telas e requisitos.** T02. RF04, RF05 e RNF01, RNF03, RNF06.

**Aceite de referência.** AC-RF04 confere fatores e rejeição de associações incompatíveis, identifica seleções parciais e prevê conferência dos escores controlados em A–D com as regras do modelo. AC-RF05 confere a reabertura da configuração, bloqueia parâmetros inválidos e exige rastrear na validação as escolhas congeladas em UC03.

### UC03 — Treinar modelo

**Objetivo.** Iniciar e acompanhar o treino, a validação e, na execução final, o reajuste, com identificação e histórico por tentativa. **Ator.** Pesquisador. **Gatilho.** Inicia em T03 a execução de uma configuração registrada. **Pré-condições.** Partições válidas, configuração de UC02 e ambiente local disponível.

**Entradas e validações.** Identificadores da configuração e das partições, modo, condição, semente e controles registrados. Cada ajuste usa a janela autorizada e pares de um positivo com um negativo exposto sem clique na mesma impressão. Modelos têm pesos independentes. Por etapa e semente, os pares são compartilhados entre as condições correspondentes e ficam fixos durante as épocas.

**Fluxo principal — execução final**

1. **Pesquisador** — Seleciona a configuração registrada e inicia a execução em T03.
2. **SERN** — Confere entradas e modo, identifica lote e tentativas e publica os estados iniciais em T03.
3. **SERN** — Treina os modelos em Python com TensorFlow/Keras na partição de 09–13/11. Registra estados, horários, dispositivo, artefatos e mensagens por etapa, condição e semente.
4. **SERN** — Valida nas listas completas de 14/11. Seleciona hiperparâmetros e épocas pela NDCG@10 segundo o protocolo de validação e registra as escolhas congeladas por condição e semente.
5. **SERN** — Regenera os pares para 09–14/11 e reinicia o treino para reajuste com as escolhas congeladas. Persiste o modelo reajustado e congelado e seu vínculo com a tentativa. O motor encadeia UC04 após o reajuste válido.
6. **Pesquisador** — Acompanha estados e mensagens em T03 ao longo da execução e recupera os registros pelo histórico em T01.

**Fluxos alternativos e de exceção**

- **UC03-A1, passo 4.** Modo piloto. O SERN registra os resultados de treino e validação e encerra o processamento piloto. O pesquisador consulta os registros no passo 6. O teste final permanece reservado.
- **UC03-A2, após UC03-E2 ou UC03-E3.** O pesquisador inicia nova tentativa com entradas válidas. O SERN registra ID distinto e vínculo com a tentativa anterior, retornando ao passo 2. Uma alteração de controles, como o lote de processamento, passa por UC02. O uso de checkpoint para retomada depende de compatibilidade e da política D05.
- **UC03-E1, passo 2.** Dados ou configuração inválidos ou indisponíveis. O SERN bloqueia o disparo, informa a origem do problema e encerra a solicitação. Depois da correção em UC01 ou UC02, o pesquisador retorna ao passo 1.
- **UC03-E2, passos 3–5.** Memória insuficiente ou falha de processamento. O SERN registra estado **Falhou**, etapa, condição, semente e diagnóstico, preserva os checkpoints válidos e encerra a tentativa afetada. O pesquisador pode seguir UC03-A2 após corrigir a causa, conforme os controles de comparabilidade.
- **UC03-E3, passos 3–5.** Interrupção ou falha de escrita. O SERN registra estado **Interrompida** ou **Falhou** conforme o evento detectado, mantém os últimos artefatos válidos e encerra a tentativa. O pesquisador consulta o diagnóstico em T03 ou T01.

**Pós-condições.** Sucesso — escolhas e artefatos registrados. No fluxo final, há modelo reajustado e congelado elegível para UC04. No piloto, há registros de treino e validação. Falha — a tentativa permanece identificada com seu diagnóstico e sem artefato incompleto publicado como concluído.

**Telas e requisitos.** T03 e T01. RF05–RF07 e RNF01–RNF07.

**Aceite de referência.** AC-RF05 exige que as escolhas possam ser rastreadas à validação. AC-RF06 confere disparo, progresso, pares, independência dos modelos, reajuste e diagnóstico de falha. AC-RF07 confere reabertura do histórico, IDs distintos e preservação de versões válidas.

### UC04 — Avaliar modelo

**Objetivo.** Acompanhar a avaliação final e obter rankings e métricas vinculados ao modelo reajustado. **Ator.** Pesquisador. **Gatilho.** Após solicitar a execução final em T03, o pesquisador acompanha a etapa de avaliação que o motor encadeia ao reajuste. **Pré-condições.** Modelo reajustado e congelado, configuração congelada e partição de teste válida.

**Entradas e validações.** Identidade do modelo e da execução, teste de `dev` de 15/11/2019, histórico registrado, candidatos e metadados permitidos para a condição. Os rótulos seguem uma entrada segregada da rotina de métricas. Histórico vazio recebe vetor nulo. ID de notícia não visto recebe identidade e viés neutros. As menções válidas de C/D podem contribuir com representação semântica nas condições previstas.

**Fluxo principal**

1. **SERN** — Após UC03, verifica o vínculo do modelo reajustado e congelado às escolhas e prepara as entradas de pontuação sem rótulos do teste.
2. **Pesquisador** — Acompanha estado e andamento da avaliação em T03.
3. **SERN** — Pontua todos os candidatos expostos de cada impressão, inclusive candidatos já presentes no histórico ou sem menções válidas. Ordena por escore e aplica desempate determinístico por ID, independente da ordem original e dos cliques.
4. **SERN** — Usa os rankings gerados e então acessa as relevâncias binárias para formar o conjunto avaliável comum `Q`, com candidatos e pelo menos um clique. Calcula NDCG@10 e Recall@10 por impressão, com até dez posições e ideal da NDCG da própria lista. Calcula a média aritmética por impressão e registra denominador e exclusões.
5. **SERN** — Persiste rankings, métricas e vínculos. Disponibiliza as saídas válidas em T04 e, quando as avaliações necessárias estiverem disponíveis, encaminha-as a UC05.
6. **Pesquisador** — Consulta em T04 o estado e os resultados disponíveis da avaliação.

**Fluxos alternativos e de exceção**

- **UC04-A1, passo 4.** Impressão sem candidatos ou sem clique. O SERN registra o motivo da exclusão de `Q`. Para `Q` não vazio, continua no passo 5 com o denominador correspondente.
- **UC04-E1, passo 1.** Reajuste inválido ou ausente, configuração descongelada ou partição indisponível. O SERN bloqueia a avaliação final, indica o impedimento em T03 e encerra a etapa. A avaliação pode ocorrer em nova execução final válida a partir de UC03.
- **UC04-E2, passo 4.** `Q` vazio. O SERN registra a ausência de métricas com justificativa, preserva os rankings válidos, informa a indisponibilidade em T04 e encerra sem encaminhar a comparação.
- **UC04-E3, passos 3–5.** Falha de pontuação, cálculo ou persistência. O SERN registra a etapa afetada, preserva as evidências válidas e encerra a avaliação afetada sem publicar resultados incompletos como finais.

**Pós-condições.** Sucesso — rankings integrais e métricas registradas com chave da impressão, execução, condição, semente, população e denominador. Falha — impedimento ou indisponibilidade registrado e resultado afetado inelegível para comparação.

**Telas e requisitos.** T03 e T04. RF08, RF09 e RNF01–RNF07.

**Aceite de referência.** AC-RF08 confere a conservação de candidatos, o bloqueio sem reajuste e a invariância de escores e posições ao alterar rótulos e a ordem original em condição de empate. AC-RF09 confere manualmente as duas métricas para listas abaixo e acima de dez itens, múltiplos cliques e casos sem candidato ou clique. Confere também a igualdade de `Q` em A–D e a indisponibilidade com `Q` vazio.

### UC05 — Comparar configurações

**Objetivo.** Consultar os efeitos fatoriais e seus intervalos, calculados a partir de avaliações comparáveis. **Ator.** Pesquisador. **Gatilho.** O motor recebe as avaliações compatíveis de A–D por semente e disponibiliza o resultado da análise em T04. O pesquisador abre os resultados do lote. **Pré-condições.** Quatro avaliações pareáveis com população avaliável, listas, regras, relevâncias e protocolo compatíveis e agrupamento por usuário disponível.

**Entradas e validações.** Identificador do lote e das execuções, métrica, semente, chave de impressão, população `Q`, lista de candidatos, referência de relevância, agrupamento por usuário e semente de reamostragem.

**Fluxo principal**

1. **SERN** — Verifica a completude de A–D e o pareamento por métrica, semente e chave da impressão. Confere protocolo, listas, relevâncias, `Q` e disponibilidade dos agrupamentos.
2. **SERN** — Calcula, para cada métrica, os contrastes simples **B−A**, **D−C**, **C−A** e **D−B**, os efeitos médios da hora **((B−A)+(D−C))/2** e da semântica **((C−A)+(D−B))/2**, e a interação **D−C−B+A**.
3. **SERN** — Estima os intervalos percentílicos de 95% das métricas e contrastes com bootstrap pareado por usuário, inicialmente com 1.000 reamostragens com reposição e semente registrada. Preserva, a cada sorteio, as impressões e resultados A–D dos usuários selecionados, incluindo a multiplicidade dos agrupamentos, e recalcula as médias por impressão.
4. **SERN** — Persiste o pareamento, os contrastes e os intervalos por semente, vinculados ao lote e às avaliações.
5. **Pesquisador** — Abre T04 e examina o lote, condições, sementes, denominadores, efeitos e incerteza, com destaque para a NDCG@10.

**Fluxos alternativos e de exceção**

- **UC05-A1, passo 1.** Lote ainda incompleto. O SERN identifica as avaliações já disponíveis como parciais, mantém a comparação indisponível e encerra a verificação atual. O motor retorna ao passo 1 quando as avaliações requeridas ficam disponíveis.
- **UC05-E1, passo 1.** Lote encerrado sem uma condição, pareamento inválido, agrupamento ausente ou divergência de protocolo, listas, relevâncias ou `Q`. O SERN registra a causa e encerra o fluxo sem contraste final. A consulta parcial segue em UC06.
- **UC05-E2, passos 2–4.** Falha de cálculo ou gravação. O SERN mantém as avaliações válidas, registra a falha e encerra com a comparação indisponível.

**Pós-condições.** Sucesso — comparação concluída, rastreável e consultável em T04. Falha — resultados válidos anteriores podem ser consultados com o estado correspondente e a comparação afetada permanece indisponível.

**Telas e requisitos.** T04. RF10, RF11 e RNF03, RNF06, RNF07.

**Aceite de referência.** AC-RF10 confere os sete contrastes, a reamostragem com usuários de tamanhos diferentes e repetição de agrupamentos, a reprodução por semente e o bloqueio quando falta uma condição ou divergem as entradas. Testes formais e correção de múltiplos contrastes seguem D07 se forem adotados. AC-RF11 confere a apresentação, incluindo a distinção de resultados parciais.

### UC06 — Consultar/exportar resultados

**Objetivo.** Recuperar estados, rankings, métricas e análises e exportar evidências autorizadas e reabríveis. **Ator.** Pesquisador. **Gatilho.** Seleciona um lote ou execução no histórico T01 e, conforme a evidência disponível, consulta ou solicita a exportação em T04. **Pré-condições.** Registro local recuperável. A consulta detalhada depende da disponibilidade de rankings. A exportação depende de conteúdo autorizado e destino local gravável.

**Entradas e validações.** Identificador de lote ou execução, chave composta de impressão para consulta de ranking, artefatos persistidos, identificação do protocolo, semente e destino de exportação. O SERN verifica o estado e a procedência do resultado e aplica as restrições de conteúdo da RNF08.

**Fluxo principal**

1. **Pesquisador** — Abre T01 e seleciona uma execução ou lote.
2. **SERN** — Recupera a configuração, tentativas, estados, diagnósticos e artefatos disponíveis, mantendo os vínculos com seus registros de origem.
3. **Pesquisador** — Abre T04. Quando deseja inspecionar posições, indica a origem e o ID da impressão.
4. **SERN** — Exibe tabelas e gráficos associados a condição, semente e denominador. Mostra contrastes e intervalos finalizados. Na inspeção local, exibe as posições dos candidatos e, se disponível, distingue a indicação de clique da posição. Apresenta posições lado a lado quando A–D estão disponíveis.
5. **Pesquisador** — Solicita a exportação e indica o destino local.
6. **SERN** — Monta e grava pacote reabrível com configuração, métricas disponíveis e relatório, vinculados à execução ou lote, ao protocolo, à semente e ao estado. Inclui contrastes e intervalos quando finalizados. Confirma a gravação do pacote autorizado.

**Fluxos alternativos e de exceção**

- **UC06-A1, após o passo 4.** O pesquisador encerra a consulta sem solicitar exportação. A consulta é concluída.
- **UC06-A2, passos 2–4.** Lote incompleto ou avaliação parcial. O SERN identifica estados e evidências disponíveis e omite contrastes finais. Se houver evidência autorizada para exportar, continua no passo 5 com o estado registrado no pacote. Caso contrário, encerra a consulta.
- **UC06-E1, passos 2 ou 4.** Registro ou artefato indisponível, ou chave de impressão sem resultado. O SERN informa a indisponibilidade. O pesquisador pode selecionar outro registro no passo 1 ou outra impressão no passo 3.
- **UC06-E2, passo 6.** Conteúdo restrito. O SERN exclui do pacote padrão os ZIPs, TSVs, textos originais, históricos e identificadores de usuário dos registros brutos. Se o pacote solicitado depender de conteúdo sem autorização, informa a restrição e encerra a exportação. O pesquisador pode voltar ao passo 5 para solicitar um pacote permitido. A divulgação de derivados por impressão depende da verificação prevista em RNF08.
- **UC06-E3, passo 6.** Destino sem permissão ou falha de escrita. O SERN informa a causa, preserva o pacote anterior e encerra a tentativa sem confirmar exportação. O pesquisador pode corrigir o destino e retornar ao passo 5.

**Pós-condições.** Sucesso — informações recuperadas com sua procedência. Quando solicitada e concluída, exportação gravada e identificada. Falha — diagnóstico disponível, resultado indisponível identificado e evidências anteriores preservadas.

**Telas e requisitos.** T01 e T04. RF07, RF11, RF12 e RNF01, RNF03, RNF04, RNF06, RNF07, RNF08.

**Aceite de referência.** AC-RF07 confere a recuperação após reabrir a interface. AC-RF11 confere identidade, valores, denominador, posições e estados parciais. AC-RF12 confere reabertura do pacote de execução avaliada e de lote concluído, correspondência com os registros fonte e diagnóstico de destino sem permissão. AC-RNF08 determina a inspeção do conteúdo permitido.

## 3. Matriz de rastreabilidade

Os vínculos abaixo reproduzem as associações da v0.2, § 10. Os códigos AC apontam para os critérios das §§ 8–9, previstos para o TCC II. A coluna de controles indica onde o motor gera a evidência exibida ou recuperada pelo Pesquisador. [Requisitos, critérios e rastreabilidade da v0.2](../requisitos/SERN_especificacao_software_requisitos_v02.md)

| UC | RF | RNF | Telas | Operações e controles rastreados | Critérios funcionais |
| --- | --- | --- | --- | --- | --- |
| UC01 | RF01, RF02, RF03 | RNF02, RNF03, RNF04, RNF06, RNF07, RNF08 | T02 | Indicação de dados e resumo em T02. Validação, partições e manifesto no motor. | AC-RF01, AC-RF02, AC-RF03 |
| UC02 | RF04, RF05 | RNF01, RNF03, RNF06 | T02 | Seleção de condições e controles em T02. Registro da configuração no motor. | AC-RF04, AC-RF05 |
| UC03 | RF05, RF06, RF07 | RNF01, RNF02, RNF03, RNF04, RNF05, RNF06, RNF07 | T03, T01 | Disparo e progresso em T03. Recuperação em T01. Escolhas congeladas, treino e reajuste no motor. | AC-RF05, AC-RF06, AC-RF07 |
| UC04 | RF08, RF09 | RNF01, RNF02, RNF03, RNF04, RNF05, RNF06, RNF07 | T03, T04 | Estado em T03 e saídas em T04. Pontuação, ranking e métricas em etapas internas segregadas. | AC-RF08, AC-RF09 |
| UC05 | RF10, RF11 | RNF03, RNF06, RNF07 | T04 | Comparação e incerteza em T04. Pareamento, contrastes e bootstrap no motor. | AC-RF10, AC-RF11 |
| UC06 | RF07, RF11, RF12 | RNF01, RNF03, RNF04, RNF06, RNF07, RNF08 | T01, T04 | Histórico em T01. Consulta e exportação em T04. Controle de conteúdo e escrita do pacote no motor. | AC-RF07, AC-RF11, AC-RF12 |

### Critérios transversais por requisito

| RNF | UC | Critério de referência e evidência esperada |
| --- | --- | --- |
| RNF01 | UC02, UC03, UC04, UC06 | **AC-RNF01** — Reconstruir execução piloto em outro diretório a partir do manifesto. Comparar partições, pares, configuração e saídas com ambiente e tolerância documentados. |
| RNF02 | UC01, UC03, UC04 | **AC-RNF02** — Rastrear dados e transformações por estágio, verificar rejeição de registros fora da janela ou de rótulos indevidos e comprovar congelamento antes do teste e pontuação sem rótulos. |
| RNF03 | UC01, UC02, UC03, UC04, UC05, UC06 | **AC-RNF03** — Rastrear uma métrica e um contraste exportados até configuração, partições, semente e eventos. Conferir IDs e vínculos entre tentativas. |
| RNF04 | UC01, UC03, UC04, UC06 | **AC-RNF04** — Conferir diagnóstico e preservação de estado após ensaios de arquivo ilegível, falta de memória, interrupção e falha de escrita, inclusive após reabrir o histórico. |
| RNF05 | UC03, UC04 | **AC-RNF05** — Registrar versões de Python, TensorFlow e Keras, dispositivo, tempo, RAM, VRAM quando aplicável, armazenamento, lote e parâmetros treináveis. Ensaiar CPU se a GPU limitar o piloto e registrar o efeito na comparabilidade. |
| RNF06 | UC01, UC02, UC03, UC04, UC05, UC06 | **AC-RNF06** — Ensaiar navegação, interpretação de estado e falha, retorno ao resultado e exportação. Verificar rótulos textuais e identificação de saídas ilustrativas, parciais e concluídas. |
| RNF07 | UC01, UC03, UC04, UC05, UC06 | **AC-RNF07** — Inspecionar os contratos e executar preparação, treino piloto e avaliação controlada pelo motor. Conferir o consumo de resultados pelo painel e pela exportação e o acesso aos rótulos nas etapas autorizadas. |
| RNF08 | UC01, UC06 | **AC-RNF08** — Inspecionar o pacote padrão e confirmar a exclusão de conteúdo bruto. Documentar finalidade, conteúdo e condições antes de compartilhar derivados por impressão. |
