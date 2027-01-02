"""A17, Chapter 3, fig:majz-opening. The partial sums of two lists with the same total.

y = (7, 3, 2, 0) and x = (4, 4, 2, 2), both with total 12. The polygon of a list joins the points (k, S_k) for
k = 0, ..., 4, where S_k is the sum of the k largest entries. The dashed polygon is that of the even list (3, 3, 3, 3).
The method: the program sorts each list, forms the partial sums, and checks that the polygon of x lies below the
polygon of y and above the dashed one, with the same end points.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

Y = np.array([7, 3, 2, 0])
X = np.array([4, 4, 2, 2])
E = np.array([3, 3, 3, 3])


def partial(v):
    return np.concatenate([[0], np.cumsum(np.sort(v)[::-1])])


SY, SX, SE = partial(Y), partial(X), partial(E)
assert list(SY) == [0, 7, 10, 12, 12] and list(SX) == [0, 4, 8, 10, 12] and list(SE) == [0, 3, 6, 9, 12]
assert np.all(SX <= SY) and np.all(SE <= SX) and SX[-1] == SY[-1] == SE[-1]
K = np.arange(5)
U = 0.5   # the height on the page of one unit of S
LEGEND = [(r"y = (7, 3, 2, 0)", "accent", "solid"), (r"x = (4, 4, 2, 2)", "ink", "solid"),
          (r"(3, 3, 3, 3)", "muted", "dashed")]
assert all(12 - 1.3 * i > SY[1] + 1 for i in range(3))   # the legend stays above the polygons for k <= 1.3

ALT = ("A graph of the partial sums S_k against k from 0 to 4. The polygon of y = (7, 3, 2, 0) climbs fast through "
       "the heights 0, 7, 10, 12 and 12. The polygon of x = (4, 4, 2, 2) goes through 0, 4, 8, 10 and 12 and lies "
       "below it. A dashed straight line through 0, 3, 6, 9 and 12, for the even list, lies below both. All three "
       "start at the origin and end at the point (4, 12). A legend at the top left names the three polygons.")


@figure("a17-majz-opening", size=(FULL, 2.6), aspect="auto", alt=ALT)
def opening(cv):
    cv.axes(0, 4.3, 0, 12.8 * U, xlabel="k", ylabel="S_k", xticks=[1, 2, 3, 4], yticks=[U * t for t in (4, 8, 12)],
            yticklabels=["4", "8", "12"])
    cv.polyline(list(zip(K, U * SE)), color="muted", width=style.VECTOR, dash="dashed")
    cv.polyline(list(zip(K, U * SX)), color="ink", width=style.CURVE)
    cv.polyline(list(zip(K, U * SY)), color="accent", width=style.CURVE)
    for k in K:
        cv.point((k, U * SY[k]), color="accent")
        cv.point((k, U * SX[k]), color="ink")
    for i, (name, color, dash) in enumerate(LEGEND):   # a legend in the empty corner at the top left
        h = U * (12 - 1.3 * i)
        cv.segment((0.15, h), (0.45, h), color=color, width=style.CURVE if dash == "solid" else style.VECTOR,
                   dash=dash)
        cv.label((0.5, h), name, pos="right", color=color, size="footnotesize")
