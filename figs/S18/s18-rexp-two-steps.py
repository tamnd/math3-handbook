"""S18, Chapter 3, fig:rexp-two-steps (03-rexp-laws.md).

A number line from 0 to 4.5 with the points 2, 2^sqrt2 ~ 2.665 and 4, and two arcs: raise to the power sqrt 2,
twice. (2^sqrt2)^sqrt2 = 2^(sqrt2 * sqrt2) = 2^2 = 4.
"""
import math

from mhb.figlib import FULL, figure

R2 = math.sqrt(2)
A, B, C = 2.0, 2 ** R2, (2 ** R2) ** R2
assert abs(C - 4) < 1e-12 and 2.665 < B < 2.6652


def arc(c, p, q, h):
    m = (p + q) / 2
    pts = [(p + (q - p) * t, 4 * h * t * (1 - t)) for t in [i / 40 for i in range(41)]]
    c.path(pts[1:-1], color="accent", arrow="->", width=1.0)
    c.label((m, h), r"(\,\cdot\,)^{\sqrt{2}}", pos="above", color="accent")


@figure("s18-rexp-two-steps", size=(FULL, 1.3), aspect="auto", alt="A number line from 0 to 4.5 with dots at 2, at 2 to the root 2 (about 2.665) and at 4. An arc labelled 'to the power root 2' goes from 2 to 2.665, and a second one from 2.665 to 4.")
def two_steps(c):
    c.number_line(0, 4.5, step=0.5, y=0, over=0.15, every=2)
    c.points([(A, 0), (B, 0), (C, 0)], color="accent")
    arc(c, A, B, 0.5)
    arc(c, B, C, 0.75)
    c.label((B, 0), r"2^{\sqrt{2}}", pos="below", color="accent", gap=12)
