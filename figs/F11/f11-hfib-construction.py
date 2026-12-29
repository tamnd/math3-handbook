"""F11, Chapter 9, fig:hfib-construction. The Hopf construction for an H-space A.

Left panel: the suspension Sigma A, drawn as the poles N (left) and S (right) with four meridians between them, one
of them, merid(a), in the accent color. Over each pole stands the fiber A as a vertical segment. A point u on the
fiber over N and the point mu(a, u) on the fiber over S are joined by a curved arrow in the accent color: transport
along merid(a) moves the fiber by mu(a, -).

Right panel: the total space as the join A * A, drawn as two vertical copies of A, the left one for the points
inl(u) and the right one for the points inr(v), with grey segments glue(u, v) between them. The segment from inl(u)
to inr(mu(a, u)) is in the accent color. The heights of u and of mu(a, u) are the same in both panels. The program
checks that the four meridians start at N and end at S, and that the marked points lie on their fibers.
"""

import math

import numpy as np

from mhb.figlib import figure

W, H = 4.8, 2.4
N, S = np.array([0.35, 0.55]), np.array([2.05, 0.55])      # the poles of Sigma A
F0, F1 = 1.0, 2.05                                           # the bottom and the top of each fiber
YU, YV = 1.3, 1.78                                           # the heights of u and of mu(a, u)
XL, XR = 3.0, 4.45                                           # the two copies of A in the join
BULGE = [0.3, 0.1, -0.1, -0.3]                               # the meridians; the one with 0.1 is merid(a)


def meridian(b):
    t = np.linspace(0, 1, 61)
    pts = np.stack([N[0] + (S[0] - N[0]) * t, N[1] + b * 4 * t * (1 - t)], axis=1)
    assert np.allclose(pts[0], N) and np.allclose(pts[-1], S)
    return pts


assert F0 < YU < F1 and F0 < YV < F1
TRANS = np.array([[N[0] + (S[0] - N[0]) * t, YU + (YV - YU) * (1 - math.cos(math.pi * t)) / 2
                   + 0.12 * math.sin(math.pi * t)] for t in np.linspace(0, 1, 61)])
assert np.allclose(TRANS[0], (N[0], YU)) and np.allclose(TRANS[-1], (S[0], YV))

ALT = ("Left: two points N and S joined by four arcs, the meridians; one arc, merid(a), is colored. Above N and "
       "above S stand two vertical segments, each a copy of A. A colored arrow goes from a point u on the left "
       "segment to the point mu(a, u) on the right segment. Right: two vertical segments, inl of A and inr of "
       "A, with many grey segments between them; the colored one goes from inl(u) to inr(mu(a, u)).")


@figure("f11-hfib-construction", size=(W, H), alt=ALT)
def construction(c):
    c.view(0, W, 0.0, H)
    for b in BULGE:
        c.path(meridian(b), color="accent" if b == 0.1 else "ink", width=1.1 if b == 0.1 else 0.7)
    c.label(meridian(0.1)[30], r"\mathrm{merid}(a)", pos="above", size="footnotesize", color="accent", gap=1.5)
    for p, name, side in ((N, r"\mathrm{N}", "left"), (S, r"\mathrm{S}", "right")):
        c.point(p, r=1.8)
        c.label(p, name, pos=side, size="footnotesize")
        c.path([p, (p[0], F0)], color="muted", width=0.4, dash="dashed")
        c.segment((p[0], F0), (p[0], F1), color="ink", width=1.1)
        c.label((p[0], F1), "A", pos="above", size="footnotesize")
    c.path(TRANS, color="accent", width=0.9, arrow="->")
    c.point((N[0], YU), r=1.8, color="accent")
    c.label((N[0], YU), "u", pos="left", size="footnotesize")
    c.point((S[0], YV), r=1.8, color="accent")
    c.label((S[0], YV), r"\mu(a, u)", pos="right", size="footnotesize")
    c.label(TRANS[30], r"\mu(a, -)", pos="above", size="footnotesize", color="accent", gap=1.5)
    c.label(((N[0] + S[0]) / 2, 0.08), r"\Sigma A", pos="center", size="footnotesize")
    for yl in np.linspace(F0 + 0.05, F1 - 0.05, 6):
        for yr in np.linspace(F0 + 0.05, F1 - 0.05, 6):
            c.segment((XL, yl), (XR, yr), color="light", width=0.4)
    c.segment((XL, F0), (XL, F1), color="ink", width=1.1)
    c.segment((XR, F0), (XR, F1), color="ink", width=1.1)
    c.segment((XL, YU), (XR, YV), color="accent", width=1.1)
    c.point((XL, YU), r=1.8, color="accent")
    c.point((XR, YV), r=1.8, color="accent")
    c.label((XL, YU), r"\mathrm{inl}(u)", pos="left", size="footnotesize")
    c.label((XR, YV), r"\mathrm{inr}(\mu(a, u))", pos="above right", size="footnotesize")
    c.label(((XL + XR) / 2, 0.75), r"A * A", pos="center", size="footnotesize")
