"""G2, Chapter 2, fig:ipl-two-reflections. The product of two reflections.

(a) The parallel lines l: x = 0 and m: x = d with d = 0.7. The triangle T lies left of l, sigma_l(T) right of m, and
sigma_m sigma_l(T) = T + (2d, 0) left of l again. (b) The lines l (the x-axis) and m (at the angle theta = 50 degrees)
meet at P = O. The triangle T lies below l, sigma_l(T) between l and m, and sigma_m sigma_l(T) is T turned about P by
2 theta = 100 degrees. The program checks both products against the formulas of prop:ipl-two-reflections.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def reflect(x, p, n):
    n = np.asarray(n, float) / np.linalg.norm(n)
    return x - 2 * ((x - p) @ n) * n


def rot(t):
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


# (a) parallel lines
d = 0.7
T1 = np.array([[-2.1, 0.0], [-1.5, 0.0], [-1.95, 0.5]])
S1 = np.array([reflect(x, (0, 0), (1, 0)) for x in T1])
U1 = np.array([reflect(x, (d, 0), (1, 0)) for x in S1])
assert np.allclose(U1, T1 + np.array([2 * d, 0]))
assert S1[:, 0].min() > d and U1[:, 0].max() < 0

# (b) meeting lines
th = math.radians(50)
T2 = np.array([[r * math.cos(math.radians(a)), r * math.sin(math.radians(a))] for r, a in ((1.3, -38), (2.0, -30), (1.6, -14))])
S2 = np.array([reflect(x, (0, 0), (0, 1)) for x in T2])
U2 = np.array([reflect(x, (0, 0), (-math.sin(th), math.cos(th))) for x in S2])
assert np.allclose(U2, np.array([rot(2 * th) @ x for x in T2]))
ang = lambda V: [math.degrees(math.atan2(y, x)) for x, y in V]
assert max(ang(S2)) < 50 and min(ang(U2)) > 50

ALT = ("Two panels. (a) Two parallel vertical lines l and m at distance d. A grey triangle left of l, its mirror "
       "image in l drawn in outline right of m, and the coloured image of that in m, which is the grey triangle "
       "moved right by 2d. (b) Two lines l and m through a point P at the angle theta. A grey triangle below l, its "
       "mirror image in l in outline between the lines, and the coloured image of that in m, which is the grey "
       "triangle turned about P by 2 theta.")


def tri(c, V, kind):
    if kind == "grey":
        c.region(V, color="muted")
        c.polygon(V, color="muted")
    elif kind == "outline":
        c.polygon(V, color="muted", dash="dashed")
    else:
        c.region(V, color="accent")
        c.polygon(V, color="accent")


@figure("g2-ipl-two-reflections", size=(FULL, 2.0), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def two_reflections(a, b):
    a.view(-2.4, 2.4, -0.55, 1.05)
    a.line((0, -1), (0, 1), color="ink")
    a.line((d, -1), (d, 1), color="ink")
    a.label((0, -0.5), r"\ell", pos="left")
    a.label((d, -0.5), "m", pos="right")
    a.arrow((0, 0.85), (d, 0.85), both=True, width=0.6)
    a.label((d / 2, 0.85), "d", pos="above")
    tri(a, T1, "grey")
    tri(a, S1, "outline")
    tri(a, U1, "accent")
    a.label(T1.mean(axis=0), "T", pos="center", color="muted")
    a.arrow(T1[0] + np.array([0, -0.18]), U1[0] + np.array([0, -0.18]), width=0.6)
    a.label((T1[0] + U1[0]) / 2 + np.array([0, -0.18]), "2d", pos="below")
    a.caption = "parallel lines"

    b.view(-0.9, 2.6, -1.35, 2.15)
    b.line((-1, 0), (1, 0), color="ink")
    b.line((0, 0), (math.cos(th), math.sin(th)), color="ink")
    b.label((2.5, 0), r"\ell", pos="above")
    b.label((-0.75 * math.cos(th), -0.75 * math.sin(th)), "m", pos="right")
    b.point((0, 0), "P", pos="above left")
    b.angle((0, 0), (1, 0), (math.cos(th), math.sin(th)), label=r"\theta", r=16)
    tri(b, T2, "grey")
    tri(b, S2, "outline")
    tri(b, U2, "accent")
    b.label(T2.mean(axis=0), "T", pos="center", color="muted")
    v, w = T2[1], U2[1]
    r = float(np.linalg.norm(v))
    b.arc((0, 0), r * 1.0, math.degrees(math.atan2(v[1], v[0])) + 4, math.degrees(math.atan2(w[1], w[0])) - 4,
          color="ink", width=0.6, arrow="->", dash="dotted")
    b.label(rot(math.radians(15)) @ np.array([r, 0]), r"2\theta", pos="right")
    b.caption = "lines that meet"
