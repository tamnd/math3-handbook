"""G7, Chapter 7, fig:bzt-stairs. Monomials that give a basis modulo (y^2 - x^3, x^2) and modulo (y^2 - x^3, x^2 y).

With the weights 2 for x and 3 for y all these polynomials are homogeneous. So the program finds the dimension of the
quotient in each weight as a number of monomials minus a rank, and it checks that the marked monomials are a basis. In
both cases the origin is the only common zero, so the quotient is the local one.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

LEFT = [(0, 0), (1, 0), (0, 1), (1, 1)]
RIGHT = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (0, 1), (1, 1)]
CUSP = {(0, 2): 1, (3, 0): -1}
monomials = lambda w: [(a, b) for b in range(w // 3 + 1) for a in range(w // 2 + 1) if 2 * a + 3 * b == w]


def check(gens, basis):
    dim = 0
    for w in range(30):
        ms = monomials(w)
        rows = []
        for g in gens:
            a, b = next(iter(g))
            for s, t in monomials(w - 2 * a - 3 * b) if w >= 2 * a + 3 * b else []:
                rows.append([g.get((m[0] - s, m[1] - t), 0) for m in ms])
        rank = np.linalg.matrix_rank(rows) if rows else 0
        mine = [[int(m == q) for m in ms] for q in basis if 2 * q[0] + 3 * q[1] == w]
        assert len(mine) == len(ms) - rank
        if mine:
            assert np.linalg.matrix_rank(rows + mine) == len(ms)
        dim += len(mine)
    return dim


assert check([CUSP, {(2, 0): 1}], LEFT) == 4 and check([CUSP, {(2, 1): 1}], RIGHT) == 7


def name(a, b):
    power = lambda v, n: "" if n == 0 else v if n == 1 else f"{v}^{n}"
    return power("x", a) + power("y", b) or "1"


ALT = ("Two tables of six columns and three rows for the monomials x^a y^b. Filled on the left are 1, x, y and xy. Filled "
       "on the right are 1, x, x^2, x^3, x^4 in the lowest row and y, xy in the next row.")


@figure("g7-bzt-stairs", size=(FULL * 0.92, 1.45), panels=2, alt=ALT)
def stairs(*cs):
    for c, basis, ideal in zip(cs, (LEFT, RIGHT), ("(y^2 - x^3, x^2)", "(y^2 - x^3, x^2y)")):
        c.view(-0.75, 6.1, -0.75, 3.1)
        for a in range(6):
            for b in range(3):
                box = [(a, b), (a + 1, b), (a + 1, b + 1), (a, b + 1)]
                if (a, b) in basis:
                    c.region(box, color="accent", k=0.7)
                c.polygon(box, color="muted", width=style.CONSTR)
                c.label((a + 0.5, b + 0.5), name(a, b), pos="center", size="footnotesize",
                        color="ink" if (a, b) in basis else "muted")
        for a in range(6):
            c.label((a + 0.5, 0), str(a), pos="below", size="scriptsize", color="muted")
        for b in range(3):
            c.label((0, b + 0.5), str(b), pos="left", size="scriptsize", color="muted")
        c.caption = f"${ideal}$"
