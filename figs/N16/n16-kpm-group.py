"""N16, Chapter 7, fig:kpm-group. Eigenvalues of the rotation of the torus by (sqrt 2, sqrt 3).

Left: the pairs (k, l) with |k|, |l| <= 3. Right: the numbers e^(2 pi i (k sqrt 2 + l sqrt 3)) on the circle. The
program asserts that the 49 numbers are different and that the product of the marked ones is the third marked one.
"""

import cmath
import math

from mhb.figlib import FULL, figure

A, B = math.sqrt(2), math.sqrt(3)


def eigenvalue(k, l):
    return cmath.exp(2j * math.pi * (k * A + l * B))


PAIRS = [(k, l) for k in range(-3, 4) for l in range(-3, 4)]
VALUES = {p: eigenvalue(*p) for p in PAIRS}
MARK = [(2, 1), (-1, 1), (1, 2)]
assert len(PAIRS) == 49
assert min(abs(VALUES[p] - VALUES[q]) for p in PAIRS for q in PAIRS if p < q) > 1e-3
assert abs(VALUES[MARK[0]] * VALUES[MARK[1]] - VALUES[MARK[2]]) < 1e-12

ALT = ("Left, a square of 49 points of the integer grid with three marked points (2, 1), (-1, 1) and (1, 2). Right, a "
       "circle with 49 points without a visible pattern. The three points for the marked pairs are marked again.")


@figure("n16-kpm-group", size=(FULL * 0.95, 2.4), panels=2, share=False, alt=ALT)
def group(left, right):
    left.grid(-3, 3, -3, 3, 1.0)
    left.arrow((-3.4, 0), (3.6, 0), color="ink", width=0.7)
    left.arrow((0, -3.4), (0, 3.6), color="ink", width=0.7)
    left.label((3.6, 0), "k", pos="right", size="footnotesize")
    left.label((0, 3.6), "l", pos="above", size="footnotesize")
    for p in PAIRS:
        if p not in MARK:
            left.point(p, color="muted", r=1.5)
    for p, pos in zip(MARK, ("below right", "above left", "above right")):
        left.point(p, color="accent", r=2.8)
        left.label(p, f"({p[0]},{p[1]})", pos=pos, size="footnotesize", halo=True, gap=3)
    right.circle((0, 0), 1.0, color="ink", width=0.7)
    for p in PAIRS:
        if p not in MARK:
            right.point((VALUES[p].real, VALUES[p].imag), color="muted", r=1.5)
    for p in MARK:
        z = VALUES[p]
        right.point((z.real, z.imag), color="accent", r=2.8)
        right.label((z.real, z.imag), f"({p[0]},{p[1]})", pos=math.degrees(cmath.phase(z)), size="footnotesize", gap=5)
    right.segment((0, 0), (1, 0), color="muted", width=0.4)
    right.label((0, 0), "0", pos="left", size="footnotesize")
    right.label((1, 0), "1", pos="right", size="footnotesize", gap=5)
    right.point((0, 0), color="ink", r=1.2)
