"""S15, Chapter 3, fig:poly-degree-drop.

Two coefficient tables with columns x^3, x^2, x, 1. (a) p = 2x^3 + x - 3 and q = x^2 - x + 5: the sum is
2x^3 + x^2 + 2, degree 3. (b) p and r = -2x^3 + 4x^2 + 1: the x^3 column adds to 0 (shaded), the sum 4x^2 + x - 2
has degree 2.
"""
from mhb.figlib import WIDE, figure, style

p = [2, 0, 1, -3]
q = [0, 1, -1, 5]
r = [-2, 4, 0, 1]
S1 = [a + b for a, b in zip(p, q)]
S2 = [a + b for a, b in zip(p, r)]
assert S1 == [2, 1, 0, 2] and S2 == [0, 4, 1, -2]
HEAD = ["x^3", "x^2", "x", "1"]
CW, RH = 1.0, 0.55


def table(c, rows, names, shade):
    n = len(rows)
    for j in range(5):
        c.segment((j * CW, 0), (j * CW, (n + 1) * RH), color="muted", width=style.CONSTR)
    for i in range(n + 2):
        c.segment((0, i * RH), (4 * CW, i * RH), color="muted" if i not in (0, 1) else "ink",
                  width=style.CONSTR if i not in (0, 1) else style.VECTOR)
    if shade is not None:
        c.region([(shade * CW, 0), ((shade + 1) * CW, 0), ((shade + 1) * CW, (n + 1) * RH),
                  (shade * CW, (n + 1) * RH)], color="accent", k=0.85)
    for j, h in enumerate(HEAD):
        c.label(((j + 0.5) * CW, (n + 0.5) * RH), h, pos="center", size="footnotesize")
    for i, (row, name) in enumerate(zip(rows, names)):
        y = (n - 1 - i + 0.5) * RH
        c.label((-0.15, y), name, pos="left", size="footnotesize")
        for j, v in enumerate(row):
            c.label(((j + 0.5) * CW, y), str(v), pos="center", size="footnotesize",
                    color="accent" if (i == n - 1 and j == (shade if shade is not None else 0)) else "ink")


@figure("s15-poly-degree-drop", size=(WIDE, 1.6), panels=2, alt="Two tables with the columns x cubed, x squared, x and 1. Left: rows for p, q and their sum; the sum has 2 in the x cubed column. Right: rows for p, r and their sum; the x cubed column is shaded and the sum has 0 there.")
def drop(a, b):
    table(a, [p, q, S1], ["p", "q", "p+q"], None)
    a.caption = "degree 3"
    table(b, [p, r, S2], ["p", "r", "p+r"], 0)
    b.caption = "the degree falls to 2"
