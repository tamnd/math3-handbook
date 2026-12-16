"""A4, Chapter 5, fig:pring-monomials. The monomials x^i y^j of total degree at most 4 as points (i, j).

The points with i + j <= 4 fill a triangle. Dashed slanting lines join the points of equal total degree. The program
lists the monomials, checks that there are 15, and that the line of degree d holds d + 1 of them.
"""

from mhb.figlib import HALF, figure

D = 4
MONO = [(i, j) for i in range(D + 1) for j in range(D + 1) if i + j <= D]
assert len(MONO) == 15 == (D + 1) * (D + 2) // 2
for d in range(D + 1):
    assert sum(1 for i, j in MONO if i + j == d) == d + 1


def name(i, j):
    def part(v, e):
        return "" if e == 0 else v if e == 1 else f"{v}^{e}"
    s = part("x", i) + part("y", j)
    return s or "1"


ALT = ("A triangle of 15 dots at the points (i, j) with i + j at most 4, labelled with the monomials 1, x, y, x^2, "
       "xy, y^2 and so on up to x^4, x^3y, x^2y^2, xy^3 and y^4. Dashed slanting lines join the dots of equal total "
       "degree, from 0 at the corner to 4 on the long side.")


@figure("a4-pring-monomials", size=(HALF + 0.6, 2.9), alt=ALT)
def monomials(c):
    c.axes(0, 4.4, 0, 4.4, xlabel="i", ylabel="j", xticks=list(range(D + 1)), yticks=list(range(1, D + 1)))
    for d in range(1, D + 1):
        c.segment((d, 0), (0, d), color="muted", width=0.4, dash="dashed")
    for i, j in MONO:
        c.point((i, j), color="accent", r=2.0)
        c.label((i, j), name(i, j), pos="above right", size="scriptsize", gap=1.5)
