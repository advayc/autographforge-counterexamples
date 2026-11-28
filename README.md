# AutoGraphForge Counterexamples

Short, machine-checked disproofs of two lesser-known AutoGraphForge graph-invariant conjectures (`fe71fb58`, `991e8e84`).

## One-liners

```
K7 + 8-vertex tail: b(G) = 4 > 3 = Slater(G) + 1
AutoGraphForge conjecture fe71fb58 is false
```

```
5-arm double-leaf tree: gamma_P = 5 > 4 = 3b - 5
AutoGraphForge conjecture 991e8e84 is false
```

## Run

```bash
python3 burning_counterexample.py
python3 check_autographforge.py
```

No dependencies beyond Python 3.

## Writeup

- PDF: [`writeup.pdf`](writeup.pdf)
- Source: [`writeup.tex`](writeup.tex)

```bash
tectonic writeup.tex
# or: pdflatex writeup.tex
```

## Sources

- [AutoGraphForge audit table](https://github.com/JanPastorek/AutoGraphForge/blob/4d1a8afc99447cacd2328cca20e47b6493e8dbc5/2026_ITAT_paper/tab_audit.tex#L21)
- [Survivor list](https://github.com/JanPastorek/AutoGraphForge/blob/4d1a8afc99447cacd2328cca20e47b6493e8dbc5/results/survivors_by_touch_normalised.txt)
