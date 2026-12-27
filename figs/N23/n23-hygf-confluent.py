"""N23, Chapter 7, fig:hygf-confluent. The functions M(a, 1, x) for a = -1, -2, -3 and a = 1/2.

For a = -1, -2, -3 they are the polynomials 1 - x, 1 - 2x + x^2/2 and 1 - 3x + 3x^2/2 - x^3/6.
"""

import math

from mhb.figlib import FULL, figure


def kummer(a, x):
    t, s = 1.0, 0.0
    for n in range(200):
        s += t
        t *= (a + n) / ((1 + n) * (1 + n)) * x
    return s


for _i in range(71):
    _x = _i / 10
    assert abs(kummer(-1, _x) - (1 - _x)) < 1e-12
    assert abs(kummer(-2, _x) - (1 - 2 * _x + _x ** 2 / 2)) < 1e-12
    assert abs(kummer(-3, _x) - (1 - 3 * _x + 1.5 * _x ** 2 - _x ** 3 / 6)) < 1e-12
_signs = [kummer(-3, i / 100) > 0 for i in range(701)]
assert sum(p != q for p, q in zip(_signs, _signs[1:])) == 3
assert abs(kummer(0.5, 40) * math.exp(-40) * math.sqrt(40 * math.pi) - 1) < 0.01

ALT = ("Four curves from the point (0, 1) for x from 0 to 7. The curve for a = 1/2 goes up and leaves the picture before "
       "x = 3. The curve for -1 is a line that goes down through x = 1. The curve for -2 is a parabola with the zeros 0.59 "
       "and 3.41. The curve for -3 has the zeros 0.42, 2.29 and 6.29.")


@figure("n23-hygf-confluent", size=(FULL * 0.8, 2.5), aspect="auto", alt=ALT)
def confluent(c):
    c.axes(0, 7, -4, 6, xlabel="x", ylabel="", xticks=[0, 1, 2, 3, 4, 5, 6, 7], yticks=[-4, -2, 0, 2, 4, 6], over=0.4, zero="",
           origin=(0, -4))
    c.segment((0, 0), (7.2, 0), color="muted", width=0.5)
    for a, x1, col in ((-1, 5, "series2"), (-2, 5.75, "series3"), (-3, 7, "series4"), (0.5, 2.75, "series1")):
        c.function(lambda x, a=a: kummer(a, x), 0, x1, ymax=6, color=col, width=1.4)
    c.label((2.2, kummer(0.5, 2.2)), r"a = \frac12", pos="left", size="scriptsize", color="series1", gap=5)
    c.label((3.4, -2.4), "a = -1", pos="below left", size="scriptsize", color="series2", gap=3)
    c.label((5.35, kummer(-2, 5.35)), "a = -2", pos="left", size="scriptsize", color="series3", gap=5)
    c.label((5.6, kummer(-3, 5.6)), "a = -3", pos="above right", size="scriptsize", color="series4", gap=3)
