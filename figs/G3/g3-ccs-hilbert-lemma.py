"""G3, Chapter 12, fig:ccs-hilbert-lemma.

Left: the torus x(u, v) = ((2 + cos v) cos u, (2 + cos v) sin u, sin v), with its inner equator v = pi. Right: the
principal curvatures k1 = 1 and k2 = cos v / (2 + cos v), and K = k1 k2 = k2 (one curve), against v in [0, 2 pi], for the unit normal
that points to the core circle of the tube.

The method: the program finds the principal curvatures at sample points as the eigenvalues of the matrix of the shape
operator, from the first and second fundamental forms by central differences, and checks them against the formulas. It
checks that on the inner equator k1 = 1 is a maximum (k1 is constant), k2 = -1 is the minimum, and K = -1.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure


def torus(u, v):
    return np.array([(2 + math.cos(v)) * math.cos(u), (2 + math.cos(v)) * math.sin(u), math.sin(v)])


def principal(u, v, h=1e-4):
    x = torus
    xu = (x(u + h, v) - x(u - h, v)) / (2 * h)
    xv = (x(u, v + h) - x(u, v - h)) / (2 * h)
    xuu = (x(u + h, v) - 2 * x(u, v) + x(u - h, v)) / h ** 2
    xvv = (x(u, v + h) - 2 * x(u, v) + x(u, v - h)) / h ** 2
    xuv = (x(u + h, v + h) - x(u + h, v - h) - x(u - h, v + h) + x(u - h, v - h)) / (4 * h * h)
    core = np.array([2 * math.cos(u), 2 * math.sin(u), 0.0])
    n = np.cross(xu, xv)
    n = n / np.linalg.norm(n)
    if n @ (core - x(u, v)) < 0:
        n = -n
    I = np.array([[xu @ xu, xu @ xv], [xu @ xv, xv @ xv]])
    II = np.array([[n @ xuu, n @ xuv], [n @ xuv, n @ xvv]])
    k = np.sort(np.linalg.eigvals(np.linalg.solve(I, II)).real)
    return k[1], k[0]


def k2(v):
    return math.cos(v) / (2 + math.cos(v))


for u in (0.3, 2.0):
    for v in np.linspace(0, 2 * math.pi, 13):
        a, b = principal(u, v)
        assert abs(a - 1) < 1e-5 and abs(b - k2(v)) < 1e-5
VS = np.linspace(0, 2 * math.pi, 241)
assert abs(k2(math.pi) + 1) < 1e-12 and min(k2(v) for v in VS) >= -1 - 1e-12
ALT = ("Two panels. Left: a torus, a ring like a doughnut, with the circle around its hole drawn in a dark line. Right: "
       "graphs against v from 0 to 2 pi: a horizontal line at height 1 for k1, and a curve for k2, which is also K, "
       "that starts at 1/3, falls to -1 at v = pi and rises again to 1/3.")


@figure("g3-ccs-hilbert-lemma", size=(FULL, 2.0), panels=2, share=False, view=(-60, 35), alt=ALT)
def hilbert_lemma(a, b):
    s = Scene(a)
    s.surface(grid(torus, 0, 2 * math.pi, 0, 2 * math.pi, 64, 32), color="series1", edge="series1", width=0.03,
              k=(0.45, 0.9))
    s.curve([torus(u, math.pi) for u in np.linspace(0, 2 * math.pi, 129)], color="ink", width=1.1, bias=0.25)
    s.draw()
    b.aspect = "auto"
    b.axes(0, 2 * math.pi + 0.6, -1.2, 1.2, xlabel="v", ylabel="", xticks=[math.pi, 2 * math.pi],
           xticklabels=[r"\pi", r"2\pi"], yticks=[-1, 1], zero="")
    b.path([(0, 1), (2 * math.pi, 1)], color="series1", width=1.0)
    b.path([(v, k2(v)) for v in VS], color="series2", width=1.0)
    b.path([(math.pi, -1.2), (math.pi, 1.2)], color="muted", width=0.3, dash="dotted")
    b.label((2 * math.pi, 1), "k_1", pos="right", color="series1", size="footnotesize")
    b.label((2 * math.pi, k2(2 * math.pi)), "k_2 = K", pos="right", color="series2", size="footnotesize")
