"""N15, Chapter 11, fig:berg-extremal. Two extremal functions on the disc and their envelope.

The program checks that the functions stay below the envelope, touch it at the point a, and have the norm 1.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def best(a, x):
    return (1 - a * a) / (np.sqrt(np.pi) * (1 - a * x) ** 2)


def top(x):
    return 1 / (np.sqrt(np.pi) * (1 - x * x))


X = np.linspace(-0.9, 0.9, 181)
for a in (0.0, 0.5):
    assert np.all(best(a, X) <= top(X) + 1e-12) and np.isclose(best(a, a), top(a))
    k = np.arange(400)
    norm = np.pi * np.sum((1 - a * a) ** 2 / np.pi * (k + 1) ** 2 * a ** (2.0 * k) / (k + 1))
    assert np.isclose(norm, 1)

ALT = ("A chart for x between -1 and 1. A horizontal line at height 0.56 has the letter f_0. A second curve starts low on "
       "the left and rises to the right. It crosses the line and has the letter f_1/2. A dashed curve like a bowl lies above "
       "both. It touches the line at x = 0 and the second curve at x = 1/2, and dots mark these two points.")


@figure("n15-berg-extremal", size=(WIDE * 0.75, 2.4), aspect="auto", alt=ALT)
def extremal(c):
    c.view(-1.15, 1.35, -0.3, 2.5)
    c.axes(-1, 1, 0, 2.1, xlabel="x", ylabel="", xticks=(-1, 0.5, 1), yticks=(1, 2),
           xticklabels=("-1", r"\tfrac12", "1"), zero="", over=0.12)
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=2.6)
    x = np.linspace(-0.855, 0.855, 160)
    c.path(np.column_stack([x, top(x)]), color="ink", width=1.0, dash="dashed")
    x = np.linspace(-1, 1, 160)
    c.path(np.column_stack([x, best(0.0, x)]), color="muted", width=1.4)
    c.path(np.column_stack([x, best(0.5, x)]), color="accent", width=1.4)
    c.point((0, best(0.0, 0.0)), r=2.0)
    c.point((0.5, best(0.5, 0.5)), r=2.0)
    c.label((1, best(0.0, 1.0)), "f_0", pos="right", size="footnotesize", gap=3, color="muted")
    c.label((1, best(0.5, 1.0)), "f_{1/2}", pos="right", size="footnotesize", gap=3, color="accent")
