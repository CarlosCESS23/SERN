#!/usr/bin/env python3
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


OPTIONS_FILE = "abntex2-options.bib"
STYLE_KEY = re.compile(
    rb"(?im)^[ \t]*@ABNT-options[ \t]*\{[ \t]*(abnt-cite-style=authoryear)[ \t]*,"
)


def compatible_options(contents):
    keys = [match[1] for match in STYLE_KEY.finditer(contents)]
    if len(keys) < 2:
        return contents

    # BibTeX treats these keys as equal. main.tex requests the AuthorYEAR value.
    if sorted(keys) != [b"abnt-cite-style=AUTHORYEAR", b"abnt-cite-style=AuthorYEAR"]:
        raise ValueError(f"Colisão inesperada em {OPTIONS_FILE}. Confira as opções do pacote.")

    def entry(case, value):
        return re.compile(
            rb'(?m)^@ABNT-options\{abnt-cite-style=' + case + rb',[ \t]*\r?\n'
            rb'[ \t]*abnt-cite-style="' + re.escape(value) + rb'",[ \t]*\r?\n'
            rb'[ \t]*key="aaaa"\}[ \t]*(?:\r?\n|$)'
        )

    uppercase = entry(b"AUTHORYEAR", b"(AUTHOR, YEAR)")
    if not uppercase.search(contents) or not entry(b"AuthorYEAR", b"(Author, YEAR)").search(contents):
        raise ValueError(f"Entradas divergentes em {OPTIONS_FILE}. Confira as opções do pacote.")

    return uppercase.sub(b"", contents, count=1)


def main():
    monograph = Path(__file__).resolve().parents[2] / "monografia"
    resolved = subprocess.check_output(
        ["kpsewhich", OPTIONS_FILE], cwd=monograph, text=True
    ).strip()
    options = monograph / resolved
    contents = options.read_bytes()
    compatible = compatible_options(contents)
    output = Path(tempfile.mkdtemp(prefix="sern-latex-")).resolve()
    env = os.environ.copy()

    print(f"Opções do abnTeX2 em {options}", flush=True)
    print(f"Saída da compilação em {output}", flush=True)
    if compatible != contents:
        overlay = output / "bib-compat"
        overlay.mkdir()
        (overlay / OPTIONS_FILE).write_bytes(compatible)
        env["BIBINPUTS"] = f"{overlay}{os.pathsep}{env.get('BIBINPUTS', '')}"
        print("Contorno BIBINPUTS aplicado somente a esta compilação.", flush=True)

    return subprocess.run(
        ["latexmk", "-norc", "-xelatex", "-halt-on-error", f"-outdir={output}", "main.tex"],
        cwd=monograph,
        env=env,
    ).returncode


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, subprocess.CalledProcessError, ValueError) as error:
        sys.exit(f"Falha na preparação da compilação. {error}")
