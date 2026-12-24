"""N20, Chapter 7, fig:isop-equality. The unit disc, and a set with the same lengths of the vertical sections and other midpoints.

The second set is |y - m(x)| < sqrt(1 - x^2) with m(x) = 0.35 sin(2x). The program computes both perimeters with x = -cos(t) and
checks that the second one is larger and that the areas are equal.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

T = np.linspace(0, math.pi, 20001)


def curves(c, t):
    x = -np.cos(t)
    m, h = c * np.sin(2 * x), np.sin(t)
    return np.stack([x, m - h], axis=1), np.stack([x, m + h], axis=1)


def length(p):
    return np.linalg.norm(np.diff(p, axis=0), axis=1).sum()


LOW, HIGH = curves(0.35, T)
PER = length(LOW) + length(HIGH)
assert abs(sum(map(length, curves(0, T))) - 2 * math.pi) < 1e-6
loop = np.vstack([LOW, HIGH[::-1]])
q = np.roll(loop, -1, axis=0)
assert abs((loop[:, 0] * q[:, 1] - q[:, 0] * loop[:, 1]).sum() / 2 - math.pi) < 1e-6
assert PER > 2 * math.pi + 0.2, PER
ALT = ("In (a) a disc with nine vertical chords. Their midpoints lie on a horizontal line. In (b) a set with chords of the same "
       "lengths. The midpoints lie on a curve that goes down and then up like a wave, and the set is bent in the same way.")


@figure("n20-isop-equality", size=(FULL * 0.95, 2.3), panels=2, share=True, alt=ALT)
def draw(a, b):
    for ax, c, per in ((a, 0, 2 * math.pi), (b, 0.35, PER)):
        low, high = curves(c, np.linspace(0, math.pi, 121))
        ax.path(np.vstack([low, high[::-1]]), closed=True, color="accent", width=1.2, fill=tint("accent", 0.8), layer=1)
        for x in np.linspace(-0.8, 0.8, 9):
            m, h = c * math.sin(2 * x), math.sqrt(1 - x * x)
            ax.segment((x, m - h), (x, m + h), color="muted", width=0.6)
        s = np.linspace(-1, 1, 81)
        ax.path(np.stack([s, c * np.sin(2 * s)], axis=1), color="ink", width=0.7, dash="dashed")
        for x in np.linspace(-0.8, 0.8, 9):
            ax.point((x, c * math.sin(2 * x)), color="ink", r=1.5)
        ax.caption = f"perimeter {per:.3f}"
