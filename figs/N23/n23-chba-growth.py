"""N23, Chapter 12, fig:chba-growth. T_5 and three other polynomials with values in [-1, 1] on [-1, 1].

The program checks the four values at 1.1 and that the three polynomials stay in the region between -|T_5| and |T_5| outside the
interval.
"""

from mhb.figlib import figure


def T(n, x):
    a, b = 1.0, x
    for _ in range(n):
        a, b = b, 2 * x * b - a
    return a


for _v, _w in zip((T(5, 1.1), T(4, 1.1), T(3, 1.1), 1.1 ** 5), (4.65, 3.03, 2.02, 1.61)):
    assert abs(_v - _w) < 0.005
for _k in range(101):
    _x = 1 + _k / 1000
    assert max(T(4, _x), T(3, _x), _x ** 5) <= T(5, _x) + 1e-12
assert all(abs(T(n, -1 + k / 500)) <= 1 + 1e-12 for n in (3, 4, 5) for k in range(1001))

ALT = ("Four curves over x from minus 1.1 to 1.1. Between minus 1 and 1 they all stay between the level lines at minus 1 and 1. "
       "Outside, two shaded horns open to the left and to the right. The thick curve is the edge of the horns: it ends at 4.65 on the "
       "right and at minus 4.65 on the left. The dashed curve ends at about 3 on both sides. The dotted and the thin curve end at "
       "about 2 and 1.6 on the right, and at the opposite values on the left.")


@figure("n23-chba-growth", size=(4.77, 2.7), aspect="auto", alt=ALT)
def growth(c):
    c.axes(-1.16, 1.12, -5, 5.08, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-4, -2, 0, 2, 4],
           over=0.12, zero="", origin=(-1.16, -5))
    c.segment((-1.16, 0), (1.12, 0), color="muted", width=0.4)
    grid = [1 + 0.1 * k / 40 for k in range(41)]
    for s in (-1, 1):
        c.region([(s * x, T(5, x)) for x in grid] + [(s * x, -T(5, x)) for x in reversed(grid)], color="series1", k=0.85)
    for s in (-1, 1):
        c.segment((-1, s), (1, s), color="muted", width=0.4)
    c.function(lambda x: x ** 5, -1.1, 1.1, n=200, color="ink", width=0.5)
    c.function(lambda x: T(3, x), -1.1, 1.1, n=300, color="series3", width=1.0, dash="dotted")
    c.function(lambda x: T(4, x), -1.1, 1.1, n=300, color="series2", width=1.0, dash="dashed")
    c.function(lambda x: T(5, x), -1.1, 1.1, n=400, color="series1", width=1.6)
