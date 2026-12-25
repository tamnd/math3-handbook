"""N9, Chapter 3, fig:plp-mollify. Two functions on the plane and their mollified copies, on the line x_2 = 0.

The mollifier is the radial one, c exp(-1/(1 - |x/eps|^2)) with eps = 0.4. The copy at x is the integral over s in
(0, eps) of psi(s) 2 pi s M_u(x, s), as in eq:plp-mollified, by the midpoint rule in s and in the angle. The program
checks that the copy of e^{x_1} cos x_2 is the function up to 1e-9, that the copy of |x_1| is |x_1| up to 1e-9 for
|x_1| >= eps, and that it lies above |x_1| at 0.
"""

import math

from mhb.figlib import FULL, figure

EPS, NS, NT = 0.4, 60, 240


def bump(s):
    q = (s / EPS) ** 2
    return math.exp(-1 / (1 - q)) if q < 1 else 0.0


SS = [EPS * (i + 0.5) / NS for i in range(NS)]
WEIGHT = [bump(s) * s for s in SS]
TOTAL = sum(WEIGHT)
ANGLES = [(math.cos(2 * math.pi * (j + 0.5) / NT), math.sin(2 * math.pi * (j + 0.5) / NT)) for j in range(NT)]


def copy(u, x):
    return sum(w * sum(u(x + s * a, s * b) for a, b in ANGLES) / NT for s, w in zip(SS, WEIGHT)) / TOTAL


def f(x, y):
    return math.exp(x) * math.cos(y)


def g(x, y):
    return abs(x)


DOTS = [-1.2 + 0.3 * i for i in range(8)]
assert all(abs(copy(f, x) - f(x, 0)) < 1e-9 for x in DOTS)
assert all(abs(copy(g, x) - abs(x)) < 1e-9 for x in (-1, -0.41, 0.5, 0.9)) and 0.05 < copy(g, 0) < 0.2
NEAR = [-EPS + 2 * EPS * i / 48 for i in range(49)]
COPY = [(x, copy(g, x)) for x in NEAR]
assert all(y >= abs(x) - 1e-9 for x, y in COPY)

ALT = ("Two panels. Left: the graph of e^{x_1} rises to the right, and eight dots of the mollified copy lie on it. "
       "Right: the graph of |x_1| has a corner at 0, and a dashed curve, its mollified copy, cuts the corner above it "
       "between -0.4 and 0.4.")


@figure("n9-plp-mollify", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def mollify(left, right):
    left.axes(-1.3, 1.1, 0, 2.9, xlabel="x_1", ylabel="", xticks=[-1, 1], yticks=[2], over=0.15)
    left.function(lambda x: f(x, 0), -1.3, 1.05, n=200, color="series1", width=1.0)
    for x in DOTS:
        left.point((x, copy(f, x)), color="series2", r=1.7)
    left.caption = r"$e^{x_1} \cos x_2$, harmonic"
    right.axes(-1.1, 1.1, 0, 1.1, xlabel="x_1", ylabel="", xticks=[-1, -EPS, EPS, 1],
               xticklabels=["-1", r"-\varepsilon", r"\varepsilon", "1"], yticks=[1], over=0.12)
    right.path([(-1.05, 1.05), (0, 0), (1.05, 1.05)], color="series1", width=1.0)
    right.path(COPY, color="series2", width=1.1, dash="dashed")
    right.caption = "$|x_1|$, not harmonic"
