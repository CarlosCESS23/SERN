# Migração da documentação técnica do SERN

A [Issue #24](https://github.com/CarlosCESS23/SERN/issues/24) descontinuou a estrutura por Workers e consolidou os artefatos técnicos em `docs/`. A migração partiu da `main` em `341ef3836a6be25409b647cea0582e9f3fb8e6dc`, que inclui o PR #23 da Issue #22. A branch local da entrega é `docs/24-reorganizar-documentacao-docs`.

## Entregáveis e decisões

- `bed0a40` registra a movimentação pura via `git mv`. Foram migrados 56 arquivos de `workers/` e realocados oito arquivos que já estavam em `docs/`. Todos preservaram seus nomes e bytes nesse commit.
- `c9f1c2b` atualiza os índices, os destinos e as âncoras dos links internos e os seis caminhos de mockups no LaTeX. Treze ocorrências de âncoras que ficaram fora da numeração após a Issue #22 foram direcionadas aos trechos correspondentes.
- O [inventário documental](../../processos/inventario_documental.md#mapeamento-da-migração-da-issue-24) lista cada origem e destino. O [índice técnico](../../README.md) aponta para os diagramas de casos de uso, classes e sequências, os mockups, a documentação de qualidade e os relatórios.
- Os seis mockups vigentes são carregados de [`docs/Mockups/v02/`](../../Mockups/v02/). As capturas históricas estão em [Figma antes da revisão](../../Mockups/historico/figma-antes/) e [originais v0.1](../../Mockups/historico/v01-originais/). As instruções e os relatórios dos Workers foram arquivados em [`docs/Relatorio/historico-workers/`](../historico-workers/).
- A monografia permanece editável em [`monografia/main.tex`](../../../monografia/main.tex). O [procedimento de compilação](../../processos/compilacao_monografia.md) e seu utilitário permanecem em `docs/processos/`.

## Critérios de aceite e evidências

| Critério | Verificação e resultado |
| --- | --- |
| Estrutura e histórico | `git diff --find-renames=100% --name-status 341ef38 bed0a40` identificou 64 renomes `R100`. `git log --follow` recuperou histórico anterior ao renome para os 64 destinos. `git ls-files -- workers/` ficou vazio e o diretório foi removido do checkout após a movimentação. |
| Integridade dos artefatos | A comparação SHA-256 entre os blobs da base e os destinos finais confirmou os 19 PNGs, 15 SVGs e 5 PUMLs byte a byte. Os 15 SVGs também passaram por leitura XML. |
| Navegação e referências históricas | A verificação automatizada cobriu 923 links relativos e 229 âncoras em 33 Markdown, com zero ocorrências inválidas. Os destinos correspondem a arquivos ou diretórios da entrega. Os títulos Markdown e intervalos de linhas foram conferidos. As 15 URLs históricas fixadas por SHA continuam idênticas e seus blobs existem no Git local. A busca nos arquivos do escopo confirmou a ausência de caminhos ativos para `workers/`. |
| Dependências PlantUML | O verificador encontrou 11 diretivas `!includesub` com arquivo de destino e bloco `estilo` no mesmo diretório. A fonte de classes referencia seu próprio bloco em quatro vistas. As sequências de treino e avaliação compartilham o bloco de treino em sete vistas. |
| Limite das alterações acadêmicas | A comparação com a base confirmou a substituição dos seis prefixos em [interfaces.tex](../../../monografia/analise-projeto/interfaces.tex), com igualdade de todos os demais bytes desse arquivo. O restante de `monografia/`, as figuras conceituais, os PDFs vetoriais e `referencias/` permaneceram na base aprovada. |
| Compilação reproduzível | `python3 docs/processos/compilar_monografia.py` retornou código 0 antes e depois da migração. `pdfinfo` contou 95 páginas e `main.bbl` continha 22 `\bibitem`. Os logs finais registraram zero erros de BibTeX, avisos `Overfull`, citações ou referências cruzadas indefinidas. `main.fls` registrou os seis PNGs nos novos caminhos. |
| Equivalência do PDF | `pdftotext -layout` produziu texto idêntico para toda a monografia antes e depois. `pdftoppm` também produziu imagens idênticas a 96 dpi nas folhas físicas 50–52, que contêm os seis mockups. |
| Escopo e entrega | O diff foi verificado com `git diff --check`. A entrega versionada se limita às movimentações, à navegação, aos seis caminhos LaTeX, ao inventário e a este relatório. O material de pré-review e seus logs ficam sob `.ai-review/issue-24/`, coberto pela regra `/.ai-review/` no exclude local. |

## Reprodução das verificações

Na raiz do repositório, o diff da movimentação e o histórico de um destino podem ser verificados com os comandos abaixo.

```bash
git diff --find-renames=100% --stat 341ef38 bed0a40
git log --follow -- docs/uml/DiagramSequencial/SERN_sequencia_avaliacao_v01.puml
git diff --check 341ef38..HEAD
python3 docs/processos/compilar_monografia.py
```

O utilitário imprime o diretório temporário de compilação. Nele, `pdfinfo main.pdf` informa a paginação, `rg -c '^\\bibitem' main.bbl` conta as referências e `rg '^INPUT ../docs/Mockups/v02/' main.fls` lista as capturas carregadas. Os logs das duas compilações, o manifesto com os hashes e os scripts de conferência estão no material local de pré-review.

## Limitações e pendências

O executável PlantUML e um JAR local estavam indisponíveis. A validação de `!includesub` foi estática, com conferência dos SVGs existentes e de seus hashes. A auditoria de navegação cobre os destinos do repositório e as âncoras locais. Serviços externos e permissões do Figma ficaram fora dessa verificação.

As duas alterações locais preexistentes em `.agents/` foram conferidas por SHA-256 e ficaram fora dos commits. A migração preservou os artefatos e produziu uma monografia equivalente à base nos testes executados. A entrega está pronta para o pré-review independente do Antigravity.
