"""F7, Chapter 2, fig:stlc-numerals. The tables of add, mul and zero on the Church numerals 0 to 3.

f7stlc.check gives the typed terms the types N → N → N and N → N, with N = (o → o) → o → o. The program erases the
types, applies the terms to the numerals with f7kit, reduces in normal order and reads off the numeral, as the Go
example that prints the three tables does: m + n, m · n, and 1 at 0 and 0 elsewhere.
"""

from f7kit import parse, reduce
from f7stlc import check, parse_typed, show_typed, stex, ty_show

from mhb.figlib import FULL, figure

TERMS = {
    "add": "λm:N.λn:N.λf:o→o.λx:o.mf(nfx)",
    "mul": "λm:N.λn:N.λf:o→o.m(nf)",
    "zero": "λn:N.λf:o→o.λx:o.n(λy:o.x)(fx)",
}
N = "(o → o) → o → o"
TYPES = {k: ty_show(check((), parse_typed(v))["type"]) for k, v in TERMS.items()}
assert TYPES == {"add": f"({N}) → ({N}) → {N}", "mul": f"({N}) → ({N}) → {N}", "zero": f"({N}) → {N}"}
UNTYPED = {k: show_typed(parse_typed(v), types=False) for k, v in TERMS.items()}


def church(n):
    return "(λf.λx." + "f(" * n + "x" + ")" * n + ")"


def value(t):
    trace, done = reduce("normal", t, 200)
    assert done
    t = trace[-1]
    assert t[0] == "lam" and t[1][0] == "lam"
    b, n = t[1][1], 0
    while b[0] == "app":
        assert b[1][:2] == ("var", 1)
        b, n = b[2], n + 1
    assert b[:2] == ("var", 0)
    return n


R = range(4)
ADD = [[value(parse(f"({UNTYPED['add']}){church(m)}{church(n)}")) for n in R] for m in R]
MUL = [[value(parse(f"({UNTYPED['mul']}){church(m)}{church(n)}")) for n in R] for m in R]
ZERO = [[value(parse(f"({UNTYPED['zero']}){church(n)}")) for n in R]]
assert ADD == [[m + n for n in R] for m in R]
assert MUL == [[m * n for n in R] for m in R]
assert ZERO == [[1, 0, 0, 0]]

H = 1.75
CELL, ROWH = 0.27, 0.22
ALT = ("Three tables. Left, m plus n for m and n from 0 to 3: rows 0 1 2 3, 1 2 3 4, 2 3 4 5, 3 4 5 6. Middle, m "
       "times n: rows 0 0 0 0, 0 1 2 3, 0 2 4 6, 0 3 6 9. Right, zero applied to n: 1 0 0 0. Below each table the "
       "term that computes it, with its types left out: lambda m lambda n lambda f lambda x dot m f (n f x); "
       "lambda m lambda n lambda f dot m (n f); lambda n lambda f lambda x dot n (lambda y dot x)(f x).")


def table(c, x0, top, title, rows, row_names, term, corner):
    xm = x0 + 2.5 * CELL
    c.label((xm, top), title, pos="center", size="footnotesize")
    y = top - 0.25
    for j in R:
        c.label((x0 + (j + 1.5) * CELL, y), str(j), pos="center", size="footnotesize", color="muted")
    c.label((x0 + 0.5 * CELL, y), corner, pos="center", size="scriptsize", color="muted")
    c.segment((x0 + 0.05, y - ROWH / 2), (x0 + 5 * CELL, y - ROWH / 2), color="light", width=0.5)
    c.segment((x0 + CELL, y + ROWH / 2), (x0 + CELL, y - ROWH * (len(rows) + 0.5)), color="light", width=0.5)
    for i, row in enumerate(rows):
        yy = y - ROWH * (i + 1)
        c.label((x0 + 0.5 * CELL, yy), row_names[i], pos="center", size="footnotesize", color="muted")
        for j, v in enumerate(row):
            c.label((x0 + (j + 1.5) * CELL, yy), str(v), pos="center", size="footnotesize")
    c.label((xm, 0.1), stex(term), pos="center", size="footnotesize", color="accent")


@figure("f7-stlc-numerals", size=(FULL, H), alt=ALT)
def numerals(c):
    c.view(0, FULL, 0, H)
    top = H - 0.12
    table(c, 0.1, top, "m + n", ADD, ["0", "1", "2", "3"], UNTYPED["add"], r"m \backslash n")
    table(c, 1.95, top, r"m \cdot n", MUL, ["0", "1", "2", "3"], UNTYPED["mul"], r"m \backslash n")
    table(c, 3.8, top, r"\mathit{zero}\ n", ZERO, [""], UNTYPED["zero"], "n")
