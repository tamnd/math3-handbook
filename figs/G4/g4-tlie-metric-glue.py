"""G4, Chapter 7, fig:tlie-metric-glue.

Two panels over the angle theta in [-pi, pi] of S^1. (a) A smooth partition of unity psi_1 + psi_2 = 1 with
psi_1 = F(0.8 - sin theta)/(F(0.8 - sin theta) + F(sin theta + 0.8)), where F(t) = exp(-1/t) for t > 0 and F(t) = 0
otherwise, and psi_2 = 1 - psi_1. So psi_1 = 0 where sin theta >= 0.8, near the north pole theta = pi/2, and psi_2 = 0
where sin theta <= -0.8, near the south pole. (b) The metrics of the stereographic charts of S^1 from the north pole,
u_1 = cos theta/(1 - sin theta), and from the south pole, u_2 = cos theta/(1 + sin theta), as functions g_i(theta)
with g_i = (du_i/d theta)^2, so g_1 = 1/(1 - sin theta)^2 and g_2 = 1/(1 + sin theta)^2, cut at the height 4; and the
glued metric g = psi_1 g_1 + psi_2 g_2.

The program checks the formulas for g_1 and g_2 against finite differences of u_1 and u_2, that psi_1 + psi_2 = 1
with 0 <= psi_i <= 1, that psi_i g_i is 0 where g_i is not defined, and that g lies between 0.25 and 1 on a grid of
2001 points, so that it is smooth and positive on all of S^1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def F(t):
    return math.exp(-1 / t) if t > 0 else 0.0


def psi1(th):
    s = math.sin(th)
    a, b = F(0.8 - s), F(s + 0.8)
    return a / (a + b)


def g1(th):
    d = 1 - math.sin(th)
    return 1 / d ** 2 if d > 1e-12 else math.inf


def g2(th):
    d = 1 + math.sin(th)
    return 1 / d ** 2 if d > 1e-12 else math.inf


def glued(th):
    p = psi1(th)
    s = math.sin(th)
    return (p * g1(th) if s < 0.8 else 0.0) + ((1 - p) * g2(th) if s > -0.8 else 0.0)


def u1(th):
    return math.cos(th) / (1 - math.sin(th))


def u2(th):
    return math.cos(th) / (1 + math.sin(th))


H = 1e-6
for th in np.linspace(-math.pi + 0.05, math.pi - 0.05, 41):
    if abs(th - math.pi / 2) > 0.2:
        d = (u1(th + H) - u1(th - H)) / (2 * H)
        assert abs(d * d - g1(th)) < 1e-5 * g1(th)
    if abs(th + math.pi / 2) > 0.2:
        d = (u2(th + H) - u2(th - H)) / (2 * H)
        assert abs(d * d - g2(th)) < 1e-5 * g2(th)
TH = np.linspace(-math.pi, math.pi, 2001)
for th in TH:
    p = psi1(th)
    assert 0 <= p <= 1
    if math.sin(th) >= 0.8:
        assert p == 0
    if math.sin(th) <= -0.8:
        assert p == 1
    assert 0.25 - 1e-12 <= glued(th) <= 1 + 1e-12
ALT = ("Two panels over one interval of angles. On the left, two smooth curves that add up to one: one is zero "
       "around a point on the right, and the other is zero around a point on the left. On the right, two curves "
       "that each shoot up at one of these points, and a third curve between them that stays low and positive "
       "everywhere.")


def ticks(ax, ymax, yticks):
    ax.axes(-math.pi, math.pi, 0, ymax, xlabel=r"\theta", ylabel="",
            xticks=(-math.pi, -math.pi / 2, math.pi / 2, math.pi),
            xticklabels=(r"-\pi", r"-\pi/2", r"\pi/2", r"\pi"), yticks=yticks, origin=(0.0, 0.0), halo=True)


@figure("g4-tlie-metric-glue", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def metric_glue(a, b):
    ticks(a, 1.2, (1,))
    a.function(psi1, -math.pi, math.pi, n=400, color="series1", width=1.0)
    a.function(lambda t: 1 - psi1(t), -math.pi, math.pi, n=400, color="series2", width=1.0)
    a.label((-2.6, 1.0), r"\psi_1", pos="above", color="series1", size="footnotesize")
    a.label((math.pi / 2, 1.0), r"\psi_2", pos="above", color="series2", size="footnotesize")
    ticks(b, 4.2, (2, 4))
    for f, col in ((g1, "series1"), (g2, "series2")):
        runs, run = [], []
        for t in np.linspace(-math.pi, math.pi, 801):
            if f(t) <= 4:
                run.append((t, f(t)))
            elif run:
                runs.append(run)
                run = []
        if run:
            runs.append(run)
        for r in runs:
            b.path(r, color=col, width=0.8, dash="dashed")
    b.function(glued, -math.pi, math.pi, n=800, color="ink", width=1.1)
    b.label((math.pi / 2 - 0.55, 3.6), "g_1", pos="left", color="series1", size="footnotesize")
    b.label((-math.pi / 2 + 0.55, 3.6), "g_2", pos="right", color="series2", size="footnotesize")
    b.label((math.pi / 2, glued(math.pi / 2)), "g", pos="above", gap=3.0, size="footnotesize")
