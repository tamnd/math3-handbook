"""S18, Chapter 8, fig:logl-gunter (05-logl-tables.md).

A logarithmic scale (the mark x at 10 log x). Dividers first span 1 to 3 (light), then move to span 2 to 6:
10 log 2 + 10 log 3 = 10 log 6.
"""
import math

from mhb.figlib import FULL, figure

X = lambda v: 10 * math.log10(v)
assert abs(X(2) + (X(3) - X(1)) - X(6)) < 1e-12
H = 1.9


def dividers(c, a, b, color, dash="solid"):
    top = ((a + b) / 2, H)
    c.segment(top, (a, 1.0), color=color, dash=dash, width=0.9)
    c.segment(top, (b, 1.0), color=color, dash=dash, width=0.9)
    c.point(top, color=color, r=1.5)


@figure("s18-logl-gunter", size=(FULL, 1.6), aspect="auto", alt="A ruler with a logarithmic scale from 1 to 10. A light dashed pair of dividers spans the marks 1 and 3. An arrow shows the dividers moving to the right, where a dark pair spans the marks 2 and 6.")
def fig(c):
    c.polygon([(-0.3, 0), (10.3, 0), (10.3, 1), (-0.3, 1)], color="muted", width=0.5)
    for v in range(1, 11):
        c.segment((X(v), 1), (X(v), 0.55), width=0.6)
        c.label((X(v), 0.55), str(v), pos="below", size="scriptsize", gap=1)
    for v in [1 + k / 10 for k in range(1, 10)] + [2.5, 3.5, 4.5]:
        c.segment((X(v), 1), (X(v), 0.78), width=0.4)
    dividers(c, X(1), X(3), "muted", dash="dashed")
    dividers(c, X(2), X(6), "accent")
    c.arrow((X(3) / 2 + 0.3, H + 0.1), ((X(2) + X(6)) / 2 - 0.3, H + 0.1), color="muted")
    c.text((X(3) / 2, H + 0.15), "length from 1 to 3", pos="above", size="scriptsize", color="muted")
    c.text(((X(2) + X(6)) / 2, H + 0.15), "put at 2: ends at 6", pos="above", size="scriptsize", color="accent")
