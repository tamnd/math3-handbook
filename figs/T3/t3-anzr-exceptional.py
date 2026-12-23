"""T3, Chapter 6, fig:anzr-exceptional. The region of thm:anzr-characters for a fixed q, not to scale.

The program draws sigma >= 1 - c/log(q(|t| + 2)) with q = 3 and the much too large constant c = 0.8."""

from math import log

from mhb.figlib import FULL, figure

Q, C, T, END = 3, 0.8, 12, 1.32


def edge(t):
    return 1 - C / log(Q * (abs(t) + 2))


X0 = edge(0)
EDGE = [(edge(t / 8), t / 8) for t in range(-8 * T, 8 * T + 1)]
assert 0.5 < X0 < 0.6 and all(X0 <= x < 0.85 for x, t in EDGE)
ALT = ("The plane with sigma across and t upward. A shaded region covers everything to the right of a curve that lies to "
       "the left of the vertical line sigma = 1. The curve is farthest from this line at t = 0 and comes nearer to it as "
       "t goes up or down. On the real axis the segment from the curve to the point 1 is thick, and a dot on it marks a "
       "possible zero.")


@figure("t3-anzr-exceptional", size=(FULL * 0.7, 2.5), aspect="auto", alt=ALT)
def exceptional(c):
    c.region(EDGE + [(1.24, T), (1.24, -T)], k=0.85)
    c.curve(EDGE, color="accent", width=1.2)
    c.segment((1, -T), (1, T), color="muted", width=0.7, dash="dashed")
    c.axes(0.4, END, -T, T, xlabel=r"\sigma", ylabel="t", xticks=(), yticks=(), origin=(0.4, 0), over=0.03, zero="")
    c.segment((X0, 0), (1, 0), color="ink", width=2.4)
    c.point((0.82, 0), color="ink", r=2.4)
    c.label((0.82, 0), r"\beta_1", pos="above", gap=5)
    c.label((1, 0), "1", pos="below right", size="footnotesize", gap=3)
    c.label((X0, 0), r"1 - \frac{c}{\log 2q}", pos="below left", size="footnotesize", gap=4)
