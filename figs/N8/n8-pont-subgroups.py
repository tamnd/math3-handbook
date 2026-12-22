"""N8, Chapter 10, fig:pont-subgroups. The subgroup H = {0, 3, 6, 9} of Z/12Z and its annihilator {0, 4, 8}.

The characters are chi_k(j) = e^(2 pi i j k/12). The program computes the annihilator, the cosets of both groups and the
annihilator of the annihilator. Each polygon joins one coset.
"""

import math

from mhb.figlib import FULL, figure

N = 12
H = [0, 3, 6, 9]


def annihilator(s):
    return [k for k in range(N) if all(j * k % N == 0 for j in s)]


def cosets(s):
    return sorted({tuple(sorted((a + x) % N for x in s)) for a in range(N)})


P = annihilator(H)
assert P == [0, 4, 8] and annihilator(P) == H
assert len(cosets(H)) == len(P) == 3 and len(cosets(P)) == len(H) == 4

ALT = ("Two circles with twelve points numbered 0 to 11. Left: three squares join the points in steps of 3; the square "
       "of the filled points 0, 3, 6 and 9 is highlighted. Right: four triangles join the points in steps of 4; the "
       "triangle of the filled points 0, 4 and 8 is highlighted.")


def at(j, r=1.0):
    a = 2 * math.pi * j / N
    return (r * math.cos(a), r * math.sin(a))


def draw(c, sub, name):
    c.circle((0, 0), 1, color="light", width=0.6)
    for s in cosets(sub):
        if s != tuple(sub):
            c.polygon([at(j) for j in s], color="muted", width=0.7)
    c.polygon([at(j) for j in sub], color="accent", width=1.4)
    for j in range(N):
        c.point(at(j), color="accent" if j in sub else "ink", hollow=j not in sub, r=2.2)
        c.label(at(j), str(j), pos=30 * j, size="footnotesize", gap=4)
    c.label((0, 0), name, pos="center", color="accent")


@figure("n8-pont-subgroups", size=(FULL * 0.9, 2.5), panels=2, aspect="equal", alt=ALT)
def subgroups(left, right):
    draw(left, H, "H")
    draw(right, P, r"H^\perp")
