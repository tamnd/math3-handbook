"""S24, Chapter 2, fig:nfo-sinc (02-nfo-quotients.md).

y = sin(x)/x on [-4 pi, 4 pi] with a hole at (0, 1), and the envelope y = 1/|x| and y = -1/|x| for |x| >= 2 (dashed).
"""
import math

from mhb.figlib import WIDE, figure

f = lambda x: math.sin(x) / x
for k in range(1, 400):
    x = 1 + k * 0.03
    assert abs(f(x)) <= 1 / x + 1e-12 and abs(f(-x) - f(x)) < 1e-12
assert all(math.cos(x) < f(x) < 1 for x in [0.1, 0.5, 1.0, 1.5])

ALT = ("The graph of y = sin x over x for x from minus 4 pi to 4 pi. It is symmetric in the y-axis. In the middle it "
       "rises to a peak at height 1 above the origin, where an open circle marks the missing point (0, 1). On both "
       "sides it swings up and down with shrinking height, crossing the axis at the multiples of pi, inside two "
       "dashed curves y = 1 over x and y = minus 1 over x.")


@figure("s24-nfo-sinc", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def sinc(c):
    X = 4 * math.pi
    c.view(-X - 0.9, X + 2.6, -0.55, 1.55)
    xt = [k * math.pi for k in (-4, -2, -1, 1, 2, 4)]
    c.axes(-X, X + 2.2, -0.4, 1.1, xticks=xt, xticklabels=[""] * 6, yticks=[1], yticklabels=[""], zero="")
    # each number goes to the side of its tick where the curve is above the axis, clear of the dashed bounds;
    # the 1 goes above the hollow point
    for x, t, pos in zip(xt, [r"-4\pi", r"-2\pi", r"-\pi", r"\pi", r"2\pi", r"4\pi"],
                         ["below left", "below left", "below right", "below left", "below right", "below right"]):
        c.label((x, 0), t, pos=pos, size="footnotesize", gap=2.6)
    c.label((0, 1), "1", pos="above left", size="footnotesize", gap=3.5)
    for lo, hi in ((-X, -2.0), (2.0, X)):
        c.function(lambda x: 1 / abs(x), lo, hi, color="ink", dash="dashed")
        c.function(lambda x: -1 / abs(x), lo, hi, color="ink", dash="dashed")
    c.function(f, -X, -0.02, n=400)
    c.function(f, 0.02, X, n=400)
    c.point((0, 1), hollow=True, r=2.4, color="accent")
