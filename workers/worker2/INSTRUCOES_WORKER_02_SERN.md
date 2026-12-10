# Instruções de execução — Worker 02

**Projeto:** TCC I — *Contribuição do Contexto e do Conhecimento Semântico-Relacional na Recomendação de Itens: uma Avaliação Experimental 2 × 2*  
**Software proposto:** SERN — Sistema Experimental de Recomendação de Notícias  
**Responsabilidade exclusiva:** modelagem UML de casos de uso, especificações textuais e relatório de auditoria em Markdown  
**Estado desta instrução:** pronto para execução, **condicionado à leitura da versão atualizada da especificação do Worker 01**.

## 1. Antes de começar — fontes obrigatórias e precedência

1. **Localize e leia integralmente a versão mais recente e aprovada da especificação do Worker 01**, que foi reajustada depois da versão `SERN_especificacao_software_requisitos_v01.md`. Confirme em seu relatório o nome, data/versão e local do arquivo efetivamente utilizado. Procure também o relatório atualizado do Worker 01.
2. Se a especificação mais recente **não estiver acessível**, informe exatamente qual arquivo falta e solicite seu envio na conversa do Work. **Não trate a v0.1 como versão final, não presuma alterações que não leu e não declare o projeto concluído.**
3. Consulte, se disponíveis, `Parecer_Orientacoes_TCC_I_Carlos_Souza_V6.docx` e `TCC_TalentHire_FASE1_rev1.docx`. Use-os para compreender as exigências do orientador e o grau de detalhamento esperado. Não copie conteúdos específicos do TalentHire para o SERN.
4. Consulte a metodologia atual do TCC, quando disponível, para assegurar consistência com o delineamento experimental.
5. **Regra de precedência:** especificação reajustada/aprovada do Worker 01 > especificação v0.1 apenas como referência histórica > sugestões anteriores de conversa. Em caso de conflito entre a especificação e a metodologia ou parecer do orientador, **documente o conflito no relatório e solicite decisão**, sem alterar silenciosamente o escopo.

**Decisão já fixada pelo estudante:** utilizar **Python com TensorFlow/Keras**, em vez de PyTorch, no núcleo neural do SERN. A interface local é prevista preferencialmente com Streamlit. Nenhum artefato deste Worker deve propor PyTorch como tecnologia escolhida.

## 2. Objetivo

Modelar **o comportamento externo que o pesquisador pode solicitar e acompanhar no SERN**, por meio de um diagrama UML de casos de uso e de descrições textuais verificáveis. As entregas devem permitir ao próximo Worker (classes, sequência e mockups) reconhecer claramente cada funcionalidade, suas entradas, saídas, falhas, requisitos e telas envolvidas.

**Ator principal:** `Pesquisador` (usuário do protótipo experimental local). Não inventar atores como `Leitor`, `Recrutador` ou `Cliente`. Serviços internos do próprio SERN não se tornam atores externos por conveniência do desenho.

## 3. Limites científicos e de software

O SERN é um **instrumento experimental local**, não uma plataforma comercial de distribuição de notícias. O núcleo científico utiliza o MIND-small para **reordenar as notícias candidatas já expostas em cada impressão**.

As quatro condições são:

- **A:** histórico de interações;
- **B:** histórico + contexto temporal da hora da impressão;
- **C:** histórico + conhecimento semântico-relacional de menções notícia–entidade tipadas;
- **D:** histórico + contexto temporal + conhecimento semântico-relacional.

Preservar a separação temporal entre treinamento, validação, reajuste e teste; o histórico fornecido no registro; a lista original completa de candidatos no teste; e o isolamento dos rótulos de clique do teste durante treinamento/seleção. As métricas são **NDCG@10** (principal) e **Recall@10** (complementar), com comparação de fatores e interação. Os intervalos de confiança seguem a metodologia vigente, incluindo reamostragem pareada por usuário, se assim estiver na especificação atualizada.

No TCC I estamos **projetando** o software: não afirmar que funcionalidades, testes ou experimentos já foram implementados ou executados. Os mockups e diagramas serão propositivos. Não adicionar autenticação, feed público, produção em tempo real, APIs comerciais ou importação de dados externos sem autorização explícita no escopo.

## 4. Casos de uso a validar contra a especificação atualizada

A versão v0.1 mapeava os seguintes identificadores. **Tratá-los como pontos de partida, não como substitutos da versão atualizada.** Se a versão reajustada os tiver redefinido, seguir a definição reajustada e registrar a diferença.

| UC | Nome de referência | Objetivo | Interface prevista (v0.1) |
| --- | --- | --- | --- |
| UC01 | Preparar conjunto de dados | Indicar fontes, validar e preparar partições do MIND-small. | T02 — Configuração |
| UC02 | Configurar experimento | Selecionar as condições A–D e definir/registrar parâmetros e sementes. | T02 — Configuração |
| UC03 | Treinar modelo | Iniciar e acompanhar treinamento, validação e reajuste; tratar estados e falhas. | T03 — Execução; T01 — Histórico |
| UC04 | Avaliar modelo | Gerar rankings sobre candidatos completos e calcular métricas sem vazamento de teste. | T03 — Estado; T04 — Resultados |
| UC05 | Comparar configurações | Gerar comparações, contrastes e incertezas estatísticas quando comparáveis. | T04 — Resultados |
| UC06 | Consultar/exportar resultados | Recuperar histórico, inspecionar métricas e rankings e exportar evidências permitidas. | T01 — Histórico; T04 — Resultados |

**Não trocar os significados dos códigos RF/UC/T sem verificar o documento definitivo.** Na v0.1, os requisitos RF01–RF12 estão associados a UC01–UC06 e às quatro telas T01–T04; esses vínculos devem ser conferidos contra a versão reajustada.

## 5. Atividades obrigatórias

### 5.1 Levantamento e verificação inicial

- Extrair da especificação vigente os RF, RNF, critérios de aceitação, operações do pesquisador, telas e pré-requisitos.
- Conferir se a quantidade e o conteúdo de casos de uso esperados continuam os mesmos.
- Criar uma matriz UC ↔ RF ↔ RNF ↔ Tela, com referência explícita ao documento-fonte.
- Identificar requisitos que operam internamente e **não necessariamente precisam de um caso de uso independente**. Evitar desenhar operações técnicas internas como se fossem solicitações de um ator externo.

### 5.2 Diagrama UML de casos de uso

Produzir **um diagrama de casos de uso legível** contendo:

- limite do sistema identificado como `SERN — Sistema Experimental de Recomendação de Notícias`;
- ator externo `Pesquisador`;
- casos UC01–UC06, ou os seus equivalentes corrigidos da versão vigente;
- associações coerentes entre ator e casos de uso;
- relacionamentos `<<include>>`/`<<extend>>` **apenas se forem semanticamente corretos e realmente necessários**; explicar cada um no documento. Não introduzir relações artificiais para deixar o desenho mais complexo;
- nomenclatura consistente com os requisitos e descrições textuais.

Entregar **código-fonte editável** do diagrama (preferência por PlantUML `.puml`) e **uma renderização** (`.svg` ou `.png`) com texto legível. Verificar que fonte e imagem correspondem à mesma versão do desenho. Se não houver renderizador disponível, entregar o `.puml`, declarar a limitação e **não afirmar que o diagrama visual foi produzido**.

### 5.3 Descrições textuais dos casos de uso

Para **cada caso de uso**, fornecer ao menos:

1. Código e nome;
2. objetivo;
3. ator(es);
4. gatilho/ação inicial do pesquisador;
5. pré-condições;
6. entradas e validações relevantes;
7. **fluxo principal numerado** (ações do pesquisador e respostas do SERN distinguíveis);
8. fluxos alternativos e de exceção com identificadores e ponto de retorno/encerramento;
9. pós-condições em caso de sucesso e em caso de falha;
10. RF/RNF relacionados e telas envolvidas;
11. critérios de aceite rastreáveis à especificação atualizada;
12. restrições e observações de integridade experimental, quando pertinentes.

**Exemplos de exceções a tratar conforme o escopo real:** entrada ausente/corrompida (UC01); seleção A–D incompatível ou parâmetros inválidos (UC02); GPU insuficiente, falha de processamento e nova tentativa (UC03); modelo não reajustado, teste com conjunto elegível vazio (UC04); ausência de alguma configuração ou de pareamento válido (UC05); resultado indisponível ou exportação com dados restritos (UC06).

Não prometer recuperação automática de sessões interrompidas, retreinamento por clique ou outros recursos ausentes da especificação; distinguir registrar falha/reexecutar de retomar treinamento do ponto exato.

### 5.4 Coerência entre artefatos

- Verificar que **todo RF com operação perceptível pelo pesquisador** está ligado a ao menos um UC e que nenhum UC exige funcionalidade externa ao escopo.
- Distinguir ações do usuário (por exemplo, solicitar avaliação) do processamento automático interno (por exemplo, calcular NDCG@10).
- Preservar a ordem válida do fluxo: preparar dados → configurar condições → treinar/validar/reajustar → avaliar rankings → comparar → consultar/exportar.
- Registrar quando uma etapa é disparada automaticamente pelo fluxo do sistema e quando pode ser solicitada explicitamente pelo pesquisador; esta distinção deve estar de acordo com a especificação vigente.
- Evitar falsos resultados de pesquisa, gráficos com valores não identificados e termos como 'produção' ou 'deploy comercial'.

## 6. Entregáveis obrigatórios

Organizar os arquivos com nomes claros, preferencialmente:

1. `SERN_casos_de_uso_especificacoes_v01.md` — explicação da modelagem, decisões UML, descrições completas UC, e matriz de rastreabilidade.
2. `SERN_casos_de_uso_v01.puml` — fonte editável UML.
3. `SERN_casos_de_uso_v01.svg` **ou** `.png` — renderização legível do diagrama, quando gerada com sucesso.
4. **`relatorio-worker-02.md`** — relatório de execução e verificação do escopo, conforme § 7.

Não entregar apenas links externos ou uma declaração de conclusão: os arquivos precisam existir e ser acessíveis/verificáveis na conversa do Work. No relatório, indicar os nomes e os caminhos verificáveis utilizados.

## 7. Estrutura obrigatória de `relatorio-worker-02.md`

O relatório deve ser **honesto e auditável**, contendo estas seções:

```markdown
# Relatório de Execução — Worker 02

## 1. Identificação e versão das fontes
- Responsabilidade:
- Data:
- Status: Concluído / Parcial / Pendente
- Especificação vigente do Worker 01 efetivamente consultada:
- Outras fontes consultadas:

## 2. Objetivo e escopo recebido
## 3. Atividades efetivamente realizadas
## 4. Arquivos entregues e verificação de existência
| Arquivo | Conteúdo | Verificado? |
|---|---|---|

## 5. Matriz de atendimento
| UC | RF associados | RNF relevantes | Tela | Evidência produzida | Status |
|---|---|---|---|---|---|

## 6. Revisão técnica de UML
- Ator e limite do sistema:
- Consistência das associações:
- Justificativa de include/extend (se utilizados):
- Verificação fonte .puml ↔ figura:

## 7. Conformidade com o TCC
- MIND-small e ranking de candidatos expostos:
- Condições A/B/C/D:
- Separação temporal e isolamento do teste:
- Métricas e avaliação:
- Tecnologia TensorFlow/Keras:
- Consistência com os requisitos do Worker 01:

## 8. Problemas, conflitos e limitações
## 9. Alterações de escopo sugeridas (não aprovadas)
## 10. Pendências
## 11. Autoavaliação fundamentada
- Atendido integralmente / Atendido parcialmente / Não atendido
- Justificativa baseada nas evidências:
## 12. Recomendações para os Workers 03, 04 e 05
```

A autoavaliação do Worker **não é aprovação pela coordenação**. Todas as pendências relevantes devem estar registradas antes da integração do capítulo no TCC.

## 8. Critérios de aceite pelo revisor

O trabalho só será recomendado para aprovação quando:

- [ ] A especificação **reajustada** do Worker 01 tiver sido consultada e identificada por nome/versão.
- [ ] Os nomes e limites de UC01–UC06 (ou equivalentes vigentes) corresponderem à especificação.
- [ ] O diagrama apresentar corretamente ator, limite do sistema e associações UML.
- [ ] A fonte editável `.puml` for disponibilizada.
- [ ] A renderização corresponder ao fonte e estiver legível (ou a ausência estiver declarada como pendência).
- [ ] Todas as descrições de UC tiverem fluxos principal, alternativos, exceções e pós-condições.
- [ ] Os critérios de aceitação e vínculos RF/RNF/T tiverem sido conferidos.
- [ ] Não houver funcionalidade adicional fora do escopo nem contradição com a metodologia científica.
- [ ] A decisão de **TensorFlow/Keras** estiver respeitada.
- [ ] `relatorio-worker-02.md` existir e apresentar evidências e pendências verificáveis.

## 9. Restrições finais

**Não desenvolver nesta tarefa**: diagrama de classes (Worker 03), diagramas de sequência (Worker 04), mockups (Worker 05), matriz de riscos final (Worker 06), implementação de código, treinamento de modelos ou edição final do TCC em LaTeX.

**Ao terminar**, entregar os arquivos com breve síntese, mas não substituir o relatório em Markdown por essa síntese. Se faltar material de entrada, suspender a modelagem, registrar o impedimento e pedir exclusivamente os arquivos necessários.
