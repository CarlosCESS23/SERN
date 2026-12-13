# Compilação da monografia

## Dependências

Use Python 3, TeX Live com `latexmk`, XeLaTeX, BibTeX, o pacote `abntex2`, suporte ao português no `babel`, os pacotes LaTeX de `monografia/main.tex` e a fonte Liberation Sans. `pdfinfo` e `pdftotext`, do Poppler, são úteis para conferir o PDF. Verifique a instalação com `latexmk -v`, `xelatex --version`, `bibtex --version`, `kpsewhich abntex2-options.bib` e `fc-match 'Liberation Sans'`.

## Comando

Na raiz do repositório, execute:

```bash
python3 docs/processos/compilar_monografia.py
```

O comando cria um diretório temporário novo para o PDF e os auxiliares e imprime o caminho. Abra `main.pdf` nesse diretório. A compilação usa `latexmk -norc -xelatex -halt-on-error -outdir=<diretório> main.tex` a partir de `monografia/`. O PDF já existente no projeto e os auxiliares do usuário são preservados.

## Diagnóstico do BibTeX

Em uma cópia de `monografia/` contendo apenas os fontes, a bibliografia e as figuras, execute `latexmk -xelatex main.tex`. No TeX Live 2026 usado na Issue #16, o BibTeX retornou `Repeated entry---line 11 of file abntex2-options.bib`, e o `latexmk` terminou com código 12. O caminho resolvido era `/usr/share/texlive/texmf-dist/bibtex/bib/abntex2/abntex2-options.bib`. Para conferir as duas entradas, rode:

```bash
grep -in 'abnt-cite-style=authoryear' "$(kpsewhich abntex2-options.bib)"
```

O BibTeX trata as chaves `abnt-cite-style=AUTHORYEAR` e `abnt-cite-style=AuthorYEAR` como iguais. A primeira define `(AUTHOR, YEAR)` e a segunda define `(Author, YEAR)`, opção escolhida explicitamente em `main.tex`. No Fedora 45, a versão disponível no catálogo já era a instalada (`texlive-abntex2-svn49248-4.fc45`), com a colisão presente.

## Contorno local

Quando encontra esse par, o [script](compilar_monografia.py) cria uma cópia temporária do arquivo de opções e retira apenas a entrada `AUTHORYEAR`. O `BIBINPUTS` do processo de compilação prioriza essa cópia e preserva a busca restante do BibTeX. As demais opções, o estilo `abntex2-alf.bst` e `referencias.bib` continuam em uso. Um arquivo de opções sem a colisão é usado diretamente. Se as entradas conflitantes divergirem do par conhecido, o script informa a divergência para inspeção.

O procedimento resolve a compilação local enquanto o pacote distribuído contiver a colisão. Uma atualização do pacote só substitui o contorno após passar pelo comando padrão em uma cópia limpa. Versões de TeX Live, fontes e pacotes podem alterar a paginação e emitir avisos diferentes.

## Como conferir o resultado

No diretório de saída impresso pelo comando, execute:

```bash
pdfinfo main.pdf
grep -c '\\bibitem' main.bbl
grep -Ei 'Repeated entry|There (was|were).*error message' main.blg
grep -Ei 'undefined|Label\(s\) may have changed|^!' main.log
```

O PDF deve existir, `main.blg` deve registrar o processamento de `referencias.bib` e a busca por erros, citações ou referências indefinidas deve ficar vazia. Na validação da Issue #16, o procedimento gerou 66 páginas e 25 referências bibliográficas. Os detalhes da execução constam no [relatório de saneamento](../Relatorio/issues/relatorio-saneamento-ressalvas-sern.md#compilação-latex).
