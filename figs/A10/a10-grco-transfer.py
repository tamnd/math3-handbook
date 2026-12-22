"""A10, Chapter 6, fig:grco-transfer. The sum over the cosets of H = {1, s^3} in C_6, for functions on a hexagon.

The program checks the symmetry of f, that the sum of its three translates is constant, and that a constant function
is multiplied by 3.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

n = 6
move = lambda f, g: tuple(f[(x + g) % n] for x in range(n))
total = lambda f: tuple(sum(v) for v in zip(*(move(f, g) for g in range(3))))
f = (2, 0, 1, 2, 0, 1)
assert move(f, 3) == f and total(f) == (3,) * n and total((5,) * n) == (15,) * n

ALT = ("Five hexagons in a row with a number at each corner and dots that grow with the number. The first one is f, "
       "with 2, 0, 1, 2, 0, 1 around the hexagon. An arrow leads to the sum of three hexagons, f, s f and s squared f, "
       "in which the numbers are moved by one step each time. An equality sign leads to the last hexagon, which has 3 "
       "at each corner.")


@figure("a10-grco-transfer", size=(FULL, 1.6), alt=ALT)
def transfer(c):
    R, W = 0.8, 2.75
    row = [(f, "f"), (move(f, 0), "f"), (move(f, 1), "sf"), (move(f, 2), "s^2f"), (total(f), r"\operatorname{Tr} f")]
    for i, (g, name) in enumerate(row):
        p = [(i * W + R * cos((90 - 60 * k) * pi / 180), R * sin((90 - 60 * k) * pi / 180)) for k in range(n)]
        c.polygon(p, color="light", width=0.8)
        for k in range(n):
            c.point(p[k], str(g[k]), pos=90 - 60 * k, r=1.3 + 0.75 * g[k], color="accent" if g[k] else "ink",
                    lcolor="ink", size="footnotesize")
        c.label((i * W, 0), name, pos="center", size="footnotesize")
    c.arrow((W / 2 - 0.22, 0), (W / 2 + 0.22, 0), color="ink", width=0.8)
    for i, t in ((1.5, "+"), (2.5, "+"), (3.5, "=")):
        c.label((i * W, 0), t, pos="center")
