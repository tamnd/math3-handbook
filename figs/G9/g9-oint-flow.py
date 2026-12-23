"""G9, Chapter 4, fig:oint-flow. A field on the circle and the graph of its flow for a short time.

The field on the circle R/Z is v(x) = sin(2 pi x)/(2 pi). Its zeros are x = 0 with v'(0) = 1 and x = 1/2 with v'(1/2) = -1.
The flow solves tan(pi x(t)) = e^t tan(pi x). The graph is that of theta_{-t} for t = 0.8. The program checks the flow
against small steps, that the fixed points are the two zeros, and the signs of 1 - d theta_{-t}.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TIME = 0.8


def v(x):
    return math.sin(2 * math.pi * x) / (2 * math.pi)


def flow(t, x):
    """The flow on [-1/2, 1/2], where the end points are the same zero."""
    if abs(abs(x) - 0.5) < 1e-12:
        return x
    return math.atan(math.exp(t) * math.tan(math.pi * x)) / math.pi


for x0 in (-0.4, -0.1, 0.05, 0.3):
    x, n = x0, 4000
    for _ in range(n):
        k = v(x - TIME / n / 2 * v(x))
        x -= TIME / n * k
    assert np.allclose(x, flow(-TIME, x0), atol=1e-6)
XS = np.linspace(-0.25, 0.75, 241)


def back(x):
    """theta_{-t} on [-1/4, 3/4], continued over the zero 1/2."""
    return flow(-TIME, x) if x <= 0.5 else 1 + flow(-TIME, x - 1)


assert all((back(x) - x) * v(x) < 0 for x in XS if abs(x) > 1e-3 and abs(x - 0.5) > 1e-3)
INDEX = {}
for z in (0.0, 0.5):
    slope = (back(z + 1e-5) - back(z - 1e-5)) / 2e-5
    INDEX[z] = int(np.sign(1 - slope))
    assert INDEX[z] == np.sign(v(z + 1e-6)) and np.allclose(back(z), z)
assert INDEX == {0.0: 1, 0.5: -1} and sum(INDEX.values()) == 0

ALT = ("Two panels. On the left, a circle with arrows along it. They lead away from the marked point 0 and into the marked point "
       "one half. On the right, a square with its diagonal and a curve near it, which crosses the diagonal at 0 with the sign "
       "plus 1 and at one half with the sign minus 1.")


@figure("g9-oint-flow", size=(FULL * 0.85, 2.15), panels=2, share=False, alt=ALT)
def flow_figure(a, b):
    a.view(-1.55, 1.55, -1.35, 1.35)
    a.circle((0, 0), 1.0, color="muted", width=0.8)
    for x in np.linspace(0, 1, 17)[:-1]:
        s = v(x) * 2 * math.pi
        if abs(s) < 1e-9:
            continue
        t0, dt = 2 * math.pi * x, 0.36 * s
        a.path([(math.cos(t), math.sin(t)) for t in np.linspace(t0 - dt / 2, t0 + dt / 2, 12)], color="series1", width=1.3,
               arrow="->")
    for x, name, pos in ((0, "0", "right"), (0.5, r"\tfrac{1}{2}", "left")):
        p = (math.cos(2 * math.pi * x), math.sin(2 * math.pi * x))
        a.point(p, color="ink", r=2.0)
        a.label(p, name, pos=pos, gap=5)

    lo, hi = -0.25, 0.75
    b.view(lo - 0.18, hi + 0.12, lo - 0.18, hi + 0.10)
    b.polygon([(lo, lo), (hi, lo), (hi, hi), (lo, hi)], color="muted", width=0.6)
    b.segment((lo, lo), (hi, hi), color="series2", width=1.3)
    b.path([(x, back(x)) for x in XS if lo <= back(x) <= hi], color="series1", width=1.4)
    for x, s, name in ((0.0, INDEX[0.0], "0"), (0.5, INDEX[0.5], r"\tfrac{1}{2}")):
        b.point((x, x), color="ink", r=2.0)
        b.label((x, x), "+1" if s > 0 else "-1", pos="above left", gap=4)
        b.segment((x, lo - 0.012), (x, lo + 0.012), color="ink", width=0.7)
        b.label((x, lo), name, pos="below", gap=5)
    b.label((-0.12, -0.12), r"\Delta", pos="below right", color="series2", gap=3)
    b.label((0.25, back(0.25)), r"\Gamma", pos="below right", color="series1", gap=3)
