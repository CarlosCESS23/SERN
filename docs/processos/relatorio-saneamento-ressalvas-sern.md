# Saneamento das ressalvas da Engenharia de Software do SERN

**12/12/2026 · [Issue #16](https://github.com/CarlosCESS23/SERN/issues/16).** A branch `docs/16-saneamento-final-sern` partiu da `main` sincronizada por fast-forward em `f332852b05a4f0469b6f0a488c5a2fc02535cab0` (PR #15). A referência da revisão é o relatório local de encerramento do Antigravity de 12/12/2026.

| Ressalva | Estado anterior | Ação realizada | Evidência | Estado final |
| --- | --- | --- | --- | --- |
| Referência visual da matriz | Mockups v0.1 usados na síntese | Atualizadas as 20 linhas para a referência v0.2 e recalculada a cobertura | [Matriz consolidada](../../workers/worker6/resultados/SERN_matriz_rastreabilidade_final_v01.md#leitura-da-cobertura) | Resolvida |
| Verificação dos casos de uso | Vínculos de UC em AR | Aplicada a verificação independente de UC01–UC06. RF08, RNF02 e RNF07 têm justificativa individual para interface NA | [Casos de uso](../uml/SERN_casos_de_uso_especificacoes_v01.md) e auditoria §§ 1, 2.2 e 2.5 | Resolvida |
| SW-07 e PRJ-04 | Revisões documentais apresentadas como pendentes | Atualizadas as evidências da auditoria e conferida a pontuação dos 34 registros | [Matriz de riscos](../../workers/worker6/resultados/SERN_matriz_riscos_v01.md#evidências-de-sw-07-e-prj-04) | Resolvida |
| LAC-01 a LAC-07 | Encaminhamentos propostos com base na referência histórica | Consolidados os estados documentais das sete lacunas, com vínculos para os PNGs e para as decisões do TCC II | [Relatório de lacunas](../../workers/worker6/resultados/SERN_relatorio_lacunas_v01.md) | Resolvida |
| Geometria e camadas do Figma | Conferência registrada nas exportações da Issue #10 | Lidos os 12 frames no arquivo oficial, reexportados os PNGs e conferidos textos, vetores e instâncias | [Evidência dos frames](#figma) | Resolvida |
| Navegação em Apresentar | Destinos registrados na revisão anterior | Conferidos destinos, variantes e vínculos internos pela API. Navegador indisponível para executar cliques | [Conferência e roteiro](#interações-do-protótipo) | Aguardando verificação manual |
| Compilação LaTeX | Colisão no BibTeX 0.99e | Reproduzida a falha e validado o contorno local com `BIBINPUTS` | [Compilação LaTeX](#compilação-latex) | Resolvida por procedimento reproduzível |
| Total na auditoria § 2.2 | O texto informa 16, com 17 itens enumerados | Confirmados 13 P e 4 N na matriz de origem. O pedido de retificação ao Antigravity está no pacote local de revisão | [Recontagem](#recontagem-da-auditoria) | Não resolvida |

## Recontagem da auditoria

Na matriz original de `f332852`, a coluna **Tela de referência e revisão** registra:

- **P (13):** RF01, RF03–RF07, RF09–RF11, RNF01, RNF03, RNF05 e RNF06.
- **N (4):** RF02, RF12, RNF04 e RNF08.
- **NA (3):** RF08, RNF02 e RNF07.

A união de P e N coincide exatamente com `RF01–RF07`, `RF09–RF12`, `RNF01`, `RNF03–RNF06` e `RNF08`, enumerados na auditoria. O total correto é **17 de 20**. A correção solicitada ao Antigravity é trocar **16** por **17** na § 2.2 ou emitir uma nota de retificação vinculada a essa seção. O parecer histórico permanece preservado. [Matriz original no PR #15](https://github.com/CarlosCESS23/SERN/blob/f332852b05a4f0469b6f0a488c5a2fc02535cab0/workers/worker6/resultados/SERN_matriz_rastreabilidade_final_v01.md)

## Figma

A API autenticada do Figma retornou os 12 frames da página `0:1`. Todos têm 1.440 px de largura, com originais em `y=0`, cópias com prefixo `REVISADO` em `y=1480` e mesmo X por par. O menor intervalo entre as fileiras é 470 px, e o intervalo horizontal entre quadros é 64 px. As 12 reexportações coincidiram em tamanho e FNV-1a de 32 bits com os PNGs do Git. Os originais foram comparados às capturas integrais `revisados/antes/`. [Arquivo oficial](https://www.figma.com/design/GVVTs8AxIAo8tAJcEnh9l0/Sem-t%C3%ADtulo?node-id=0-1) · [Dimensões, evidências visuais e SHA-256 da Issue #10](../../workers/worker5/resultados/SERN_comparativo_antes_depois_v01.md)

| Visão | Original → revisado | X (px) | Altura original → revisada (px) | Textos originais → revisados | Vetores originais → revisados |
| --- | --- | ---: | ---: | ---: | ---: |
| Visão geral | `3:2` → `7:408` | 0 | 1.000 → 1.053 | 50 → 72 | 21 → 21 |
| Configuração | `3:131` → `7:540` | 1.504 | 1.000 → 1.222 | 57 → 72 | 29 → 27 |
| Execução | `3:266` → `7:702` | 3.008 | 1.000 → 1.100 | 80 → 83 | 21 → 21 |
| Resultados | `3:440` → `7:888` | 4.512 | 1.000 → 1.229 | 89 → 101 | 20 → 20 |
| Rankings | `3:635` → `7:1086` | 6.016 | 1.010 → 1.010 | 122 → 122 | 23 → 23 |
| Arquitetura | `3:786` → `7:1334` | 7.520 | 1.000 → 1.096 | 26 → 37 | 25 → 26 |

As quatro instâncias das condições em Configuração e a instância da tabela de Rankings mantêm os mesmos componentes principais dos originais. O comparativo da Issue #10 registra o destacamento de botões nas cópias para isolar a navegação. As faixas de dados fictícios estão nos 12 frames, e as reexportações reproduzem a identidade visual vigente. Nenhuma edição foi feita no Figma durante esta análise. As leituras estão em `.ai-review/issue-16/figma-evidencias.json`, no pacote local de revisão.

### Interações do protótipo

A API mostrou **39 ações de navegação** nos seis frames revisados, todas com destino revisado. O seletor de impressão abre o popover compartilhado `3:946`, com fechamento de overlay. As variantes compartilhadas das condições e da tabela consultadas mudam o estado do componente. As três ações de rolagem apontam para seções do frame de origem. A inspeção de ligações foi executada. Os cliques em **Apresentar** ficaram **não executados** porque o host do navegador estava indisponível.

Abra [REVISADO — Visão geral](https://www.figma.com/design/GVVTs8AxIAo8tAJcEnh9l0/Sem-t%C3%ADtulo?node-id=7-408), selecione o frame `7:408` no editor e inicie **Apresentar** a partir da seleção. A API retornou uma lista vazia de pontos de partida salvos na página. Em modo Apresentar, percorra cada linha e confira se a tela exibida pertence à fileira revisada.

| Teste de clique | Evidência via API e resultado esperado no modo Apresentar | Modo Apresentar |
| --- | --- | --- |
| Visão geral → Configuração → Execução → Resultados | Barra lateral liga `7:408`, `7:540`, `7:702` e `7:888`. Atalhos do histórico abrem registro em Execução e resultados de EX-002 | Não executado |
| Configurar experimento e confirmar | Botão abre `7:540`. Alternar A–D muda variantes. **Confirmar configuração** abre `7:702` | Não executado |
| Iniciar execução e consultar falha | **Iniciar execução** rola a `7:782`. **Ver registro da falha** rola a `8:342`, ambos dentro de Execução | Não executado |
| Abrir Rankings e selecionar impressão | **Inspecionar rankings** abre `7:1086`. O seletor abre `3:946` e o fechamento mantém Rankings | Não executado |
| Testar variantes e paginação | Alternar filtros de condição/clique e itens por página. Acionar **2**, **3** e **›** para conferir as variantes demonstrativas. Registrar o comportamento da busca sem exigir um filtro de dados em tempo real | Não executado |
| Voltar aos Resultados | **Voltar aos resultados** vai a `7:888` | Não executado |
| Exportar evidências | Botão rola até `8:356`, com destino local e estados ilustrativos | Não executado |
| Abrir Arquitetura e voltar às demais visões | Barra lateral abre `7:1334` e permite voltar à Visão geral e às demais cópias | Não executado |
| Executar o SERN ou exportar um pacote real | Ações pertencem ao software do TCC II | Não aplicável ao protótipo |

Para fechar a ressalva, registrar o resultado de cada linha e compartilhar o link da apresentação e uma gravação ou capturas dos destinos percorridos para a revisão independente.

## Compilação LaTeX

Ambiente Fedora 45, TeX Live 2026, XeTeX `0.999998`, BibTeX `0.99e`, Kpathsea `6.4.2` e latexmk `4.89`. `kpsewhich abntex2-options.bib` resolveu o arquivo de `/usr/share/texlive/texmf-dist/bibtex/bib/abntex2/`. A versão instalada do pacote era `svn49248-4.fc45`, igual à versão disponível no catálogo consultado.

| Teste | Comando | Resultado |
| --- | --- | --- |
| Linha de base com fontes limpos | `latexmk -xelatex main.tex` | Código 12. BibTeX registrou `Repeated entry` na linha 11 de `abntex2-options.bib` |
| Contorno com fontes limpos | `python3 docs/processos/compilar_monografia.py` | Código 0. PDF A4 de 66 páginas. A cópia temporária removeu somente a entrada `AUTHORYEAR`, conservando a `AuthorYEAR` e as demais opções |
| Arquivo de opções já sem a colisão | `BIBINPUTS=<diretório-com-opções-sem-colisão>: python3 docs/processos/compilar_monografia.py` | Código 0 e 66 páginas. O script compilou sem gerar nova cópia de compatibilidade |
| Bibliografia e referências cruzadas | `pdfinfo main.pdf`, inspeção de `main.aux`, `main.bbl`, `main.blg` e `main.log`, extração com `pdftotext` | 25 chaves bibliográficas e 28 destinos de referências cruzadas conferidos. Nenhuma citação ou referência indefinida no log final e nenhum erro de BibTeX. As duas compilações bem-sucedidas produziram texto extraído e `.bbl` idênticos |

O PDF foi gerado com `abntex2-alf.bst` e os fontes acadêmicos da base. Permaneceram avisos de versão e de depreciação do LaTeX, avisos tipográficos e um aviso de objeto de página do `xdvipdfmx`. O contorno tem escopo de processo e nenhum arquivo do TeX Live foi modificado. [Guia de reprodução](compilacao_monografia.md)

## Verificação da entrega documental

- Conferidos RF01–RF12, RNF01–RNF08 e seus 20 critérios de aceite, além dos vínculos UC01–UC06. A matriz registra 20/20 de cobertura documental, 13/17 de cobertura visual estática completa, 4/17 parciais e 3/20 sem tela aplicável.
- Recalculados os 34 produtos P × I com a escala vigente e conferida a correspondência com os 34 controles. A base e a entrega mantêm as mesmas notas e prioridades.
- Conferidos os seis PNGs revisados, as seis capturas integrais originais e os sete PNGs do commit `b3ca4a7`. Os fontes acadêmicos, requisitos, casos de uso, UML e imagens versionadas foram comparados com a base da branch.
- Validados 382 links relativos dos seis Markdown alterados e inspecionado o diff em relação a `f332852`, incluindo as alterações commitadas.
