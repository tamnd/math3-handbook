"""G16, Chapter 9, fig:jhol-wirtinger. The value of omega on unit squares with the side v, as a function of the angle.

The program takes the unit vectors in the space of dimension 4 and asserts that w is orthogonal to v, that the area of
the square is 1, and that omega_0(v, w) is the cosine of the angle between Jv and w.
"""

import math

import numpy as np

from mhb.figlib import figure

v, n = np.array([1, 0], complex), np.array([0, 1], complex)   # n is orthogonal to v and to Jv = iv
real = lambda x, y: float(np.vdot(x, y).real)
omega = lambda x, y: float(np.vdot(x, y).imag)
ANGLES = (math.radians(35), math.radians(90), math.radians(140))
for t in np.linspace(0, math.pi, 37):
    w = math.cos(t) * 1j * v + math.sin(t) * n
    assert abs(real(v, w)) < 1e-12 and math.isclose(real(w, w), 1)
    assert math.isclose(real(1j * v, w), math.cos(t), abs_tol=1e-12)
    assert math.isclose(omega(v, w), math.cos(t), abs_tol=1e-12)
    assert math.isclose(real(v, v) * real(w, w) - real(v, w)**2, 1)

COL = ("series1", "series2", "series3")
ALT = ("Two panels. On the left a half circle with four arrows from its center: one to the right with the name J v, and "
       "three colored ones at the angles 35, 90 and 140 degrees from it. A small circle with a dot at the center has "
       "the name v. On the right the graph of the cosine from 0 to pi, which falls from 1 to minus 1, with three dots "
       "in the colors of the arrows. The middle dot is at the height 0.")


@figure("g16-jhol-wirtinger", size=(5.0, 2.2), panels=2, share=False, ratios=(1, 1.25), alt=ALT)
def draw(a, b):
    a.arc((0, 0), 1, 0, 180, color="light", width=0.6)
    a.arrow((0, 0), (1, 0), color="ink", width=1.0)
    a.label((1, 0), "Jv", pos="right")
    for t, col, pos in zip(ANGLES, COL, ("above right", "above", "above left")):
        p = np.array([math.cos(t), math.sin(t)])
        a.arrow((0, 0), p, color=col, width=1.2)
        a.label(p, "w", pos=pos, color=col)
    a.angle((0, 0), (1, 0), (math.cos(ANGLES[0]), math.sin(ANGLES[0])), r=22)
    a.label((0.5 * math.cos(ANGLES[0] / 2), 0.5 * math.sin(ANGLES[0] / 2)), r"\vartheta", pos="center", gap=0)
    a.point((0, 0), color="ink", hollow=True, r=3.4)
    a.point((0, 0), color="ink", r=1.0)
    a.label((0, 0), "v", pos="below", gap=5)
    a.view(-1.15, 1.35, -0.35, 1.25)
    a.caption = "three unit vectors"
    t = np.linspace(0, math.pi, 121)
    b.path(np.stack([t, np.cos(t)], axis=-1), color="ink", width=1.2)
    b.axes(0, math.pi, -1, 1, xlabel=r"\vartheta", ylabel=r"\omega(v, w)", xticks=(math.pi / 2, math.pi),
           xticklabels=("", ""), yticks=(-1, 1), over=0.35)
    b.label((math.pi / 2, 0), r"\frac{\pi}{2}", pos="below left", size="footnotesize")
    b.label((math.pi, 0), r"\pi", pos="above", size="footnotesize", gap=3)
    for s, col in zip(ANGLES, COL):
        b.point((s, math.cos(s)), color=col, r=2.4)
    b.view(-0.5, math.pi + 0.55, -1.2, 1.75)
    b.caption = r"the value $\cos\vartheta$"
