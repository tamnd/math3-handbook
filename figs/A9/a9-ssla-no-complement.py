"""A9, Chapter 5, fig:ssla-no-complement. The operator e = E_12 on the plane, with its one invariant line.

The program checks for each drawn vector u whether eu lies on the line of u.
"""

from mhb.figlib import FULL, figure

US = [(0.7, 0.75), (-0.45, 1.0), (-1.3, 0.55)]            # one vector on each line that is not invariant
E = lambda u: (u[1], 0.0)                                 # e(a, b) = (b, 0)
assert all(u[0] * E(u)[1] - u[1] * E(u)[0] != 0 for u in US)
assert E((1.0, 0.0)) == (0.0, 0.0)

ALT = ("A horizontal thick line named W = C e_1 and three oblique lines through the origin. On each oblique line a "
       "vector u starts at the origin, and from its end a horizontal arrow eu points to the right and leaves the line.")


@figure("a9-ssla-no-complement", size=(FULL, 2.5), alt=ALT)
def no_complement(c):
    c.segment((-2.1, 0), (2.1, 0), color="accent", width=1.6)
    c.label((2.13, 0), r"W = \mathbb{C}e_1", pos="right", size="footnotesize", color="accent")
    for k, u in enumerate(US):
        t = 1.35
        s = 0.55
        c.segment((-s * u[0], -s * u[1]), (t * u[0], t * u[1]), color="muted", width=0.6)
        c.arrow((0, 0), u, color="ink", width=1.0)
        v = E(u)
        c.arrow(u, (u[0] + v[0], u[1] + v[1]), color="accent", width=0.9)
        c.label((u[0] + v[0], u[1]), "eu" if k == 0 else f"e{'uuu'[k]}" + "'" * k, pos="right", size="footnotesize")
        c.label((u[0] * 0.55, u[1] * 0.55), "u" + "'" * k, pos=("below right", "left", "below left")[k],
                size="footnotesize")
    c.point((0, 0), color="ink")
