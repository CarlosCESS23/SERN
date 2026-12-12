# Adequações científicas da monografia do SERN

**12/12/2026 · [Issue #20](https://github.com/CarlosCESS23/SERN/issues/20).** A branch
`docs/20-adequacoes-cientificas-sern` parte de `23111b3` em `main`, com a integração
da Issue #18 pelo PR #19. As adequações seguem as §§ 4.1–4.2 e 8 do
[Parecer V6](../../referencias/Parecer_Orientacoes_TCC_I_Carlos_Souza_V6.docx),
a auditoria acadêmica independente e o [relatório da Issue #18](relatorio-integracao-monografia-sern.md).

## Alterações e evidências

A coluna Página usa a numeração impressa. O índice físico do PDF é uma página maior.

| Pendência | Alteração | Arquivo/Seção | Página | Evidência | Situação |
| --- | --- | --- | --- | --- | --- |
| INC-01 · P1-07 | Hipótese nula específica e ligação com a análise estatística | [Problema de pesquisa](../../monografia/introducao/problema-pesquisa.tex) § 1.1.1 e [metodologia](../../monografia/metodologia/metodologia.tex) § 4.6.3 | 11 e 57–59 | $H_{0,\mathrm{interação}}\colon I=0$, Eq. (4.18), estimativas em $Q$, interpretação de sinais e ICs | Formulação incorporada. Confirmação acadêmica e decisões de inferência em D07. |
| INC-02 · P1-01 | Justificativa da referência neural e proposta para o comparador opcional | Metodologia §§ 4.5.1 e 4.5.7 e [bibliografia](../../monografia/referencias.bib) | 48–49, 53–54 e 87 | Núcleo comum por produto interno, perda logística pareada, fundamento em Rendle et al. (2009) e viabilidade a medir | Justificativa incorporada. Proposta sobre popularidade em D07. |
| INC-03 · P1-02 | Candidatos, sementes, parada, regra de busca e plano do piloto | Metodologia §§ 4.5.7, 4.7.1 e 4.8.2 | 54, 59–61 e 64–65 | Quadro 11, validação em 14/11, reajuste com épocas fixadas e medições planejadas para o TCC II | Planejamento incorporado. D06 continua aberta. |

## Hipótese de interação e justificativa do modelo

As quatro comparações condicionais são $B-A$, $D-C$, $C-A$ e $D-B$. Os dois
efeitos principais são as médias das duas comparações condicionais de cada
fator. O sétimo contraste é $I=(D-C)-(B-A)=D-C-B+A$, equivalente a
$(D-B)-(C-A)$. Com $A=0{,}1$, $B=0{,}2$, $C=0{,}3$ e $D=0{,}4$, por exemplo,
há dois efeitos não nulos e $I=0$. Com $A=0{,}6$, $B=0{,}4$, $C=0{,}2$ e
$D=0{,}1$, $I=0{,}1$ e D tem o menor desempenho. São exemplos aritméticos.

As médias de uma mesma métrica em $Q$ estimam as quantidades populacionais
por impressão avaliável. $Q$ exige candidatos e ao menos um clique. O
bootstrap sorteia usuários com reposição, conserva suas impressões, as
quatro condições e a multiplicidade de cada usuário, e recalcula a média
por impressão e os sete contrastes. Permanecem 1.000 reamostragens e ICs
percentílicos de 95%. A análise considera magnitude prática e incerteza.
A inclusão de zero no IC é compatível com interação nula. O IC estima
incerteza, e a adoção de testes formais segue D07.

A configuração A é a referência interna. Manter o produto interno em A–D
limita a variação arquitetural ao incorporar os fatores. O orçamento comum
e os pares compartilhados apoiam a interpretação dos contrastes. A contagem
de parâmetros e o custo local serão medidos por condição. A referência de
Rendle et al. foi incluída por fundamentar o aprendizado pareado de
ordenação com preferências implícitas. Os negativos do SERN vêm da mesma
impressão. [Anais da UAI 2009, pp. 452–461](https://www.auai.org/uai2009/papers/UAI2009_0139_48141db02b9f0b02bc7158819ebfa2c7.pdf).

## Candidatos preliminares e busca

| Controle | Proposta | Justificativa |
| --- | --- | --- |
| Dimensão comum dos embeddings | 32 como ponto de partida e 64 como alternativa | Confrontar capacidade e custo. |
| Otimizador | Adam fixo | Usar passos adaptativos na otimização da perda pareada. |
| Taxa de aprendizado | $10^{-3}$ inicial e $3\times10^{-4}$ como alternativa | Verificar se um passo menor melhora a estabilidade. |
| Regularização L2 | $\lambda=10^{-5}$ inicial e $10^{-4}$ como alternativa | Verificar a sensibilidade à penalização dos pesos. |
| Lote | 128 pares. Alternativa de 64 para A–D no piloto | Controlar o pico de memória. |
| Épocas, parada e escolha de época | Máximo de 12. Maximizar NDCG@10 média na validação interna. Parar após 3 épocas sem ganho de pelo menos $10^{-4}$ sobre a referência da parada. Escolher a época de maior NDCG@10 observada, com desempate pela primeira | Limitar o custo e selecionar a duração do ajuste com os dados autorizados. |
| Sementes por execução | Triplas de inicialização, pares e embaralhamento $(11,1011,2011)$, $(23,1023,2023)$ e $(47,1047,2047)$. Bootstrap com 3079 e amostra do piloto com 3149 | Parear as condições e reproduzir os sorteios no ambiente registrado. |
| Busca | 2 dimensões × 3 combinações de taxa e L2 × 4 condições com a primeira semente, mais 2 execuções do candidato selecionado por condição | 24 ajustes de triagem e 8 para as demais sementes. Os 12 reajustes finais ficam fora dos 32 ajustes iniciais. |

As três combinações usam os valores iniciais, reduzem apenas a taxa ou
aumentam apenas $\lambda$. Para cada dimensão, calcula-se a média dos
melhores resultados por condição da primeira semente. A dimensão com maior
média é usada pelas quatro condições. Empates favorecem a menor dimensão
ou a primeira combinação na ordem indicada. Os valores de cada condição
são usados nas outras duas sementes, com escolha de época para cada
execução. Os pares são fixos por etapa e semente em A–D. O manifesto
registra sementes, candidatos, épocas, métricas, parada e ambiente.

O piloto prevê amostra fixa de 10% das impressões por dia de treino e
validação, comum a A–D, com listas de candidatos completas. Serão conferidos
a estabilidade e o custo por condição e dispositivo, a RAM disponível, os
picos de RAM e VRAM, o tempo por etapa e a quantidade de parâmetros.
A GTX 1650 tem 4 GB de VRAM. Lote menor ou CPU são alternativas para fixar
condições comuns antes da busca. O custo e a memória dependem das medições
no ambiente do TCC II.

## Decisões e consistência documental

| Decisão | Estado | Confirmações pendentes |
| --- | --- | --- |
| D06 | Candidatos, orçamento, sementes, seleção e recorte do piloto documentados | Validar as escolhas operacionais com o orientador após o piloto, incluindo lote, dispositivo, custo, tolerância numérica e limites. Definir a ordem determinística dos IDs para desempates no ranking e o tratamento de entradas de treino sem par válido, se houver. |
| D07 | Formulação da hipótese nula específica e proposta de preservar o escopo do fatorial registradas | Confirmar a redação, a opção por testes formais, a família de contrastes e a correção para testes múltiplos. Holm segue previsto para testes múltiplos, se adotados. Confirmar a proposta sobre popularidade. Se aprovado, o comparador é externo ao fatorial. |

A [especificação v0.2](../requisitos/SERN_especificacao_software_requisitos_v02.md)
já prevê em RF05, RF06, RF09, RF10, RNF01, RNF02 e RNF05 os registros do ajuste,
pareamento, métricas, análise e validação de recursos. Seus critérios de
aceite continuam aplicáveis no TCC II. As mitigações MET-01 a MET-08 e
COM-01 a COM-05 da [matriz de riscos](../../workers/worker6/resultados/SERN_matriz_riscos_v01.md),
os vínculos da [matriz de rastreabilidade](../../workers/worker6/resultados/SERN_matriz_rastreabilidade_final_v01.md)
e as etapas M1–M5 continuam coerentes com os controles. O índice de `docs/`
inclui este relatório e atualiza as referências de linha deslocadas.

## Verificações e aceite

| Verificação | Resultado observado |
| --- | --- |
| Hipótese, contrastes e análise · INC-01 | Conferência algébrica nas duas direções e em 1.296 combinações sintéticas. H0, H1 e H2 preservadas. ICs e relevância prática mantidos. D07 registra as decisões acadêmicas pendentes. |
| Controle experimental e referência neural · INC-02 | A comparação com a base confirmou a mesma função de pontuação, perda e regra de pares. A justificativa explicita os limites da atribuição e o piloto de recursos. Popularidade segue opcional. |
| Candidatos e controles · INC-03 | Conferidos as nove linhas do quadro, o orçamento de 32 ajustes, as sementes, a parada e a escolha da época. Os valores são propostas e as medições pertencem ao TCC II. |
| Isolamento do teste | A validação de 14/11/2019 orienta busca e parada após treino em 09–13/11. O reajuste reinicia em 09–14/11 com valores e épocas congelados. A partição `dev` de 15/11 é reservada ao teste. Seus rótulos servem exclusivamente à avaliação dos rankings depois da pontuação. |
| Integridade de P0 e dos demais P1 | O diff confirma a preservação dos oito itens P0 e dos cinco P1 já atendidos (equivalência A–D, prevenção de vazamento, cobertura semântica, limites dos cliques e cronograma). Capítulo de projeto, apêndices, UML e mockups são idênticos à base. |
| Concisão e apresentação | A equação existente foi referenciada, a justificativa foi integrada à seção do modelo-base e os candidatos foram reunidos em um quadro. A inspeção visual conferiu os trechos novos, referências, sumário e lista de quadros. |

Executou-se `python3 docs/processos/compilar_monografia.py` na base e na
edição atualizada, com XeLaTeX e BibTeX (TeX Live 2026) e o contorno local
do abnTeX2 descrito no [procedimento de compilação](compilacao_monografia.md).

| Indicador | Base | Edição atualizada |
| --- | ---: | ---: |
| Código de saída | 0 | 0 |
| Páginas físicas do PDF | 127 | 129 |
| Última página impressa | 126 | 128 |
| Entradas na bibliografia | 25 | 26 |
| Rótulos únicos | 125 | 127 |
| Erros de BibTeX, referências ou citações indefinidas | 0 | 0 |
| Avisos `Overfull \hbox` | 19 | 19 |

O acréscimo é de uma página na metodologia e uma na bibliografia. Os 19
avisos de caixa têm as mesmas dimensões da base. Permanecem os avisos
preexistentes de versão do LaTeX, depreciação de `brazil` e objeto de página
de `xdvipdfmx`. A inspeção visual confirmou a legibilidade da equação e
do quadro. Foram executados `git status`, `git diff --check` e
`git diff --stat`, com revisão do diff completo em relação a `23111b3`.

O PDF recompilado e as evidências estão em `.ai-review/issue-20/`. O PDF
versionado `monografia/main.pdf` corresponde à edição histórica de 66
páginas. O Markdown original das orientações de 25/11/2026 não foi
localizado. A revisão usou o Parecer V6 e a auditoria disponíveis.
As medições, os testes de implementação e os resultados empíricos
pertencem ao TCC II.
