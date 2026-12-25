"""C8, Chapter 8, fig:cano-opening. The oscillator in the coordinates (q, p) and (phi, I) of ex:cano-polar.

q = sqrt(2I) sin phi, p = sqrt(2I) cos phi. The cell is 0.4 <= phi <= 1.2, 1 <= I <= 1.5. The program asserts that
the area of the cell is 0.4 in both pictures, and that H = I.
"""

import math

import numpy as np

from mhb.figlib import figure, style

LEVELS = (0.5, 1.0, 1.5, 2.0, 2.5)
F0, F1, I0, I1 = 0.4, 1.2, 1.0, 1.5


def z(f, i):
    return math.sqrt(2 * i) * math.sin(f), math.sqrt(2 * i) * math.cos(f)


CELL = ([z(f, I0) for f in np.linspace(F0, F1, 2000)] + [z(f, I1) for f in np.linspace(F1, F0, 2000)])
xs, ys = np.array(CELL).T
area = 0.5 * abs(np.dot(xs, np.roll(ys, -1)) - np.dot(ys, np.roll(xs, -1)))
assert abs(area - 0.4) < 1e-6 and abs((F1 - F0) * (I1 - I0) - 0.4) < 1e-12
assert abs(sum(v * v for v in z(0.7, 1.3)) / 2 - 1.3) < 1e-12

ALT = ("Two pictures of the same motion. On the left five circles about the origin of the plane of q and p, with arrows "
       "that run clockwise. On the right the circles are five horizontal lines over the angle from minus pi to pi, with "
       "arrows to the right. A curved cell between two circles on the left is a rectangle on the right.")


@figure("c8-cano-opening", size=(5.1, 2.4), panels=2, share=False, ratios=(1.0, 1.15), aspect="equal", alt=ALT)
def opening(a, b):
    a.region([z(f, I0) for f in np.linspace(F0, F1, 40)] + [z(f, I1) for f in np.linspace(F1, F0, 40)],
             color="accent", k=0.6)
    a.axes(-2.6, 2.6, -2.6, 2.6, xlabel="q", ylabel="p", xticks=(), yticks=(), zero="")
    for i in LEVELS:
        a.path([z(f, i) for f in np.linspace(0, 2 * math.pi, 181)], color="ink", width=style.VECTOR, closed=True)
        a.path([z(f, i) for f in np.linspace(-1.2, -0.75, 12)], color="ink", width=style.VECTOR, arrow="->")
    a.point((0, 0), hollow=True, r=2.0)

    b.region([(F0, I0), (F1, I0), (F1, I1), (F0, I1)], color="accent", k=0.6)
    b.view(-4.1, 4.3, -1.2, 4.6)
    b.axes(-math.pi, math.pi, 0, 3.2, xlabel=r"\varphi", ylabel="I", xticks=(-math.pi, math.pi),
           xticklabels=(r"-\pi", r"\pi"), yticks=(1, 2), zero="0", bare=("y1", "y2"))
    for i in (1, 2):
        b.label((-math.pi, i), str(i), pos="left", size="footnotesize", gap=3)
    for i in LEVELS:
        b.segment((-math.pi, i), (math.pi, i), color="ink", width=style.VECTOR)
        b.path([(-1.6, i), (-1.1, i)], color="ink", width=style.VECTOR, arrow="->")
    for s in (-1, 1):
        b.segment((s * math.pi, 0), (s * math.pi, 3.0), color="muted", width=style.CTRL, dash="dashed")
