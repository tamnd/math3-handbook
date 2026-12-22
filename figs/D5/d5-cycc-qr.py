"""D5, Chapter 6, fig:cycc-qr. The nonzero squares modulo 23 on a circle, and their orbit under multiplication by 2."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

P = 23
Q = {i * i % P for i in range(1, P)}
ORBIT = [1]
while 2 * ORBIT[-1] % P != 1:
    ORBIT.append(2 * ORBIT[-1] % P)
assert set(ORBIT) == Q and len(ORBIT) == 11

ALT = ("The residues 0 to 22 clockwise on a circle, with 0 at the top. The 11 squares 1, 2, 3, 4, 6, 8, 9, 12, 13, 16 and "
       "18 are filled. Arrows join them in the order 1, 2, 4, 8, 16, 9, 18, 13, 3, 6, 12 and back to 1.")


@figure("d5-cycc-qr", size=(FULL * 0.6, 2.8), alt=ALT)
def draw(c):
    def at(i, r=1.0):
        t = pi / 2 - 2 * pi * i / P
        return r * cos(t), r * sin(t)

    c.circle((0, 0), 1, color="light", width=0.5)
    for a, b in zip(ORBIT, ORBIT[1:] + ORBIT[:1]):
        (x, y), (u, v) = at(a), at(b)
        s = 0.06 / ((u - x) ** 2 + (v - y) ** 2) ** 0.5
        c.arrow((x + s * (u - x), y + s * (v - y)), (u - s * (u - x), v - s * (v - y)), color="accent", width=0.8)
    for i in range(P):
        c.point(at(i), color="accent" if i in Q else "ink", r=2.6, hollow=i not in Q)
        c.label(at(i, 1.13), str(i), pos="center", size="scriptsize", gap=0)
