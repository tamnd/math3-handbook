"""A10, Chapter 6, fig:grco-shapiro. The coinduced module for C_6 and H = {1, s^3} with a trivial H-module B.

A function phi has phi(h x) = phi(x) for h in H, and (s phi)(x) = phi(x s). The program checks that s phi is such a
function again, and that a function that s fixes has one value.
"""

from itertools import product
from math import cos, pi, sin

from mhb.figlib import FULL, figure

n, H = 6, (0, 3)
coset = lambda phi: all(phi[(h + x) % n] == phi[x] for h in H for x in range(n))
move = lambda phi: tuple(phi[(x + 1) % n] for x in range(n))
phi = tuple("abc"[x % 3] for x in range(n))
one = ("a",) * n
assert coset(phi) and coset(move(phi)) and move(phi) == tuple("bcabca") and move(one) == one
assert all(len(set(f)) == 1 for f in product("abc", repeat=n) if coset(f) and move(f) == f)

ALT = ("Three hexagons whose corners are the elements of C6. Lines through the middle join opposite corners. Left: the "
       "values a, b, c, a, b, c at the corners 1, s, s squared and so on. An arrow with the name s leads to the middle "
       "hexagon with the values b, c, a, b, c, a. Right: a hexagon with the value a at each corner.")


@figure("a10-grco-shapiro", size=(FULL, 2.15), alt=ALT)
def shapiro(c):
    R = 1.35
    names = ["1", "s", "s^2", "s^3", "s^4", "s^5"]
    for ox, f, name in ((0.0, phi, r"\varphi"), (4.9, move(phi), r"s\varphi"), (9.4, one, r"\varphi = s\varphi")):
        p = [(ox + R * cos((90 - 60 * k) * pi / 180), R * sin((90 - 60 * k) * pi / 180)) for k in range(n)]
        c.polygon(p, color="light", width=0.8)
        for k in range(3):
            c.segment(p[k], p[k + 3], color="accent" if k == 0 else "muted", width=1.0 if k == 0 else 0.5)
        for k in range(n):
            c.point(p[k], f[k], pos=90 - 60 * k, r=2.2, color="accent" if k % 3 == 0 else "ink", lcolor="ink")
            if ox == 0:
                q = (ox + 0.62 * (p[k][0] - ox), 0.62 * p[k][1])
                c.label(q, names[k], pos="center", color="muted", size="footnotesize", halo=True)
        c.label((ox, -R - 0.75), name, pos="center")
    c.arrow((1.95, 0), (2.95, 0), color="ink", width=0.9)
    c.label((2.45, 0), "s", pos="above")
