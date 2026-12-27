"""G16, Chapter 7, fig:delz-corrections. The sets of one step in the proof of the uniqueness theorem and the cutoff.

The program asserts that the polygon is a Delzant polygon, that the overlap of V_l and U_(l+1) is the part between
t_l and t_(l+1), and that the cutoff function is 1 up to t_l + eta, 0 from t_(l+1) - eta on, and never increases.
"""

import math

import numpy as np

from mhb.figlib import figure, style

POLY = [(1.0, 0.0), (4.0, 0.0), (4.0, 1.5), (3.0, 2.5), (0.0, 2.5), (0.0, 1.0)]
T = (1.4, 2.4, 3.4)
ETA = 0.15
for i, p in enumerate(POLY):
    u, v = (np.sign(np.subtract(q, p)) for q in (POLY[(i + 1) % 6], POLY[i - 1]))
    assert math.isclose(u[0] * v[1] - u[1] * v[0], 1)


def slab(lo, hi):
    """The part of the polygon with lo <= a_1 <= hi."""
    pts = POLY
    for bound, sign in ((lo, 1), (hi, -1)):
        out = []
        for p, q in zip(pts, pts[1:] + pts[:1]):
            f, g = sign * (p[0] - bound), sign * (q[0] - bound)
            if f >= 0:
                out.append(p)
            if f * g < 0:
                r = f / (f - g)
                out.append((p[0] + r * (q[0] - p[0]), p[1] + r * (q[1] - p[1])))
        pts = out
    return pts


V, U, BOTH = slab(-1, T[1]), slab(T[0], T[2]), slab(T[0], T[1])
span = lambda pts: (min(p[0] for p in pts), max(p[0] for p in pts))
assert np.allclose(span(BOTH), (max(span(V)[0], span(U)[0]), min(span(V)[1], span(U)[1])))
assert np.allclose(span(BOTH), T[:2])


def chi(x):
    r = (x - T[0] - ETA) / (T[1] - T[0] - 2 * ETA)
    if r <= 0:
        return 1.0
    if r >= 1:
        return 0.0
    f, g = math.exp(-1 / r), math.exp(-1 / (1 - r))
    return g / (f + g)


XS = np.linspace(0, 4, 401)
YS = np.array([chi(x) for x in XS])
assert np.all(YS[XS <= T[0] + ETA] == 1) and np.all(YS[XS >= T[1] - ETA] == 0) and np.all(np.diff(YS) <= 0)

ALT = ("Two panels. On the left a hexagon with three dashed vertical lines at t l, t l+1 and t l+2. The part left of "
       "the first line is blue with the label V l, the part between the first two lines is darker, and the part "
       "between the last two is orange with the label U l+1. On the right the graph of a function that is 1 on the "
       "left, falls between t l and t l+1, and is 0 on the right, with the labels Psi l and Phi l+1.")


@figure("g16-delz-corrections", size=(5.2, 2.3), panels=2, alt=ALT)
def draw(a, b):
    a.region(V, color="series1", k=0.8)
    a.region(U, color="series2", k=0.8)
    a.region(BOTH, color="series1", k=0.5)
    a.path(POLY, color="ink", width=style.VECTOR, closed=True)
    for i, t in enumerate(T):
        a.path([(t, -0.25), (t, 2.75)], color="muted", width=style.CTRL, dash="dashed")
        a.label((t, -0.25), ("t_l", "t_{l+1}", "t_{l+2}")[i], pos="below", size="footnotesize")
    a.label((0.75, 1.35), "V_l", pos="center", size="footnotesize", color="series1")
    a.label((2.9, 1.35), "U_{l+1}", pos="center", size="footnotesize", color="series2")
    h = 1.5
    b.path([(-0.1, 0), (4.3, 0)], color="ink", width=style.AXIS, arrow="->")
    b.label((4.3, 0), "a_1", pos="below", size="footnotesize")
    for i, t in enumerate(T[:2]):
        b.path([(t, 0), (t, 2.0)], color="muted", width=style.CTRL, dash="dashed")
        b.label((t, 0), ("t_l", "t_{l+1}")[i], pos="below", size="footnotesize")
    b.path(np.stack([XS, h * YS], axis=-1), color="series1", width=1.5)
    b.label((0, h), "1", pos="left", size="footnotesize")
    b.label((0, 0), "0", pos="below left", size="footnotesize")
    b.label((0.65, h), r"\Psi_l", pos="above", size="footnotesize")
    b.label((3.3, 0), r"\Phi_{l+1}", pos="above", size="footnotesize")
    b.label((1.98, 0.5 * h), r"\chi", pos="right", size="footnotesize", color="series1")
    a.view(-0.15, 4.2, -0.75, 2.85)
    b.view(-0.4, 4.6, -0.75, 2.85)
    a.caption = "the sets"
    b.caption = r"the function $\chi$"
