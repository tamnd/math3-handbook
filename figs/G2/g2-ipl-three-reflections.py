"""G2, Chapter 2, fig:ipl-three-reflections. Three reflections move a triangle onto a congruent one.

ABC = (0, 0), (1.2, 0), (0.3, 0.8). The target A'B'C' is its image under x -> S x + (3.0, -0.5), where S is the
reflection in the line through O at -20 degrees, so A'B'C' has the opposite orientation. Step k reflects the current
triangle in the perpendicular bisector m_k of its k-th vertex and the k-th target vertex, as in the proof of
thm:ipl-three-reflections. The program checks that m_2 passes through A', that m_3 is the line A'B', and that after
three steps the triangle is A'B'C'.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ABC = np.array([[0.0, 0.0], [1.2, 0.0], [0.3, 0.8]])
phi = math.radians(-20)
S = np.array([[math.cos(2 * phi), math.sin(2 * phi)], [math.sin(2 * phi), -math.cos(2 * phi)]])
TGT = np.array([S @ p + np.array([3.0, -0.5]) for p in ABC])


def bisector(p, q):
    """The reflection that swaps p and q, with a point and a unit normal of its mirror."""
    n = (q - p) / np.linalg.norm(q - p)
    m = (p + q) / 2
    return (lambda x: x - 2 * ((x - m) @ n) * n), m, n


STEPS = []          # (triangle before, mirror point, mirror normal, triangle after)
cur = ABC.copy()
for i in range(3):
    r, m, n = bisector(cur[i], TGT[i])
    new = np.array([r(x) for x in cur])
    STEPS.append((cur, m, n, new))
    cur = new
assert np.allclose(cur, TGT)
assert abs((TGT[0] - STEPS[1][1]) @ STEPS[1][2]) < 1e-12                       # m_2 passes through A'
assert all(abs((TGT[j] - STEPS[2][1]) @ STEPS[2][2]) < 1e-12 for j in (0, 1))   # m_3 is the line A'B'

ALT = ("Three panels. Each shows a grey triangle, the outline of the target triangle A'B'C' on the right, a dashed "
       "mirror line, and the coloured image of the grey triangle in the mirror. In the first panel the grey triangle "
       "is ABC and its image has its first corner on A'. In the second the mirror passes through A' and the image "
       "has two corners on A' and B'. In the third the mirror is the line A'B' and the image is A'B'C'.")

WIN = (-0.3, 4.3, -1.65, 1.05)


def mirror(c, m, n, name):
    d = np.array([-n[1], n[0]])
    c.line(m - d, m + d, color="ink", dash="dashed")
    # the label where the mirror leaves the top of the window
    t = (WIN[3] - 0.15 - m[1]) / d[1]
    c.label(m + t * d, name, pos="right")


@figure("g2-ipl-three-reflections", size=(FULL, 1.6), panels=3, alt=ALT)
def three_reflections(*panels):
    for k, (c, (before, m, n, after)) in enumerate(zip(panels, STEPS)):
        c.view(*WIN)
        c.polygon(TGT, color="ink", width=0.6)
        c.region(before, color="muted")
        c.polygon(before, color="muted")
        c.region(after, color="accent")
        c.polygon(after, color="accent")
        mirror(c, m, n, f"m_{k + 1}")
        c.caption = f"the mirror $m_{k + 1}$"
    a = panels[0]
    a.label(ABC[0], "A", pos="below left", color="muted")
    a.label(ABC[1], "B", pos="below", color="muted")
    a.label(ABC[2], "C", pos="above", color="muted")
    for c, pa, pc in zip(panels, ("above right", 205, "left"), ("below left", "below right", "below left")):
        c.label(TGT[0], "A'", pos=pa)
        c.label(TGT[1], "B'", pos="right")
        c.label(TGT[2], "C'", pos=pc)
