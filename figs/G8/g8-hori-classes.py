"""G8, Chapter 6, fig:hori-classes.

A shortest loop of the classes (1, 0), (1, 1), (1, 2), (-1, 1), (1, 3) and (2, 3) on the torus R^2/Z^2, drawn in the unit
square: the segment from a point x to x + (a, b), cut at the integer lines. The program checks the lengths
sqrt(a^2 + b^2) = 1, 1.414, 2.236, 1.414, 3.162 and 3.606 of the pieces.
"""

import math

from mhb.figlib import FULL, figure

CLASSES = (((1, 0), (0.0, 0.5), 1.0), ((1, 1), (0.25, 0.0), 1.414), ((1, 2), (0.0, 0.25), 2.236),
           ((-1, 1), (0.75, 0.0), 1.414), ((1, 3), (0.0, 0.5), 3.162), ((2, 3), (0.0, 0.25), 3.606))


def pieces(x, w):
    """The segments of the unit square that represent the segment from x to x + w."""
    cuts = {0.0, 1.0}
    for c, d in zip(x, w):
        if d:
            cuts |= {(k - c) / d for k in range(-6, 7) if 1e-9 < (k - c) / d < 1 - 1e-9}
    cuts, out = sorted(cuts), []
    for s, t in zip(cuts[:-1], cuts[1:]):
        m = [math.floor(c + (s + t) / 2 * d) for c, d in zip(x, w)]
        out.append([tuple(c + u * d - k for c, d, k in zip(x, w, m)) for u in (s, t)])
    return out


for w, x, l in CLASSES:
    total = sum(math.dist(*s) for s in pieces(x, w))
    assert abs(total - math.hypot(*w)) < 1e-12 and round(total, 3) == l
ALT = ("Six unit squares. Each one shows one closed line of the torus as parallel segments: one horizontal segment, then "
       "lines of the slopes one, two, minus one, three and three halves.")


@figure("g8-hori-classes", size=(FULL, 1.35), panels=6, cols=6, alt=ALT)
def picture(*axes):
    for ax, (w, x, _) in zip(axes, CLASSES):
        ax.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="muted", width=0.7)
        for p, q in pieces(x, w):
            ax.path([p, q], color="accent", width=1.2)
        ax.caption = f"$({w[0]}, {w[1]})$"
