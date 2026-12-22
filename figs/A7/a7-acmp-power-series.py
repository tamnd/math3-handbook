"""A7, Chapter 8, fig:acmp-power-series. The truncations of 1/(1 - x) as points of the tower k[x]/(x^n).

The program checks that (1 - x)(1 + x + ... + x^(n-1)) = 1 - x^n, and that each truncation is the one above it without
its highest term.
"""

from mhb.figlib import WIDE, figure, tint

N = 4


def times(f, g):
    h = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i + j] += a * b
    return h


TRUNC = {n: [1] * n for n in range(1, N + 1)}
assert all(times([1, -1], TRUNC[n]) == [1] + [0] * (n - 1) + [-1] for n in TRUNC)   # 1 - x^n
assert all(TRUNC[n + 1][:n] == TRUNC[n] for n in range(1, N))


def term(i):
    return ["1", "x"][i] if i < 2 else f"x^{i}"


ALT = ("Five horizontal lines, one above the other. The four lower ones are k[x]/(x), k[x]/(x^2), k[x]/(x^3) and "
       "k[x]/(x^4), with dots labeled 1, 1 + x, 1 + x + x^2 and 1 + x + x^2 + x^3. The top line is k[[x]], with a dot "
       "labeled 1/(1 - x). Arrows go down from each dot to the next.")
COL = "accent"
DY = 0.55


@figure("a7-acmp-power-series", size=(WIDE * 0.95, 2.6), alt=ALT)
def series(c):
    top = (N + 0.75) * DY
    x0, x1, xp = 0.0, 3.2, 0.5
    for n in range(1, N + 1):
        y = (n - 1) * DY
        c.segment((x0, y), (x1, y), color=tint(COL, 0.6), width=1.0)
        c.label((x0 - 0.1, y), "k[x]/(x)" if n == 1 else f"k[x]/(x^{n})", pos="left", size="footnotesize")
        c.point((xp, y), " + ".join(term(i) for i in range(n)), pos="above right", color=COL, size="footnotesize", r=2.2)
        if n > 1:
            c.arrow((xp, y - 0.06), (xp, y - DY + 0.08), color=COL, width=0.7)
    c.segment((x0, top), (x1, top), color=COL, width=1.4)
    c.label((x0 - 0.1, top), "k[[x]]", pos="left", size="footnotesize")
    c.point((xp, top), r"1 + x + x^2 + x^3 + \cdots = 1/(1 - x)", pos="above right", color=COL, size="footnotesize", r=2.6)
    c.arrow((xp, top - 0.07), (xp, top - 0.36), color=COL, width=0.7)
    c.label((xp, top - 0.5), r"\vdots", pos="center", size="footnotesize", color=COL)
    c.arrow((xp, top - 0.68), (xp, (N - 1) * DY + 0.08), color=COL, width=0.7)
