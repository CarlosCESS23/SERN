# SERN — Relatório dos reajustes nos mockups

**11 de dezembro de 2026 · Worker 05 · referência Figma v0.2.** As seis telas foram duplicadas nativamente no arquivo existente. As cópias compartilham o alinhamento horizontal das originais, com a linha superior em `y=0` e a revisada em `y=1480`. O maior quadro original termina em `y=1010`, deixando 470 px até as cópias. [Issue #10](https://github.com/CarlosCESS23/SERN/issues/10) · [Figma](https://www.figma.com/design/GVVTs8AxIAo8tAJcEnh9l0/Sem-t%C3%ADtulo?node-id=7-408) · [IDs, dimensões e evidências](../../interfaces/SERN_comparativo_antes_depois_v01.md)

## Ajustes por quadro

| Quadro e IDs Figma | Pendências | Mudança e justificativa | Evidência |
| --- | --- | --- | --- |
| Visão geral · `3:2` → `7:408` | 01 | Histórico abaixo dos cartões existentes. EX-001 demonstra recuperação do registro de uma tentativa em curso. EX-002 demonstra acesso aos resultados disponíveis do lote concluído. | [PNG, histórico](../../Mockups/v02/01-visao-geral.png) |
| Configuração · `3:131` → `7:540` | 02, 03, 04, 07 | Áreas adjacentes para fontes e parâmetros. As fontes identificam quatro TSVs, validação e manifesto. O caso inválido explica o bloqueio e a correção. Fatores fixos e opções parametrizáveis ficam distintos. **Confirmar configuração** referencia CFG-SIM-001 em lugar do disparo nesta tela. | [PNG, fontes, parâmetros e confirmação](../../Mockups/v02/02-configuracao.png) |
| Execução · `3:266` → `7:702` | 04, 05, 06, 07 | Um trecho demonstra a entrada com CFG-SIM-001 já registrada. O instantâneo seguinte mostra o progresso de EX-001, duas condições avaliadas e comparação indisponível. O painel de tentativa anterior mostra EX-001-C-T01, falta de memória e como consultar o registro antes de nova tentativa. O tempo decorrido é preservado. | [PNG, início, estados e falha](../../Mockups/v02/03-execucao.png) |
| Resultados · `3:440` → `7:888` | 05, 08, 09 | EX-002 distingue a comparação concluída de EX-001. O contexto informa tentativas, semente, origem `dev`, Q comum e denominadores. A faixa de IC mantém a referência a bootstrap pareado por usuário. A seção de exportação explicita caminho, conteúdo autorizado e casos de sucesso e erro. Tabela, gráfico e contrastes conservam os valores ilustrativos. | [PNG, contexto e exportação](../../Mockups/v02/04-resultados.png) |
| Rankings · `3:635` → `7:1086` | 10 | Identificação como subvisão de Resultados do lote EX-002. A instância da tabela, o seletor, a busca, os filtros, a paginação e o retorno a Resultados foram preservados na cópia. | [PNG, subvisão de T04](../../Mockups/v02/05-rankings.png) |
| Arquitetura proposta · `3:786` → `7:1334` | 11, 12, 13 | Painel local e CLI são entradas do motor Python. O texto do motor nomeia o núcleo TensorFlow/Keras. O fluxo de teste separa a relevância do processamento de candidatos e o título MIND-small ganha espaço até a descrição. | [PNG, tecnologia e fluxo do teste](../../Mockups/v02/06-arquitetura.png) |

A pendência 14 foi conferida pelo título do quadro, ID de origem e nome do arquivo. O recorte de Rankings da auditoria continua sendo evidência auxiliar. [Matriz dos 14 itens](../../interfaces/SERN_matriz_fechamento_pendencias_ui_v02.md) · [Inventário da issue #7](../../interfaces/auditoria/SERN_auditoria_mockups_v01.md)

## Verificações

| Verificação | Resultado |
| --- | --- |
| Integridade dos originais | Os seis quadros conservaram IDs, nomes, posições, dimensões e metadados de camadas. Os PNGs exportados antes e depois tiveram os mesmos pixels e o mesmo SHA-256, quadro a quadro. Os arquivos históricos do Git também foram preservados. |
| Editabilidade | A duplicação preservou a árvore editável e as referências das instâncias. Na inspeção final, as seis cópias continham de 123 a 247 camadas, com textos Inter, vetores e instâncias nos controles de condições e Rankings. A faixa de dados fictícios está em todos os quadros e as seis cópias têm 1.440 px de largura. |
| Revisão visual | Leitura dos seis renders em composição e dos trechos alterados. Nenhuma camada visível de primeiro nível ultrapassou seu quadro. A altura aumentou onde entraram seções novas. A arquitetura foi conferida também em prévia reduzida, com espaço entre “small” e a descrição. |
| Protocolo e rastreabilidade | Comparação com RF01–RF12, RNF01–RNF08, UC01–UC06 e UML dos Workers 03 e 04. Preservados os fatores A/B/C/D, os cortes de novembro de 2019, a pontuação do teste sem rótulos, as métricas e comparações por semente e a governança da exportação. RNF05 permanece para a medição de recursos no piloto do TCC II. |
| Interações do protótipo | A API do Figma confirmou os destinos dos cliques de navegação, os atalhos de histórico, a confirmação, a volta de Rankings e os destinos internos de início, falha e exportação. Os links entre as telas apontam para a fileira revisada. O seletor de impressão conserva o popover auxiliar compartilhado e as variantes de tabela continuam vinculadas. |
| Rankings | A impressão `dev / SIM-042` apresenta uma coluna de título comum às quatro posições A–D. As variantes de ordenação por A, B, C e D exibem o mesmo conjunto de cinco títulos e conservam as posições de cada título. As demais páginas informam que o exemplo só contém cinco títulos. |

## Decisões e limites

- EX-001 é o lote em andamento. EX-002 é um exemplo separado e concluído, usado em Resultados e Rankings. IDs de tentativas e manifesto, semente SIM-01, Q e exclusões são ilustrativos. Faixas, sementes definitivas, dimensão e orçamento oficiais seguem a definição prevista no piloto. [Especificação v0.2](../../requisitos/SERN_especificacao_software_requisitos_v02.md)
- Três botões de navegação foram destacados de suas instâncias somente nas cópias para isolar destinos que poderiam ser herdados dos componentes originais. Eles preservam o estilo e o clique, com estados de hover próprios do componente compartilhado ausentes nessas três cópias.
- A ação de exportação abre a demonstração do destino e dos estados. A persistência, o treino, o cálculo de métricas, a exportação efetiva e os ensaios de aceite do software pertencem ao TCC II.
- O navegador da sessão estava indisponível. O encadeamento foi conferido na API do Figma. O teste de cliques em modo Apresentar, incluindo digitação na busca e navegação pelas variantes, permanece pendente.
- Parecer independente do Antigravity pendente. A descrição local do PR e os arquivos versionáveis permitem a conferência do mesmo estado do desenho e das evidências.
