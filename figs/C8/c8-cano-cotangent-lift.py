"""C8, Chapter 8, fig:cano-cotangent-lift. The circle map h(q) = q + sin(q)/2 and its lift (h(q), p/(1 + cos(q)/2)).

The band 0 <= p <= 1 has twelve cells of the width pi/6. The program asserts det D = 1 for the lift, and that each
image cell has the area pi/6.
"""

import math

import numpy as np

from mhb.figlib import figure, style


def h(q):
    return q + 0.5 * math.sin(q)


def dh(q):
    return 1 + 0.5 * math.cos(q)


for q in np.linspace(-3, 3, 13):
    d = 1e-5
    # the lift has the triangular derivative with h' and 1/h' on the diagonal
    assert abs((h(q + d) - h(q - d)) / (2 * d) * (1 / dh(q)) - 1) < 1e-9
CUTS = [-math.pi + k * math.pi / 6 for k in range(13)]
for u, v in zip(CUTS[:-1], CUTS[1:]):
    qs = np.linspace(u, v, 4001)
    x, y = qs + 0.5 * np.sin(qs), 1 / (1 + 0.5 * np.cos(qs))
    assert abs(np.sum((y[1:] + y[:-1]) / 2 * np.diff(x)) - math.pi / 6) < 1e-6

ALT = ("Left: a rising curve from minus pi to pi, steeper than the diagonal in the middle and flatter at the ends. Center: "
       "a band of height one cut into twelve equal cells, with every other cell shaded. Right: the image of the band. The "
       "cells in the middle are wide and low, and the cells near the ends are narrow and high.")


@figure("c8-cano-cotangent-lift", size=(5.3, 2.0), panels=3, share=False, alt=ALT)
def lift(a, b, c):
    P = math.pi
    a.view(-4.2, 5.4, -4.2, 4.9)
    a.axes(-P, P, -P, P, xlabel="q", ylabel="h(q)", xticks=(-P, P), xticklabels=(r"-\pi", r"\pi"), yticks=(-P, P),
           yticklabels=(r"-\pi", r"\pi"), over=1.4, zero="")
    a.segment((-P, -P), (P, P), color="muted", width=style.CTRL, dash="dashed")
    a.curve([(q, h(q)) for q in np.linspace(-P, P, 121)])
    top = lambda q: 1.0  # noqa: E731
    for ax, f, g in ((b, lambda q: q, top), (c, h, lambda q: 1 / dh(q))):
        ax.view(-4.2, 5.4, -4.2, 4.9)
        for k, (u, v) in enumerate(zip(CUTS[:-1], CUTS[1:])):
            qs = np.linspace(u, v, 15)
            cell = [(f(u), 0)] + [(f(q), 1.6 * g(q)) for q in qs] + [(f(v), 0)]
            ax.region(cell, color="accent", k=0.6 if k % 2 else 0.88, edge="accent", width=style.CTRL)
        ax.axes(-P, P, 0, 3.4, xlabel="q", ylabel="p", xticks=(-P, P), xticklabels=(r"-\pi", r"\pi"),
                yticks=(1.6, 3.2), yticklabels=("1", "2"), over=0.6, zero="", bare=("y1.6",) if ax is b else ())
    b.label((0, 1.6), "1", pos="above left", size="footnotesize", gap=2)
