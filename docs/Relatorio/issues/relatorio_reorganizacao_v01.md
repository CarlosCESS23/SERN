# Relatório de reorganização documental do SERN

**Issue #12 · Base `6ac95a0` · 11 de dezembro de 2026.** A base inclui a revisão dos mockups integrada pelo PR #11. A entrega cria o primeiro README da raiz e reorganiza as referências técnicas vigentes com navegação por assunto. [Issue #12](https://github.com/CarlosCESS23/SERN/issues/12) · [Inventário](../../processos/inventario_documental.md)

## README e índice técnico

- O [README principal](../../../README.md) apresenta a finalidade, o desenho fatorial, as métricas, o estado do TCC I e do TCC II, a estrutura dos arquivos e o fluxo de contribuição.
- O [índice técnico](../../README.md) oferece acesso a requisitos, arquitetura, UML, interfaces, metodologia e processos. A metodologia permanece na fonte LaTeX e o índice remete às seções relevantes.

## Movimentações e links

- A especificação v0.2, os casos de uso, a modelagem estrutural, as sequências e a matriz original de rastreabilidade da interface passaram para `docs/`. O inventário registra o caminho de cada documento.
- Foram ajustadas 98 ocorrências de links nos documentos anteriores. Isso inclui destinos de arquivos movidos, referências a artefatos dos Workers, correções de caminhos locais e vínculos históricos fixados por commit.
- Os links dos relatórios para as versões efetivamente usadas da especificação apontam para os snapshots anteriores à reorganização. Os SHA-256 registrados continuam referentes àquelas cópias. O índice técnico oferece a versão navegável com os caminhos atuais. [Snapshots v0.1 e v0.2](../../processos/inventario_documental.md#outras-fontes-e-limites-do-inventário)
- A ordem de trabalho do Worker 01, o PDF consultado e o Parecer V6 foram vinculados aos arquivos versionados equivalentes, conferidos pelo SHA-256. A metodologia histórica citada tem a mesma impressão digital da fonte no commit `047683c`. A referência ao TalentHire aponta para a cópia versionada.
- A exportação local sem extensão, o relatório de inspeção, os ZIPs MIND-small, o briefing visual e o texto de planejamento permanecem identificados nas citações. Seus arquivos estão indisponíveis no checkout, por isso as citações aparecem como texto. A exportação acadêmica de nome parecido em `monografia/` tem SHA-256 diferente do arquivo local citado.

## Documentos e artefatos preservados

A versão v0.1 dos requisitos e os relatórios dos Workers permanecem em seus diretórios. Os procedimentos de trabalho ficam em `.agents/`. UML, mockups, referências, monografia e demais arquivos não Markdown conservam seus caminhos. As versões de origem dos documentos movidos são recuperáveis pelo histórico do Git.

## Verificações

| Verificação | Evidência |
| --- | --- |
| Cobertura do inventário | Comparação com `git ls-tree -r --name-only 6ac95a0` confirma os 23 caminhos Markdown da base. As cinco referências movidas são acessíveis pelo índice. |
| Conteúdo e escopo | Comparação em Python do texto dos 23 documentos da base após normalizar a sintaxe de links. Os 12 RF e os 8 RNF foram conferidos. Os caminhos dos 76 artefatos não Markdown e os guias operacionais foram comparados com a base. |
| Links e âncoras | Foram conferidos 305 links locais e 14 referências fixadas por commit. A base tinha 28 ocorrências de links com destinos locais indisponíveis. A versão reorganizada passou sem links locais inválidos. |
| Rastreabilidade e integridade | Comparação de sete hashes históricos, revisão do diff com detecção de renomes e `git diff --check`. |

## Limitações e pendências

O inventário cobre os documentos e pareceres identificáveis na base. Os entregáveis do Worker 06 e o parecer independente da issue #12 permanecem pendentes. A checagem automática valida destinos do repositório e seus snapshots. A disponibilidade dos sites externos e as permissões de acesso do Figma dependem do ambiente do leitor.
