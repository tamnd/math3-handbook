"""A4, Chapter 8, fig:modh-hom-zm-zn. The two homomorphisms from Z/4 to Z/6.

A homomorphism is fixed by the image y of 1, and y must have 4y = 0 in Z/6, so y is 0 or 3. Each panel draws Z/4 and
Z/6 on two circles and an arrow from each x to its image. The program finds the values y with 4y = 0 modulo 6 and
checks that x -> yx is well defined and additive on Z/4.
"""

import math

from mhb.figlib import FULL, figure

M, N = 4, 6
YS = [y for y in range(N) if (M * y) % N == 0]
assert YS == [0, 3]
for y in YS:
    assert all((y * (a + b)) % N == ((y * (a % M)) + (y * (b % M))) % N for a in range(8) for b in range(8))

ALT = ("Two panels. In each, four dots on a small circle on the left are labelled 0 to 3, for Z/4, and six dots on a "
       "larger circle on the right are labelled 0 to 5, for Z/6. Left panel: arrows from all four dots of Z/4 meet at "
       "0 of Z/6. Right panel: arrows run from 0 and 2 to 0, and from 1 and 3 to 3.")

CA, RA = (0.0, 0.0), 0.55
CB, RB = (2.9, 0.0), 0.75


def place(center, r, n):
    return {k: (center[0] + r * math.cos(math.pi / 2 - 2 * math.pi * k / n),
                center[1] + r * math.sin(math.pi / 2 - 2 * math.pi * k / n)) for k in range(n)}


def draw(c, y, title):
    pa, pb = place(CA, RA, M), place(CB, RB, N)
    c.circle(CA, RA, color="light", width=0.5)
    c.circle(CB, RB, color="light", width=0.5)
    for k, p in pa.items():
        c.point(p, r=2.0)
        c.label(p, str(k), pos=180 if k == 1 else 90 - 90 * k, size="footnotesize", gap=3.2)
    for k, p in pb.items():
        c.point(p, r=2.0, color="accent" if k == 0 or (y and k == y) else "ink")
        c.label(p, str(k), pos=270 - 60 * k if k in (4, 5) else 90 - 60 * k, size="footnotesize", gap=3.2)
    for k, p in pa.items():
        q = pb[(y * k) % N]
        d = (q[0] - p[0], q[1] - p[1])
        L = math.hypot(*d)
        s = 0.09 / L
        c.arrow((p[0] + s * d[0], p[1] + s * d[1]), (q[0] - s * d[0], q[1] - s * d[1]), color="accent", width=0.6)
    c.label(((CA[0] + CB[0]) / 2, 1.15), title, pos="center", size="footnotesize")


@figure("a4-modh-hom-zm-zn", size=(FULL * 0.85, 1.9), panels=2, alt=ALT)
def hom(left, right):
    draw(left, 0, "x \\mapsto 0")
    draw(right, 3, "x \\mapsto 3x")
