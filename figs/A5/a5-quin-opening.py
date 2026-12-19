"""A5, Chapter 9, fig:quin-opening. The roots of three quintics in the complex plane.

Left: x^5 - 4x + 2, three real roots and a conjugate pair; its group is S_5. Middle: x^5 - 2, the roots
2^(1/5) zeta^k on a circle of radius 2^(1/5); group F_20. Right: x^5 + x^4 - 4x^3 - 3x^2 + 3x + 1, the five real
roots 2 cos(2 pi k/11); group C_5. The program finds the roots with numpy, checks that they are roots, counts the
real ones, and checks the closed forms of the second and third sets.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

POLYS = {"S5": [1, 0, 0, 0, -4, 2], "F20": [1, 0, 0, 0, 0, -2], "C5": [1, 1, -4, -3, 3, 1]}
ROOTS = {k: np.roots(v) for k, v in POLYS.items()}
for k, v in POLYS.items():
    for z in ROOTS[k]:
        assert abs(np.polyval(v, z)) < 1e-9


def nreal(rs):
    return sum(1 for z in rs if abs(z.imag) < 1e-9)


assert [nreal(ROOTS[k]) for k in ("S5", "F20", "C5")] == [3, 1, 5]
R5 = 2 ** 0.2
assert all(abs(abs(z) - R5) < 1e-9 for z in ROOTS["F20"])
COS = sorted(2 * math.cos(2 * math.pi * k / 11) for k in range(1, 6))
assert np.allclose(sorted(z.real for z in ROOTS["C5"]), COS)

TITLES = {"S5": r"x^5 - 4x + 2,\ S_5", "F20": r"x^5 - 2,\ F_{20}", "C5": r"2\cos(2\pi k/11),\ C_5"}
ALT = ("Three complex planes side by side, each with five dots for the roots of a quintic. Left: three dots on the "
       "real axis at about minus 1.52, 0.51 and 1.24, and two dots above and below the axis at about minus 0.12 "
       "plus or minus 1.44 i, joined by a dashed vertical line. Middle: five dots at the vertices of a regular "
       "pentagon on a dashed circle of radius about 1.15, one of them on the positive real axis. Right: five dots on "
       "the real axis between minus 1.92 and 1.68.")


def plane(c, key):
    c.axes(-2.2, 2.2, -1.8, 1.8, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(-1, 1),
           yticks=(-1, 1), xticklabels=("", ""), yticklabels=("", ""), zero="")
    # The labels of the ticks sit inside the circle of radius 2^(1/5), so that it does not cross them.
    c.label((-1, 0), "-1", pos="below right", size="footnotesize", gap=3)
    c.label((1, 0), "1", pos="below left", size="footnotesize", gap=3)
    c.label((0, 1), "1", pos="below left", size="footnotesize", gap=3)
    c.label((0, -1), "-1", pos="above left", size="footnotesize", gap=3)
    if key == "F20":
        c.circle((0, 0), R5, color="muted", width=0.5, dash="dashed")
    for z in ROOTS[key]:
        if z.imag > 1e-9 and key == "S5":
            c.helper((z.real, z.imag), (z.real, -z.imag))
        c.point((z.real, z.imag), color="accent", r=2.3)
    c.caption = "$" + TITLES[key] + "$"


@figure("a5-quin-opening", size=(FULL, 1.95), panels=3, alt=ALT)
def opening(a, b, c):
    plane(a, "S5")
    plane(b, "F20")
    plane(c, "C5")
