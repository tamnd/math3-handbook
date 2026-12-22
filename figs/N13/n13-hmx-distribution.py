"""N13, Chapter 1, fig:hmx-distribution. A step function and its distribution function, with equal areas.

The function f has the values 1, 3, 2 on intervals of the lengths 2, 1, 1.5. Its distribution function d_f is 4.5 on
[0, 1), 2.5 on [1, 2), 1 on [2, 3) and 0 from 3 on. Both areas are 8, and the layer of the heights from 1 to 2 has the
area 2.5 in both pictures.
"""

from mhb.figlib import FULL, figure

VALUES, LENGTHS = (1, 3, 2), (2, 1, 1.5)


def d(alpha):
    return sum(w for v, w in zip(VALUES, LENGTHS) if v > alpha)


assert [d(a) for a in (0, 0.99, 1, 1.99, 2, 2.99, 3)] == [4.5, 4.5, 2.5, 2.5, 1, 1, 0]
assert sum(v * w for v, w in zip(VALUES, LENGTHS)) == 8 == sum(d(a) for a in (0, 1, 2))
assert sum(w * (min(v, 2) - min(v, 1)) for v, w in zip(VALUES, LENGTHS)) == 2.5 == d(1)

ALT = ("Two panels. Left: a step function with three steps of the heights 1, 3 and 2 and the widths 2, 1 and 1.5. The "
       "part between the heights 1 and 2 is dark. Right: the distribution function, a falling staircase with the "
       "values 4.5, 2.5 and 1 on three intervals of length 1. The column over the interval from 1 to 2 is dark.")


@figure("n13-hmx-distribution", size=(FULL * 0.95, 1.95), panels=2, share=False, aspect="auto", ratios=(5, 4), alt=ALT)
def distribution(left, right):
    left.region([(0, 0), (4.5, 0), (4.5, 1), (0, 1)], color="accent", k=0.82)
    left.region([(2, 1), (4.5, 1), (4.5, 2), (2, 2)], color="accent", k=0.4)
    left.region([(2, 2), (3, 2), (3, 3), (2, 3)], color="accent", k=0.82)
    left.axes(0, 4.8, 0, 3.2, xlabel="x", ylabel="", xticks=[2, 3, 4.5], yticks=[1, 2, 3], over=0.25)
    left.polyline([(0, 1), (2, 1), (2, 3), (3, 3), (3, 2), (4.5, 2), (4.5, 0)], color="accent", width=1.2)
    left.label((3.05, 2.6), "f", pos="right", size="scriptsize", color="accent", gap=3)
    left.caption = r"the function, in layers"
    right.region([(0, 0), (1, 0), (1, 4.5), (0, 4.5)], color="accent", k=0.82)
    right.region([(1, 0), (2, 0), (2, 2.5), (1, 2.5)], color="accent", k=0.4)
    right.region([(2, 0), (3, 0), (3, 1), (2, 1)], color="accent", k=0.82)
    right.axes(0, 3.4, 0, 4.8, xlabel=r"\alpha", ylabel="", xticks=[1, 2, 3], yticks=[1, 2.5, 4.5], over=0.25)
    right.polyline([(0, 4.5), (1, 4.5), (1, 2.5), (2, 2.5), (2, 1), (3, 1), (3, 0)], color="accent", width=1.2)
    right.label((1.05, 3.6), "d_f", pos="right", size="scriptsize", color="accent", gap=3)
    right.caption = r"its distribution function"
