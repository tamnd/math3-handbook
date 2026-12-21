"""G5, Chapter 4, fig:covr-galois. Subgroups of Z and the covering spaces of the circle that match them.

(a) The subgroups 0, 6Z, 2Z, 3Z and Z of pi_1(S^1) = Z, with 0 at the top and Z at the bottom, and a line for each
inclusion that has no subgroup of the list between. (b) The matching covering spaces: the line R over 0, and for nZ the
circle with the covering map z -> z^n; the bottom circle is S^1 itself. A line from nZ down to dZ carries the map
z -> z^(n/d). The program checks that d divides n on each line, that z^(n/d) followed by z^d is z^n on a sample of the
circle, so the triangles of maps commute, and that each line joins two subgroups with nothing of the list between.
"""

import cmath

import numpy as np

from mhb.figlib import FULL, figure

NODES = {0: (0.0, 3.0), 6: (0.0, 2.0), 2: (-1.0, 1.0), 3: (1.0, 1.0), 1: (0.0, 0.0)}   # nZ, with 0 for the subgroup 0
LINES = [(0, 6), (6, 2), (6, 3), (2, 1), (3, 1)]


def contained(n, d):
    """Is nZ inside dZ?"""
    return n % d == 0 if d else n == 0


for n, d in LINES:
    assert contained(n, d)
    between = [k for k in NODES if k not in (n, d) and contained(n, k) and contained(k, d)]
    assert not between
    if n:
        for t in np.linspace(0, 1, 37):
            z = cmath.exp(2j * cmath.pi * t)
            assert abs((z ** (n // d)) ** d - z ** n) < 1e-9
for n in NODES:
    for d in NODES:
        if n != d and contained(n, d):      # each inclusion is a chain of drawn lines
            assert any(a == n for a, _ in LINES)

ALT = ("Two diagrams of the same shape. In the first, the subgroup 0 at the top, below it 6Z, below that 2Z on the "
       "left and 3Z on the right, and Z at the bottom, joined by lines. In the second, the same places hold a line R "
       "at the top and small circles below it, marked z^6, z^2, z^3 and S^1; the lines between them are marked with "
       "the maps z^3, z^2, z^2 and z^3.")


def tex(n):
    return "0" if n == 0 else ("\\mathbb{Z}" if n == 1 else f"{n} \\mathbb{{Z}}")


def shrink(p, q, s):
    p, q = np.array(p), np.array(q)
    u = (q - p) / np.linalg.norm(q - p)
    return p + s * u, q - s * u


@figure("g5-covr-galois", size=(FULL * 0.8, 2.3), panels=2, ratios=(1.0, 1.35), alt=ALT)
def plot(a, b):
    for n, d in LINES:
        p, q = shrink(NODES[n], NODES[d], 0.28)
        a.segment(p, q, color="ink", width=0.7)
    for n, xy in NODES.items():
        a.label(xy, tex(n), pos="center")
    r = 0.22
    for n, d in LINES:
        p, q = shrink(NODES[n], NODES[d], 0.3)
        b.segment(p, q, color="ink", width=0.7)
        if n:
            mid = (np.array(NODES[n]) + np.array(NODES[d])) / 2
            side = "left" if NODES[d][0] < NODES[n][0] or (NODES[d][0] == NODES[n][0] and n == 3) else "right"
            if (n, d) == (2, 1):
                side = "left"
            b.label(mid, f"z^{{{n // d}}}" if n // d > 1 else "z", pos=side, size="footnotesize", halo=True)
    x0, y0 = NODES[0]
    b.segment((x0 - 0.45, y0), (x0 + 0.45, y0), color="accent", width=1.4)
    b.label((x0 + 0.45, y0), "\\mathbb{R}", pos="right")
    for n in (6, 2, 3, 1):
        b.circle(NODES[n], r, color="accent", width=1.2)
        lab = "S^1" if n == 1 else f"z^{n}"
        b.label((NODES[n][0] + r, NODES[n][1]), lab, pos="right", size="footnotesize")
