"""N15, Chapter 10, fig:stei-polyhedron. The condition |x^2 - 2| <= 1 and the image of the line in a box."""

import numpy as np

from mhb.figlib import FULL, figure

R3 = np.sqrt(3)


def f(x):
    return x * x - 2


def image(x):
    return np.column_stack([f(x), x / 2])


K = np.linspace(1, R3, 60)
assert np.allclose([f(1), f(R3)], [-1, 1]) and np.all(abs(f(K)) <= 1 + 1e-12)
assert abs(image(K)[0, 0] + 1) < 1e-12 and abs(image(K)[-1, 0] - 1) < 1e-12 and np.all(image(K)[:, 1] < 1)

ALT = ("Left: a parabola with its lowest point at -2, two dashed horizontal lines at the heights -1 and 1, and two thick "
       "intervals on the horizontal axis, where the parabola is between the lines. A dashed oval with the name U is "
       "around the right one, which has the name K. Right: a square around the origin and a parabola that opens to the "
       "right. Its two parts in the square go from the left side to the right side. The upper one has the name F(K).")


@figure("n15-stei-polyhedron", size=(FULL, 2.5), panels=2, alt=ALT)
def draw(a, b):
    for p in (a, b):
        p.view(-2.4, 2.75, -2.35, 2.5)
        p.path([(-2.3, 0), (2.35, 0)], width=0.6, arrow="->")
        p.path([(0, -2.3), (0, 2.25)], width=0.6, arrow="->")
    a.label((2.35, 0), "x", pos="right", gap=3)
    a.label((0, 2.25), "f_1", pos="right", gap=4)
    for y in (-1, 1):
        a.path([(-2.2, y), (2.2, y)], color="muted", width=0.7, dash="dashed")
        a.label((0, y), str(y), pos="above right" if y > 0 else "below right", size="footnotesize", gap=2)
    x = np.linspace(-2.05, 2.05, 160)
    a.path(np.column_stack([x, f(x)]), color="ink", width=1.0)
    a.path([(-R3, 0), (-1, 0)], color="ink", width=2.6)
    a.path([(1, 0), (R3, 0)], color="accent", width=2.6)
    t = np.linspace(0, 2 * np.pi, 90)
    m = (1 + R3) / 2
    a.path(np.column_stack([m + 0.62 * np.cos(t), 0.5 * np.sin(t)]), color="accent", width=0.8, dash="dashed")
    a.label((1.1, 0), "K", pos="above", size="footnotesize", gap=3)
    a.label((m + 0.62 * np.cos(0.9), 0.5 * np.sin(0.9)), "U", pos="above right", size="footnotesize", gap=2)
    b.label((2.35, 0), "f_1", pos="right", gap=3)
    b.label((0, 2.25), "f_2", pos="right", gap=4)
    b.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], fill="accent", opacity=0.15, color="muted", width=0.8)
    b.path(image(x), color="ink", width=0.8)
    b.path(image(-K), color="ink", width=2.2)
    b.path(image(K), color="accent", width=2.2)
    b.label((0.35, 1.0), "F(K)", pos="above right", size="footnotesize", gap=4, color="accent")
    b.label((1, 0), "1", pos="below right", size="footnotesize", gap=2)
    b.label((-1, 0), "-1", pos="above left", size="footnotesize", gap=2)
    a.caption, b.caption = r"$|f_1| \le 1$", "the image in the box"
