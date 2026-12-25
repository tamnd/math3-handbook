"""C4, Chapter 4, fig:ldual-opening. The dual function as the height where a line under the set of pairs meets the axis.

The problem is: minimize f(x) = x^2 + 1 subject to g(x) = (x - 2)(x - 4) <= 0, with p* = 5 at x* = 2. The figure
draws the curve (g(x), f(x)). A line t + lambda u = c lies under the curve when c <= q(lambda), and it meets the
axis u = 0 at the height c. The program checks f + g - 4.5 = 2(x - 3/2)^2 >= 0, so the line t + u = 4.5 touches the
curve at x = 3/2 and q(1) = 4.5, and f + 2g - 5 = 3(x - 2)^2 >= 0, so the line t + 2u = 5 touches it at (0, 5)."""

import numpy as np

from mhb.figlib import WIDE, figure


def g(x):
    return (x - 2) * (x - 4)


def f(x):
    return x * x + 1


for x in np.linspace(-3, 7, 401):
    assert abs(f(x) + g(x) - 4.5 - 2 * (x - 1.5) ** 2) < 1e-9
    assert abs(f(x) + 2 * g(x) - 5 - 3 * (x - 2) ** 2) < 1e-9
assert g(1.5) == 1.25 and f(1.5) == 3.25 and g(2) == 0 and f(2) == 5
X0, X1 = -0.5, 4.0
OUT = [(g(x), f(x)) for x in np.linspace(X0, 2, 121)]
FEAS = [(g(x), f(x)) for x in np.linspace(2, X1, 121)]
assert all(u <= 1e-12 for u, _ in FEAS) and all(u >= -1e-12 for u, _ in OUT)
assert min(t for _, t in FEAS) == 5

ALT = ("Axes u and t. A curve comes down from the upper left, at (0, 17), turns at the left near (-1, 10), and runs "
       "down to the right to its lowest point (8, 1) and on to (11.25, 1.25). The part of the curve left of the "
       "t-axis is in the accent colour, with its lowest point at (0, 5). A solid line of slope -1 touches the curve "
       "at (1.25, 3.25) and meets the t-axis at 4.5. A dashed line of slope -2 touches the curve at (0, 5).")


@figure("c4-ldual-opening", size=(WIDE, 3.0), aspect="auto", alt=ALT)
def opening(c):
    c.view(-2.4, 12.2, -1.2, 18.4)
    c.axes(-2, 11.6, -0.6, 17.6, xlabel="u", ylabel="t", xticks=[-1, 4, 8], yticks=[10])
    c.curve(OUT, color="ink", width=0.8)
    c.curve(FEAS)
    c.line((0, 4.5), (1, 3.5), color="ink", width=0.7)
    c.line((0, 5), (1, 3), color="muted", width=0.7, dash="dashed")
    c.point((1.25, 3.25), color="ink")
    c.point((0, 4.5), label="q(1) = 4.5", pos="below left", size="footnotesize")
    c.point((0, 5), label="p^* = 5", pos="above right", color="accent", size="footnotesize")
    c.label((6.0, 6.0), "(g(x), f(x))", pos="above right", size="footnotesize")
