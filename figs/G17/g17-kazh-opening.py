"""G17, Chapter 8, fig:kazh-opening.

The function f_25 on Z and its translate by 2. The program computes the square of the distance of the two functions, as
an exact fraction, and finds the four points where they differ.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

N, K, LO, HI = 25, 2, -3, 29
F = {x: int(0 <= x < N) for x in range(LO, HI + 1)}               # the values, times 5
G = {x: F.get(x - K, 0) for x in F}
APART = [x for x in F if F[x] != G[x]]
assert APART == [0, 1, 25, 26]
assert Fraction(sum((F[x] - G[x]) ** 2 for x in F), N) == Fraction(4, 25)
assert Fraction(sum(F.values()), N) == 1
ALT = ("Dots over the integers from -3 to 29. Filled dots are at the height one fifth from 0 to 24 and at the height "
       "0 elsewhere. Circles are at the height one fifth from 2 to 26 and at 0 elsewhere. At 0, 1, 25 and 26 a "
       "vertical line joins the dot and the circle; at all other integers the dot is in the circle.")


@figure("g17-kazh-opening", size=(FULL, 1.5), aspect="free", alt=ALT)
def opening(c):
    c.view(LO - 1.2, HI + 1, -0.42, 1.35)
    c.path([(LO - 0.7, 0), (HI + 0.7, 0)], color="muted", width=0.5)
    for x in F:
        if x in APART:
            c.path([(x, 0), (x, 1)], color="accent", width=1.0)
        c.point((x, G[x]), color="accent" if x in APART else "muted", hollow=True, r=3.0)
        c.point((x, F[x]), color="accent" if x in APART else "ink", r=1.6)
        if x % 5 == 0:
            c.label((x, 0), str(x), pos="below", size="footnotesize", gap=5)
    c.label((LO - 0.4, 1), r"\frac{1}{5}", pos="left", gap=0)
    c.label((LO - 0.4, 0), "0", pos="left", size="footnotesize", gap=5)
