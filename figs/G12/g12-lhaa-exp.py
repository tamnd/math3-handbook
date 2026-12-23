"""G12, Chapter 5, fig:lhaa-exp.

(a) A section through the center of the ball of radius pi of the rotation vectors, with rings whose darkness follows the
density (sin(t/2)/(t/2))^2 of Haar measure. (b) The density as a function of the angle t.

The program compares the density with |det((1 - exp(-A))/A)| for the matrix A of ad X on R^3, |X| = t, by the series, and
checks the end value 4/pi^2 and the fall from the center to the boundary.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint


def density(t):
    return 1.0 if t == 0 else (math.sin(t / 2) / (t / 2)) ** 2


for t in (0.4, 1.3, 2.2, math.pi):
    n = np.array([2.0, -1.0, 2.0]) / 3 * t
    a = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
    s, term = np.zeros((3, 3)), np.eye(3)
    for k in range(1, 40):
        s += term
        term = term @ -a / (k + 1)
    assert math.isclose(abs(np.linalg.det(s)), density(t), abs_tol=1e-10)
assert math.isclose(density(math.pi), 4 / math.pi ** 2, abs_tol=1e-12)
N = 16
MID = [density((i + 0.5) * math.pi / N) for i in range(N)]
assert all(u > v for u, v in zip(MID, MID[1:]))
ALT = ("On the left a disk that is dark at the center and gets lighter toward its boundary. On the right a curve that falls "
       "from 1 at the angle 0 to about 0.4 at the angle pi.")
X, Y = 4.4 / math.pi, 2.5


def white(d):
    """The share of white: 0.15 at the density 1, 0.95 at 4/pi^2."""
    lo = 4 / math.pi ** 2
    return 0.95 - 0.8 * (d - lo) / (1 - lo)


@figure("g12-lhaa-exp", size=(FULL, 2.25), panels=2, share=False, ratios=(1.0, 1.45), alt=ALT)
def picture(l, r):
    for i in reversed(range(N)):
        l.circle((0, 0), (i + 1) * math.pi / N, color=None, fill=tint("accent", white(MID[i])), layer=1)
    l.circle((0, 0), math.pi, color="ink", width=1.0)
    l.arrow((0, 0), (math.pi * math.cos(0.5), math.pi * math.sin(0.5)), color="ink", width=0.9)
    l.point((0, 0), r=1.6)
    l.label((math.pi * math.cos(0.5), math.pi * math.sin(0.5)), r"\pi\mathbf{n}", pos="above right", gap=2)
    e = 4 / math.pi ** 2
    r.axes(0, X * math.pi, 0, Y, xlabel=r"\theta", ylabel="", xticks=[X * math.pi / 2, X * math.pi],
           xticklabels=[r"\frac{\pi}{2}", r"\pi"], yticks=[Y * e, Y], yticklabels=[r"4/\pi^2", "1"], over=0.35)
    r.helper((0, Y * e), (X * math.pi, Y * e))
    r.helper((X * math.pi, 0), (X * math.pi, Y * e))
    r.curve([(X * t, Y * density(t)) for t in np.linspace(0, math.pi, 160)])
    r.point((X * math.pi, Y * e), color="accent", r=1.9)
    r.label((X * 1.6, Y * density(1.6)), r"\Big(\frac{\sin(\theta/2)}{\theta/2}\Big)^2", pos="above right", gap=3,
            box=(1.9, 0.8), color="accent")
    l.caption, r.caption = "", ""
