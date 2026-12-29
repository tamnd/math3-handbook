"""C17, Chapter 12, fig:pfol-path. The central path of the program of the volume.

Maximize 3 x_1 + 2 x_2 on the quadrilateral P with corners (0, 0), (3, 0), (3, 1), (0, 2), given by the five rows
x_1 + x_2 <= 4, x_1 + 3 x_2 <= 6, x_1 <= 3, -x_1 <= 0, -x_2 <= 0. The program finds x(t), the minimizer of
-t (3 x_1 + 2 x_2) - sum_i log(b_i - <a_i, x>), by damped Newton steps, for t from 0 to 10^4, and checks the
values of tbl:pfol-volume and the gap 5/t of the dual point y_i = 1/(t s_i).
"""

import numpy as np

from mhb.figlib import figure

A = np.array([[1, 1], [1, 3], [1, 0], [-1, 0], [0, -1]], float)
B = np.array([4, 6, 3, 0, 0], float)
C = np.array([3, 2], float)


def centre(t, x):
    for _ in range(200):
        s = B - A @ x
        g = -t * C + A.T @ (1 / s)
        h = A.T @ np.diag(1 / s**2) @ A
        d = -np.linalg.solve(h, g)
        lam = float(np.sqrt(-g @ d))
        x = x + (d if lam < 0.25 else d / (1 + lam))
        if lam < 1e-11:
            break
    return x


TS = np.concatenate([[0.0], np.geomspace(1e-3, 1e4, 300)])
PATH = []
x = np.array([1.0, 1.0])
for t in TS:
    x = centre(t, x)
    assert np.all(B - A @ x > 0)
    PATH.append(x.copy())
    if t > 0:
        y = 1 / (t * (B - A @ x))
        assert np.allclose(A.T @ y, C) and abs(B @ y - C @ x - 5 / t) < 1e-8 * (1 + 5 / t)
assert np.allclose(PATH[0], [0.8333, 0.7143], atol=5e-5)
TABLE = {1.0: (2.3598, 0.7567), 10.0: (2.9433, 0.9392), 1000.0: (2.9994, 0.9993)}
for t, v in TABLE.items():
    assert np.allclose(centre(t, np.array([1.0, 1.0])), v, atol=5e-5)
MARKS = {t: centre(t, np.array([1.0, 1.0])) for t in (0.3, 1.0, 3.0)}
CORNERS = [(0, 0), (3, 0), (3, 1), (0, 2)]

BOX = (-0.3, 3.6, -0.3, 2.2)


def clip(v):
    """The part of the line 3 x_1 + 2 x_2 = v inside BOX, as two points (upper left first)."""
    x0, x1, y0, y1 = BOX
    pts = [(x, (v - 3 * x) / 2) for x in (x0, x1)] + [((v - 2 * y) / 3, y) for y in (y0, y1)]
    e = 1e-9
    pts = sorted({(round(x, 9), round(y, 9)) for x, y in pts if x0 - e <= x <= x1 + e and y0 - e <= y <= y1 + e})
    return pts[0], pts[-1]


ALT = ("A quadrilateral with corners (0, 0), (3, 0), (3, 1) and (0, 2) in the plane of x_1 and x_2. Thin parallel "
       "lines cross it: the level lines of 3 x_1 + 2 x_2. A thick curve starts at the analytic centre near "
       "(0.83, 0.71), runs to the right with a small rise, and bends up into the corner (3, 1), where the value is "
       "11. Three dots on the curve mark t = 0.3, 1 and 3.")


@figure("c17-pfol-path", size=(3.4, 2.4), alt=ALT)
def path(a):
    a.view(-0.45, 3.7, -0.4, 2.45)
    a.region(CORNERS, color="accent")
    a.path(CORNERS, color="ink", width=0.8, closed=True)
    a.axes(-0.3, 3.5, -0.3, 2.3, xlabel="x_1", ylabel="x_2", xticks=(1, 2, 3), yticks=(1, 2), over=0.2)
    for v in (3, 6, 9, 11):       # level lines 3 x_1 + 2 x_2 = v, clipped to the box of the view
        p, q = clip(v)
        a.segment(p, q, color="muted", width=0.4)
        a.label(p, str(v), pos="left" if p[0] < -0.29 else "above", gap=1.5, size="small")
    a.path([tuple(p) for p in PATH], color="ink", width=1.4)
    a.point(tuple(PATH[0]), "t = 0", pos="above left", size="small")
    for t, p in MARKS.items():
        a.point(tuple(p), f"{t:g}", pos="below", size="small")
    a.point((3, 1), "(3, 1)", pos="right", size="small")
