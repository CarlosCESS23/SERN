# SERN — Sistema Experimental de Recomendação de Notícias

O SERN é o software experimental proposto no trabalho de conclusão de curso *Contribuição do Contexto e do Conhecimento Semântico-Relacional na Recomendação de Itens: uma Avaliação Experimental 2 × 2*. Foi projetado como uma ferramenta local para o pesquisador configurar, acompanhar e examinar experimentos de recomendação de notícias com a base MIND-small.

## O que o experimento investiga

O experimento mede como a hora registrada da impressão e as relações entre notícias e entidades afetam a ordenação. Cada condição reordena retrospectivamente a mesma lista de notícias já expostas naquela impressão.

| Condição | Histórico | Hora da impressão | Relações notícia–entidade |
| --- | --- | --- | --- |
| A | ✓ | — | — |
| B | ✓ | ✓ | — |
| C | ✓ | — | ✓ |
| D | ✓ | ✓ | ✓ |

O protocolo separa treino, validação e teste no tempo. No teste, os rótulos de clique entram somente no cálculo das métricas, após a pontuação e a ordenação. A métrica principal é **NDCG@10**, com **Recall@10** como complementar. [Metodologia experimental](docs/README.md#metodologia-experimental)

## Estado do projeto

O **TCC I** reúne a monografia, a especificação v0.2, a arquitetura, os diagramas UML e os mockups. Os dados e as métricas mostrados nos mockups são ilustrativos.

O **TCC II** prevê a implementação e avaliação do motor em Python com TensorFlow/Keras, acionável por linha de comando, e a integração do painel local, com Streamlit como preferência. O treinamento e os resultados experimentais pertencem a essa etapa. [Arquitetura proposta](docs/arquitetura/SERN_modelagem_estrutural_v01.md)

## Documentação

- [Índice da documentação técnica](docs/README.md)
- [Especificação v0.2 e requisitos RF/RNF](docs/requisitos/SERN_especificacao_software_requisitos_v02.md)
- [Casos de uso e diagramas UML](docs/README.md#uml-e-casos-de-uso)
- [Interfaces e mockups revisados](docs/README.md#interfaces-e-mockups)
- [Riscos, rastreabilidade e lacunas](docs/README.md#riscos-rastreabilidade-e-lacunas)
- [Relatórios das issues](docs/Relatorio/issues/)
- [Fonte LaTeX da monografia](monografia/main.tex) e [guia de compilação](docs/processos/compilacao_monografia.md)
- [Processos e inventário documental](docs/README.md#processos)

## Estrutura do repositório

| Caminho | Conteúdo |
| --- | --- |
| [`docs/`](docs/) | Requisitos, arquitetura, UML, interfaces, mockups, qualidade, relatórios e processos. |
| [`monografia/`](monografia/) | Fonte LaTeX, figuras, bibliografia e versões em PDF do TCC. |
| [`referencias/`](referencias/) | Parecer V6 do orientador e trabalho usado como referência de organização. |
| [`.agents/`](.agents/) | Orientações aos agentes e procedimento de revisão independente. |

As contribuições partem de uma issue e usam uma branch própria. O guia descreve o fluxo de desenvolvimento, pré-revisão e integração. [Guia GitFlow](.agents/Skill/GUIA_GITFLOW_AGENTES.md)
