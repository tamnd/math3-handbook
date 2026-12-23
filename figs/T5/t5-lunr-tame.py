"""T5, Chapter 6, fig:lunr-tame. The roots zeta^j Pi of x^5 = pi for q = 2, with tau: j -> j + 1 and phi: j -> 2j.

The program checks the relation phi tau phi^(-1) = tau^2 and that the two maps generate a group of order 20.
"""

from math import cos, hypot, pi, sin

from mhb.figlib import FULL, figure

E, Q = 5, 2
TAU = tuple((j + 1) % E for j in range(E))
PHI = tuple(Q * j % E for j in range(E))


def after(s, t):
    return tuple(s[t[j]] for j in range(E))


INV = tuple(PHI.index(j) for j in range(E))
assert after(after(PHI, TAU), INV) == after(TAU, TAU)
GROUP = {tuple(range(E))}
while True:
    more = GROUP | {after(s, g) for s in (TAU, PHI) for g in GROUP}
    if more == GROUP:
        break
    GROUP = more
assert len(GROUP) == 20
R, SHIFT = 1.0, 3.5
AT = [(R * cos(pi / 2 + 2 * pi * j / E), R * sin(pi / 2 + 2 * pi * j / E)) for j in range(E)]

ALT = ("Two circles with five points, numbered 0 to 4 against the clock from the top. Left, the arrows of tau "
       "lead from each point to the next one, 0 to 1 to 2 to 3 to 4 to 0. Right, the arrows of phi lead from 1 to "
       "2, from 2 to 4, from 4 to 3 and from 3 to 1, and the point 0 has a small loop because it is fixed.")


@figure("t5-lunr-tame", size=(FULL * 0.95, 2.5), aspect="equal", alt=ALT)
def plot(c):
    c.view(-1.55, SHIFT + 1.55, -1.62, 1.62)
    for s, move, name in ((0.0, TAU, r"\tau"), (SHIFT, PHI, r"\varphi")):
        c.circle((s, 0), R, color="light", width=0.7)
        for j in range(E):
            (x0, y0), (x1, y1) = AT[j], AT[move[j]]
            if move[j] != j:
                d = hypot(x1 - x0, y1 - y0)
                u, w = (x1 - x0) / d, (y1 - y0) / d
                c.arrow((s + x0 + 0.1 * u, y0 + 0.1 * w), (s + x1 - 0.1 * u, y1 - 0.1 * w), color="accent", width=1.1)
            else:
                c.arc((s + x0, y0 - 0.17), 0.17, 1.75 * pi, 3.25 * pi, color="accent", width=1.1)
        for j, (x, y) in enumerate(AT):
            c.point((s + x, y), color="ink", r=2.2)
            c.label((s + 1.24 * x, 1.24 * y), str(j), pos="center", size="footnotesize", gap=0)
        c.label((s, -1.45), name, pos="center", size="small", color="accent", gap=0)
