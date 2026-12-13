# SERN — Auditoria dos mockups

**Versão** — v0.1, 10 de dezembro de 2026. **Base** — especificação v0.2 e artefatos integrados à `main` em `7f9aaef`. **Objeto** — seis visões do protótipo visual do TCC I e um recorte complementar. O parecer refere-se à representação da interface proposta para o TCC II. [Issue #7](https://github.com/CarlosCESS23/SERN/issues/7) · [Comentário com a localização das capturas](https://github.com/CarlosCESS23/SERN/issues/7#issuecomment-7604262992)

## 1. Inventário e método

As capturas foram abertas individualmente na pasta `workers/worker5/mockups/`. O título do quadro, a seleção na barra lateral e o conteúdo da tela determinaram a classificação. Os nomes e o conteúdo dos PNGs de origem foram preservados. Componentes soltos no canvas do Figma e bordas de quadros vizinhos serviram apenas como contexto.

| Evidência local | Dimensões | Quadro identificado | Mapeamento auditado |
| --- | --- | --- | --- |
| [01-visão-geral.png](../../Mockups/historico/v01-originais/01-visão-geral.png) | 1.063 × 892 | Visão geral | T01 — Painel e histórico |
| [02-configuracao.png](../../Mockups/historico/v01-originais/02-configuracao.png) | 977 × 815 | Configuração do experimento | T02 — Configuração |
| [03-execucao.png](../../Mockups/historico/v01-originais/03-execucao.png) | 993 × 832 | Acompanhamento da execução | T03 — Acompanhamento |
| [04-resultados.png](../../Mockups/historico/v01-originais/04-resultados.png) | 993 × 832 | Resultados comparativos | T04 — Resultados comparativos |
| [05-rankings.png](../../Mockups/historico/v01-originais/05-rankings.png) | 947 × 739 | Rankings por impressão | Subvisão de T04 — Inspeção dos rankings |
| [06-resultados.png](../../Mockups/historico/v01-originais/06-resultados.png) | 956 × 685 | Arquitetura proposta, com o título “Da configuração à análise dos rankings” | Material explicativo complementar |
| [04_01-resultados.png](../../Mockups/historico/v01-originais/04_01-resultados.png) | 808 × 358 | Busca, filtros e paginação de Rankings | Recorte auxiliar da subvisão de T04 |

Os nomes `01-visao-geral.png` e `06-arquitetura.png` do comentário correspondem, pelo conteúdo, aos arquivos `01-visão-geral.png` e `06-resultados.png`. As impressões digitais das sete evidências estão no [relatório de validação](../../Relatorio/historico-workers/relatorio-validacao-ui.md).

Os seis quadros exibem a faixa “Dados fictícios e ilustrativos” e informam que são demonstração da interface proposta para o TCC II. O recorte auxiliar traz “Dados fictícios” no rodapé do ranking. O comentário indica arquivos locais e o canvas capturado mostra a indicação “Pedir para editar”. O acesso direto ao arquivo Figma e a navegação interativa ficaram indisponíveis para esta auditoria. A presença de links, botões, filtros, abas e estados foi examinada como evidência estática.

## 2. Auditoria por visão

### T01 — Painel e histórico

A visão geral apresenta a tarefa retrospectiva sobre as notícias expostas, as condições A–D, o quadro de partições e NDCG@10 como principal e Recall@10 como complementar. As datas visíveis correspondem a treino de 09–13/11/2019, validação em 14/11, reajuste de 09–14/11 e teste `dev` em 15/11. O botão “Configurar experimento” sugere o caminho de entrada em T02. [Captura 01](../../Mockups/historico/v01-originais/01-visão-geral.png)

O painel mostra o resumo do protocolo, mas a área principal visível carece de histórico com lotes, tentativas, datas, estado e abertura de registros. RF07 e UC03/UC06 preveem recuperação por T01 inclusive após reabrir o painel. A opção lateral “Resultados” indica uma rota, mas a captura não demonstra a seleção de uma execução já registrada. Adicionar a seção **Histórico de execuções** e preservar o resumo do protocolo atende RF07, RF11, RNF01, RNF03 e RNF06 no nível de apresentação. [Captura 01](../../Mockups/historico/v01-originais/01-visão-geral.png)

### T02 — Configuração

A matriz apresenta os fatores nos eixos corretos. Sem hora e sem semântica fica A. Com hora e sem semântica fica B. Sem hora e com semântica fica C. Com ambos fica D. As quatro marcações estão visíveis, o que sustenta a apresentação de RF04. Os cartões “Controles do protocolo” e “Métricas de avaliação” mostram MIND-small, uma lista comum de sementes, pares compartilhados por semente, listas completas e seleção pela NDCG@10 na validação interna. O lote ilustrativo é `EX-001`. [Captura 02](../../Mockups/historico/v01-originais/02-configuracao.png)

O nome da base aparece como resumo. A captura não mostra a indicação das duas pastas locais de `train` e `dev`, os TSVs identificados, manifesto, contagens e diagnóstico de validação. Também faltam os valores ou a referência recuperável das sementes, os hiperparâmetros e o orçamento de busca, além da distinção entre piloto, execução individual e lote A–D. A indicação de impressão `dev / SIM-042` no canvas inferior pertence a um componente solto e ficou fora da avaliação de T02. O alinhamento documental proposto para RF01–RF05, RNF01–RNF04, RNF06 e RNF08 está nas pendências 02 e 03. [Captura 02](../../Mockups/historico/v01-originais/02-configuracao.png)

O botão “Iniciar execução” está no rodapé de T02. A v0.2 e TR1 partem de uma configuração registrada por UC02 e atribuem o disparo de UC03 a T03. A captura admite navegação para T03 ou disparo direto, mas não permite distinguir as duas ações. A proposta documentada é usar **Confirmar configuração** em T02 e manter **Iniciar execução** em T03, com identificação da configuração validada. [Captura 02](../../Mockups/historico/v01-originais/02-configuracao.png) · [Sequência TR1](../../uml/DiagramSequencial/SERN_sequencia_treinamento_v01.svg)

### T03 — Acompanhamento

O resumo de `EX-001` indica quatro configurações, duas concluídas, uma em andamento e uma na fila. A tabela mostra A e B com avaliação final concluída e 100%, C em reajuste a 72% e D aguardando a 0%. O registro indica validação dos cortes, A avaliada às 14:18, B avaliada às 14:36 e início do reajuste de C às 14:48. A tabela, os totais e esses eventos são compatíveis entre si. Os 50% globais correspondem a duas das quatro condições concluídas se a barra representar contagem de conclusões. O rótulo atual não explicita a unidade. [Captura 03](../../Mockups/historico/v01-originais/03-execucao.png)

O quadro “Etapas do protocolo” marca treino e validação como feitos, destaca reajuste em andamento e mostra “Teste final (dev)” com círculo vazio. Sem indicação de condição, semente ou critério de conclusão da etapa, ele pode ser lido como “teste ainda não iniciado”, enquanto A e B já foram avaliadas. A v0.2 permite avaliação após o reajuste válido de cada tentativa. A comparação final depende de A–D compatíveis. O ajuste proposto distingue situação por tentativa da disponibilidade global da comparação e explicita o significado de 2/4. O estado “Na fila” pode ser alinhado ao termo aprovado **Aguardando**. [Captura 03](../../Mockups/historico/v01-originais/03-execucao.png) · [Sequências TR3 e AV1](../../uml/DiagramSequencial/SERN_especificacao_sequencias_v01.md)

“Pausar” e “Cancelar” aparecem como controles do lote. RF06, RF07, RNF04 e UC03 preveem disparo, acompanhamento, diagnóstico, interrupção detectada e nova tentativa registrada. Esses comportamentos não dão base a controles voluntários de pausa ou cancelamento. D05 também deixa em aberto o uso de checkpoint. A captura não tem exemplo de estado **Falhou** ou **Interrompida** com ID, etapa, mensagem e ação compatível. O alinhamento preserva a leitura de estado, o registro de eventos e o tempo decorrido como indicadores, e trata controles e erros nas pendências 06 e 07. [Captura 03](../../Mockups/historico/v01-originais/03-execucao.png)

### T04 — Resultados comparativos

A captura apresenta tabela e gráfico com NDCG@10 e Recall@10 para o lote `EX-001` no teste final `dev`, sete contrastes, destaques ilustrativos e o atalho “Inspecionar rankings”. D tem a maior NDCG@10 e C a maior Recall@10 na amostra fictícia. Os valores no gráfico repetem a tabela. O aviso azul informa que ICs de 95% por bootstrap pareado por usuário estão previstos. O quadro não mostra a semente, a população comum Q, seu tamanho ou intervalos numéricos, e não apresenta um controle de exportação. Esses pontos deixam RF09–RF12 e UC04–UC06 com evidência visual parcial. [Captura 04](../../Mockups/historico/v01-originais/04-resultados.png)

O identificador `EX-001` é comum a T03 e T04. T03 mostra um lote em processamento e T04 ilustra o resultado com A–D. As imagens não revelam se os quadros são instantâneos do mesmo estágio. A revisão visual deve identificar T04 como exemplo de lote já avaliado ou apresentar a comparação como indisponível se o quadro representar a situação de T03. [Capturas 03](../../Mockups/historico/v01-originais/03-execucao.png) e [04](../../Mockups/historico/v01-originais/04-resultados.png)

#### Conferência aritmética da ilustração

Valores lidos na tabela, por condição A/B/C/D, em ordem. NDCG@10 = 0,384 / 0,396 / 0,408 / 0,414. Recall@10 = 0,478 / 0,473 / 0,490 / 0,487. Os contrastes abaixo foram recalculados com aritmética decimal no nível de precisão da captura. Todas as 14 células de contraste conferem com os valores ilustrativos exibidos. O quadro não contém as impressões, as sementes e os agrupamentos usados para verificar estimativas de IC. [Captura 04](../../Mockups/historico/v01-originais/04-resultados.png)

| Contraste | Fórmula | NDCG@10 | Recall@10 |
| --- | --- | ---: | ---: |
| Hora sem semântica | B − A | +0,012 | −0,005 |
| Hora com semântica | D − C | +0,006 | −0,003 |
| Semântica sem hora | C − A | +0,024 | +0,012 |
| Semântica com hora | D − B | +0,018 | +0,014 |
| Efeito médio da hora | ((B − A) + (D − C)) / 2 | +0,009 | −0,004 |
| Efeito médio da semântica | ((C − A) + (D − B)) / 2 | +0,021 | +0,013 |
| Interação | D − C − B + A | −0,006 | +0,002 |

### Rankings — Subvisão de T04

O quadro mostra a chave `dev / SIM-042`, hora 14h, 12 candidatos expostos e dois cliques. O seletor de impressão, a busca por título, os filtros Condição e Clique, “Limpar filtros”, itens por página, paginação e “Voltar aos resultados” estão visíveis. As colunas A–D compartilham as cinco notícias da página 1 e “Clique observado” fica em coluna separada. A ordem declarada pela posição em D confere com as posições 1 a 5. A legenda informa que são posições dos rankings completos e dados fictícios. O recorte auxiliar repete as mesmas cinco linhas, cliques e posições. [Captura 05](../../Mockups/historico/v01-originais/05-rankings.png) · [Recorte auxiliar](../../Mockups/historico/v01-originais/04_01-resultados.png)

As três páginas anunciadas são compatíveis com 12 candidatos e cinco itens por página. A auditoria abrange só as cinco linhas visíveis. Os candidatos e as posições nas demais páginas, a execução dos filtros e a eventual alteração da ordenação ficaram sem teste. A busca, a filtragem e a paginação são recursos de apresentação de RF11/UC06. As posições do ranking completo, o conjunto Q e a avaliação permanecem definidos pelo motor. O acesso lateral a Rankings e o botão de volta são atalhos visuais da mesma T04, conforme D08. [Capturas 04](../../Mockups/historico/v01-originais/04-resultados.png) e [05](../../Mockups/historico/v01-originais/05-rankings.png)

### Arquitetura proposta — Material complementar

O quadro apresenta Pesquisador, interface local proposta, entrada MIND-small, núcleo experimental e arquivos locais. O retorno “Leitura de registros e resultados” ilustra a consulta do painel aos registros do motor. A ordenação de listas completas e o cálculo de métricas e contrastes aparecem como responsabilidades do motor. A separação geral condiz com RNF07. [Captura 06](../../Mockups/historico/v01-originais/06-resultados.png)

O rótulo “Núcleo experimental — Motor Python / CLI” identifica Python, mas junta uma forma de entrada ao núcleo e omite TensorFlow/Keras. O painel local aparece como proposta do TCC II, sem a indicação de Streamlit como preferência. A caixa de dados reúne cliques e candidatos em uma seta geral para o motor, deixando implícito o contrato de relevância isolado da pontuação. A palavra “small” toca a primeira linha da descrição da entrada. A documentação de alinhamento distingue painel e CLI como entradas do mesmo motor, destaca o núcleo neural oficial, explicita as duas trilhas de dados do teste e propõe ajustar a caixa de entrada. [Captura 06](../../Mockups/historico/v01-originais/06-resultados.png) · [Componentes do Worker 03](../../arquitetura/SERN_diagrama_componentes_v01.svg)

## 3. Parecer técnico

A representação está **parcialmente aderente** à v0.2 e aos UML integrados. Os fatores A–D, os cortes temporais, a natureza retrospectiva, as duas métricas, os sete contrastes calculados sobre os valores fictícios e a inspeção parcial de um ranking estão coerentes com as fontes. A cobertura do painel histórico, a preparação e configuração, a apresentação de estados, o diagnóstico, a exportação e o detalhamento da arquitetura ainda exigem os ajustes registrados. O material fica disponível para revisão documental com os estados atuais e propostos explicitados. [Matriz de rastreabilidade](../SERN_matriz_rastreabilidade_ui_v01.md) · [Pendências e alinhamentos](SERN_pendencias_mockups_v01.md)
