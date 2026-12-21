"""F6, Chapter 12, fig:shv-stalk. Germs of continuous functions at 0.

(a) The functions |x| and h(x) = max(|x|, 2|x| - 1/2) agree on the open interval (-1/2, 1/2), so they have the same germ
at 0, although they differ outside it. (b) The functions |x| and x^2 both take the value 0 at 0, but |x| > x^2 for
0 < |x| < 1. So they agree on no open interval around 0, and their germs at 0 differ.
"""

from mhb.figlib import FULL, figure


def h(x):
    return max(abs(x), 2 * abs(x) - 0.5)


GRID = [i / 1000 for i in range(-1200, 1201)]
assert all(h(x) == abs(x) for x in GRID if abs(x) < 0.5)            # the same germ at 0
assert all(h(x) > abs(x) for x in GRID if abs(x) > 0.5)             # different outside [-1/2, 1/2]
assert all(abs(x) > x * x for x in GRID if 0 < abs(x) < 1)          # |x| > x^2 near 0, away from 0
for k in range(1, 8):                                               # no interval (-r, r) where they agree
    r = 10.0 ** -k
    assert abs(r / 2) != (r / 2) ** 2

ALT = ("Left: the V-shaped graph of the absolute value, and a second graph that follows it between minus one half "
       "and one half and then rises more steeply. A bar under the axis marks the interval from minus one half to "
       "one half. Right: the V-shaped graph of the absolute value and the parabola x squared, which meet only at 0 "
       "and at minus 1 and 1.")


@figure("f6-shv-stalk", size=(FULL, 2.0), panels=2, alt=ALT)
def stalk(a, b):
    a.axes(-1.3, 1.3, -0.3, 2.0, xticks=[-1, -0.5, 0.5, 1], yticks=[1], xticklabels=["-1", "-1/2", "1/2", "1"])
    a.function(h, -1.2, 1.2, color="series2", width=2.2)
    a.function(abs, -1.2, 1.2, color="series1")
    a.segment((-0.5, -0.2), (0.5, -0.2), color="series3", width=2.0)
    a.label((1.2, 1.9), "h", pos="left", color="series2")
    a.label((1.2, 1.2), r"|x|", pos="right", color="series1")
    a.caption = r"$|x|$ and $h$: the same germ at $0$"
    b.axes(-1.3, 1.3, -0.3, 2.0, xticks=[-1, 1], yticks=[1])
    b.function(abs, -1.2, 1.2, color="series1")
    b.function(lambda x: x * x, -1.2, 1.2, color="series2")
    b.point((0, 0), color="ink")
    b.label((1.2, 1.2), r"|x|", pos="right", color="series1")
    b.label((1.2, 1.44), r"x^2", pos="above", color="series2")
    b.caption = r"$|x|$ and $x^2$: different germs"
