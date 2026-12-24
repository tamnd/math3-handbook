"""G9, Chapter 9, fig:hcob-model. The motion in the plane of the Whitney disc.

The curves are b = a^2 - 1 (gamma) and b = 0 (gamma'). The field is kappa d/db with kappa = (1 - r)^2 for r < 1, where
r = (a/1.8)^2 + ((b + 0.42)/1.0)^2. The program computes the flow and checks that kappa > 0 on the lens and that the moved curve has b > 0.
"""

import numpy as np

from mhb.figlib import FULL, figure

A, B, C = 1.8, 1.0, -0.42
TIME = 6.0


def kappa(a, b):
    r = (a / A) ** 2 + ((b - C) / B) ** 2
    return np.where(r < 1, (1 - r) ** 2, 0.0)


def flow(a, b, time):
    n = 3000
    h = time / n
    for _ in range(n):
        k = kappa(a, b)
        b = b + h * kappa(a, b + h / 2 * k)
    return b


a0 = np.linspace(-1.55, 1.55, 125)
START, END = a0 ** 2 - 1, flow(a0, a0 ** 2 - 1, TIME)
for t in np.linspace(0, 1, 11):
    x = np.linspace(-1, 1, 101)
    assert kappa(x, t * (x * x - 1)).min() > 0.1
assert END.min() > 0.05 and (END >= START - 1e-12).all()

ALT = ("Two panels. In the first a parabola and a horizontal line enclose a lens. Arrows inside a dashed oval point upward. In the "
       "second the middle part of the parabola lies above the line, and a thin dashed curve shows its old place.")


def draw(ax, step):
    ax.view(-2.05, 2.05, -1.6, 1.5)
    t = np.linspace(0, 2 * np.pi, 121)
    if step == 0:
        x = np.linspace(-1, 1, 61)
        ax.region(np.concatenate([np.stack([x, x * x - 1], axis=1), [(1, 0), (-1, 0)]]), color="muted", k=0.72)
    ax.path(np.stack([A * np.cos(t), C + B * np.sin(t)], axis=1), color="muted", width=0.9, dash="dashed", closed=True)
    ax.segment((-2.0, 0), (2.0, 0), color="series2", width=1.5)
    old = np.stack([a0, START], axis=1)
    if step == 0:
        ax.path(old, color="series1", width=1.5)
        for a in (-1.2, -0.72, -0.3, 0.3, 0.72, 1.2):
            for b in (-1.05, -0.62, -0.2):
                k = float(kappa(a, b))
                if k > 0.05 and (abs(a) < 1 or b < -0.5):
                    ax.path([(a, b - 0.17 * k), (a, b + 0.17 * k + 0.08)], color="ink", width=0.8, arrow="->")
        ax.point((-1, 0), "p", pos="below left", r=2.2, gap=4)
        ax.point((1, 0), "q", pos="below right", r=2.2, gap=4)
        ax.label((0, -0.42), "L", pos="center")
        ax.label((1.5, 1.25), r"\gamma", pos="left", color="series1", gap=6)
    else:
        ax.path(old, color="series1", width=0.6, dash="dashed")
        ax.path(np.stack([a0, END], axis=1), color="series1", width=1.5)
        ax.label((0, float(END[62])), r"G_T(\gamma)", pos="above", color="series1", gap=5)
    ax.label((1.9, 0), r"\gamma'", pos="above", color="series2", gap=4)


@figure("g9-hcob-model", size=(FULL, 1.95), panels=2, share=True, alt=ALT)
def model(a, b):
    draw(a, 0)
    draw(b, 1)
