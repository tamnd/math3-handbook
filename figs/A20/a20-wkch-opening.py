"""A20, Chapter 7, fig:wkch-opening. The degrees (a, b) with a + b <= 12 for affine sl2: the positive roots, one for
each factor of the product, and the terms rho - w(rho) of the sum, with the signs (-1)^l(w). Checked: the product of
the 18 factors of height <= 12 equals the sum in every degree of height <= 12, the sum has 7 terms, and the terms lie
on the parabola (a - b)^2 = a + b."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

A = ((2, -2), (-2, 2))
H = 12


def mul(p, q):
    r = {}
    for (a, b), x in p.items():
        for (c, d), y in q.items():
            if a + b + c + d <= H:
                r[a + c, b + d] = r.get((a + c, b + d), 0) + x * y
    return {k: v for k, v in r.items() if v}


ROOTS = [(n, n - 1) for n in range(1, H)] + [(n - 1, n) for n in range(1, H)] + [(n, n) for n in range(1, H)]
ROOTS = [r for r in ROOTS if sum(r) <= H]
assert len(ROOTS) == 18
prod = {(0, 0): 1}
for r in ROOTS:
    prod = mul(prod, {(0, 0): 1, r: -1})

# rho - w(rho) by words: a step by r_i from a point x = rho - w rho gives rho - r_i w rho = r_i x + alpha_i.
terms = {(0, 0): 1}
frontier = [((0, 0), 1)]
while frontier:
    nxt = []
    for x, s in frontier:
        for i in range(2):
            y = list(x)
            pair = x[0] * A[i][0] + x[1] * A[i][1]   # <x, alpha_i^vee>
            y[i] = x[i] - pair + 1
            y = tuple(y)
            if sum(y) > sum(x) and sum(y) <= H and y not in terms:
                terms[y] = -s
                nxt.append((y, -s))
    frontier = nxt
assert terms == prod, (terms, prod)
assert len(terms) == 7
assert all((a - b) ** 2 == a + b for (a, b) in terms)

ALT = ("A square grid of degrees (a, b) from 0 to 12. Small grey dots on the three lines b = a - 1, b = a and "
       "b = a + 1 are the positive roots. Seven black dots with signs lie on a parabola symmetric about the "
       "diagonal: plus at (0, 0); minus at (1, 0) and (0, 1); plus at (3, 1) and (1, 3); minus at (6, 3) and (3, 6).")


@figure("a20-wkch-opening", size=(FULL, 3.2), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-1.2, 12.6, -1.2, 12.6)
    c.grid(0, 12, 0, 12, step=1.0)
    c.path([(0, 12), (12, 0)], color="muted", width=0.4, dash="dashed")
    c.curve([((d * d + d) / 2, (d * d - d) / 2) for d in [x / 20 - 3.6 for x in range(145)]], color="accent",
            width=0.8)
    c.scatter(ROOTS, color="muted", r=1.6)
    for (a, b), s in sorted(terms.items()):
        c.point((a, b), r=2.2)
        c.label((a, b), "+" if s > 0 else "-", pos="above left", size="scriptsize", halo=True)
    c.label((12.3, -0.6), "a", pos="center", size="scriptsize", color="muted")
    c.label((-0.6, 12.3), "b", pos="center", size="scriptsize", color="muted")
    c.label((6.6, 6.1), "a + b = 12", pos="right", size="scriptsize", color="muted", math=False)
