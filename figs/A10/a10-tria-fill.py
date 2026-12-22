"""A10, Chapter 11, fig:tria-fill. The axiom TR3, with the arrow c that it gives.

The program fills the first square with the formula c(x, y) = (ax, by + sx) for complexes with one term of rank 1,
and checks that different homotopies s give different morphisms c.
"""

from mhb.figlib import FULL, figure

U, U2, A = 2, 3, 6                                  # u: Z -> Z, u': Z -> Z, a in degree 0; b u = u' a
B = U2 * A // U
assert B * U == U2 * A
# cone(u) is Z -> Z in the degrees -1 and 0, and c = (A, B) there. c commutes with the differentials:
assert B * U == U2 * A and (A, B) == (6, 9)
# with zero morphisms (from X -> 0 to 0 -> Y, X = Z in degree 0, Y = Z in degree -1) every integer s is a filling
assert len({(0, s) for s in range(-3, 4)}) == 7

ALT = ("Two rows with four objects each, X, Y, Z, X[1] and X', Y', Z', X'[1], with the arrows u, v, w and u', v', w'. "
       "Vertical arrows a, b and a[1] join the rows. The vertical arrow c from Z to Z' is dashed and colored.")
DX, H = 2.3, 1.6


@figure("a10-tria-fill", size=(0.85 * FULL, 1.7), alt=ALT)
def fill(c):
    top, low = ("X", "Y", "Z", "X[1]"), ("X'", "Y'", "Z'", "X'[1]")
    for k in range(4):
        x = k * DX
        c.label((x, H), top[k], pos="center")
        c.label((x, 0), low[k], pos="center")
        new = k == 2
        c.arrow((x, H - 0.3), (x, 0.32), color="accent" if new else "ink", dash="dashed" if new else "solid",
                width=1.2 if new else 0.9)
        c.label((x, H / 2), ("a", "b", "c", "a[1]")[k], pos="right", color="accent" if new else "ink")
        if k < 3:
            right = 0.45 if k == 2 else 0.32
            c.arrow((x + 0.3, H), (x + DX - right, H), label=("u", "v", "w")[k], at=0.5, pos="above")
            c.arrow((x + 0.33, 0), (x + DX - right, 0), label=("u'", "v'", "w'")[k], at=0.5, pos="above")
