"""F11, Chapter 6, fig:hits-suspension. The suspension of A with three meridians and the loop they make at N.

The north pole N is at the top and the south pole S at the bottom. A copy of A is a dashed ellipse at the middle
height, with three points a_1, a_2, a_3 on its front. Each point a_k gives the meridian merid(a_k), a curve from N
through a_k down to S with an arrow toward S. The meridians through a_1 and a_2 are in the accent: together they
form the loop merid(a_1) . merid(a_2)^{-1} at N. The program computes each meridian as x = x_k sin(pi t), checks
that it starts at N, passes through a_k and ends at S, that the three meridians meet only at the poles, and that
the labels keep clear of the curves.
"""

import math

import numpy as np

from mhb.figlib import figure, tint

W, H = 3.2, 2.9
X0, TOP, BOT = 1.6, 2.55, 0.35
MID = (TOP + BOT) / 2
N, S = np.array([X0, TOP]), np.array([X0, BOT])
XK = [-0.95, 0.95, 0.3]                      # a_1, a_2, a_3, as offsets from the axis
EA = (1.25, 0.16)                            # the ellipse of the copy of A
T = np.linspace(0, 1, 121)
DY = [-EA[1] * math.sqrt(1 - (x / EA[0]) ** 2) for x in XK]     # the points on the front of the ellipse
AK = [np.array([X0 + x, MID + dy]) for x, dy in zip(XK, DY)]
MER = [np.stack([X0 + x * np.sin(math.pi * T), TOP - (TOP - BOT) * T + dy * np.sin(math.pi * T)], axis=1)
       for x, dy in zip(XK, DY)]
ELL = np.stack([X0 + EA[0] * np.cos(np.linspace(0, 2 * math.pi, 361)),
                MID + EA[1] * np.sin(np.linspace(0, 2 * math.pi, 361))], axis=1)
for p in AK:
    assert np.min(np.linalg.norm(ELL - p, axis=1)) < 0.01
for k in range(3):
    assert np.allclose(MER[k][0], N) and np.allclose(MER[k][-1], S) and np.allclose(MER[k][60], AK[k])
    for j in range(k):
        gap = np.abs(MER[k][1:-1, 0] - MER[j][1:-1, 0])
        assert gap.min() > 0


def clear(q, r):
    return all(np.min(np.linalg.norm(m - q, axis=1)) > r for m in MER)


LBL = {"a1": AK[0] + np.array([-0.2, -0.17]), "a2": AK[1] + np.array([0.2, -0.17]), "a3": AK[2] + np.array([0.17, -0.17])}
for q in LBL.values():
    assert clear(q, 0.1) and np.min(np.linalg.norm(ELL - q, axis=1)) > 0.08
assert clear(MER[0][38] + np.array([-0.45, 0.0]), 0.3) and clear(MER[1][38] + np.array([0.45, 0.0]), 0.3)
ALT = ("A point N at the top and a point S at the bottom. A dashed ellipse at the middle height is the copy of A, "
       "with three points a_1, a_2 and a_3. Three curves go from N through these points down to S. The curves "
       "through a_1 and a_2 are colored and named merid of a_1 and merid of a_2; together they form a loop at N.")


@figure("f11-hits-suspension", size=(W, H), alt=ALT)
def suspension(c):
    c.view(0, W, 0, H)
    c.path(ELL, color="muted", width=0.5, dash="dashed", closed=True)
    c.region([N] + list(MER[1][1:-1]) + [S] + list(MER[0][-2:0:-1]), color="accent", k=0.92)
    for k, m in enumerate(MER):
        if k < 2:
            c.curve(m, width=1.0)
        else:
            c.path(m, color="ink", width=0.6)
        c.path([m[84], m[86]], color="accent" if k < 2 else "ink", width=1.0 if k < 2 else 0.6, arrow="->")
    for k, p in enumerate(AK):
        c.point(p, color="ink")
    c.label(LBL["a1"], "a_1", pos="center", size="footnotesize")
    c.label(LBL["a2"], "a_2", pos="center", size="footnotesize")
    c.label(LBL["a3"], "a_3", pos="center", size="footnotesize")
    c.point(N, r"\mathrm{N}", pos="above", size="footnotesize")
    c.point(S, r"\mathrm{S}", pos="below", size="footnotesize")
    c.label(MER[0][38], r"\mathrm{merid}(a_1)", pos="left", size="footnotesize")
    c.label(MER[1][38], r"\mathrm{merid}(a_2)", pos="right", size="footnotesize")
    c.label((X0 + EA[0] + 0.12, MID), "A", pos="right", size="footnotesize")
