"""D2, Chapter 11, fig:acf-opening. The relief of |1/(2 - e^z)|, cut off at the height 3.

The method: the program samples h(x, y) = min(|1/(2 - e^(x+iy))|, 3) on a grid over -1.5 <= x <= 2.5 and
-8.5 <= y <= 8.5 and draws the grid cells as white quadrilaterals from back to front, so that the near ones hide the
far ones. The cells that reach the height 1 near the pole log 2 are coloured, those near log 2 +- 2 pi i are grey.
It checks that 2 - e^z vanishes at the three poles, that the pole log 2 is the nearest to 0, and that the next ones
are at the distance 6.3213.
"""

import cmath
import math

from mhb.figlib import FULL, figure, style, tint

X0, X1, Y0, Y1 = -1.5, 2.5, -8.5, 8.5
NX, NY = 32, 85
CAP = 3.0
UP = 1.2  # the height of the relief per unit of |f|, in the units of the plane
POLES = [complex(math.log(2), 2 * math.pi * k) for k in (-1, 0, 1)]
for p in POLES:
    assert abs(2 - cmath.exp(p)) < 1e-12
assert abs(POLES[1]) < min(abs(POLES[0]), abs(POLES[2]))
assert round(abs(POLES[2]), 4) == 6.3213


def h(x, y):
    w = 2 - cmath.exp(complex(x, y))
    return CAP if abs(w) < 1 / CAP else min(CAP, 1 / abs(w))


XS = [X0 + (X1 - X0) * i / NX for i in range(NX + 1)]
YS = [Y0 + (Y1 - Y0) * j / NY for j in range(NY + 1)]
H = [[h(x, y) for y in YS] for x in XS]

ALT = ("A relief over a rectangle of the complex plane, with the real part from -1.5 to 2.5 going back and the "
       "imaginary part from -8.5 to 8.5 going across. The surface is low and flat on the left half, where the real "
       "part is negative, and rises to three tall spikes, cut off at the height 3, at the real part log 2 and "
       "the imaginary parts 0 and plus or minus 2 pi. The middle spike, at log 2 on the real axis, is coloured. Beyond "
       "the spikes, for a large real part, the surface is low again.")


@figure("d2-acf-opening", size=(FULL, 2.6), view=(-12, 28), alt=ALT)
def opening(c):
    cells = []
    for i in range(NX):
        for j in range(NY):
            pts = [(XS[a], YS[b], UP * H[a][b]) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
            cx, cy = (XS[i] + XS[i + 1]) / 2, (YS[j] + YS[j + 1]) / 2
            top = max(H[a][b] for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))) >= 1
            near0 = abs(complex(cx, cy) - POLES[1]) < 1
            fill = tint("series1", 0.55) if top and near0 else (tint("muted", 0.75) if top else "white")
            depth = float(c.camera.depth((cx, cy, sum(p[2] for p in pts) / 4)))
            cells.append((depth, pts, fill))
    for _, pts, fill in sorted(cells, key=lambda t: t[0]):
        c.polygon(pts, fill=fill, color="muted", width=style.GRID)
    for k, p in zip((-1, 0, 1), POLES):
        name = r"\log 2" if k == 0 else (r"\log 2 + 2\pi i" if k == 1 else r"\log 2 - 2\pi i")
        c.label((p.real, p.imag, UP * CAP), name, pos="above", size="footnotesize",
                color="series1" if k == 0 else "ink")
    c.label((X1, Y0, 0), r"\operatorname{Re} z", pos="below", size="footnotesize")
    c.label((X0, Y1, 0), r"\operatorname{Im} z", pos="right", size="footnotesize", gap=4.5)
