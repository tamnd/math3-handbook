from math import pi

from _anpt import zeta
from mhb.figlib import FULL, figure

assert abs(zeta(2) - pi ** 2 / 6) < 1e-12
ZEROS = [14.134725, 21.022040, 25.010858]
assert all(abs(zeta(0.5 + 1j * t)) < 1e-5 for t in ZEROS)
T = 30


def left(t):
    """The left end of the light set that the picture shows at the height t."""
    return 1 - 0.32 / (1 + (t / 14) ** 2) - 0.05


# On the light set (s - 1) zeta(s) has no zero, so zeta'/zeta has no pole there except at 1.
grid = [complex(left(t / 5) + j * 0.05, t / 5) for t in range(1, 5 * T + 1) for j in range(40)]
assert min(abs((s - 1) * zeta(s)) for s in grid) > 0.2
ALT = ("The plane with the real part from 0 to 2 across and the imaginary part from -30 to 30 upward. The half-plane to "
       "the right of the line with real part 1 is shaded, with a lighter margin of varying width to its left. A cross on "
       "the line at the point 1 marks the pole. Six crosses at the real part one half, outside the shaded set, are the "
       "poles at the zeros of zeta.")


def cross(c, x, y, color="ink"):
    for d in (-1, 1):
        c.segment((x - 0.022, y - d * 1.0), (x + 0.022, y + d * 1.0), color=color, width=1.0)


@figure("t3-anpt-line", size=(FULL * 0.62, 3.1), aspect="auto", alt=ALT)
def line(c):
    ts = [k / 4 for k in range(-4 * T, 4 * T + 1)]
    c.region([(left(t), t) for t in ts] + [(2, T), (2, -T)], k=0.88)
    c.region([(1, -T), (2, -T), (2, T), (1, T)], k=0.68)
    c.axes(0, 2, -T, T, xlabel=r"\sigma", ylabel="t", xticks=[0.5, 1, 2], xticklabels=[r"\frac12", "", "2"],
           yticks=[-20, -10, 10, 20], over=0.25, zero="")
    c.segment((1, -T), (1, T), width=1.3, color="accent")
    c.curve([(left(t), t) for t in ts], color="muted", dash="dashed", width=0.7)
    cross(c, 1, 0)
    c.label((1, 0), "1", pos="below right", size="footnotesize", gap=5)
    for t in ZEROS:
        cross(c, 0.5, t)
        cross(c, 0.5, -t)
    c.label((1.5, 15), r"\sigma > 1", pos="center", size="footnotesize")
