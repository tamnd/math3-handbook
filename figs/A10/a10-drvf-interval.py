"""A10, Chapter 4, fig:drvf-interval. A class on a compact interval, cut into short closed intervals.

Top: the points t_0, ..., t_5 and the pieces K_k. Below: the intervals L_1 to L_5, each one with its new piece in
color. The program checks that the steps are shorter than the number eps and that L_k and K_{k+1} meet in one point.
"""

from mhb.figlib import FULL, figure

T = [0.0, 0.9, 1.9, 2.7, 3.8, 4.7]
EPS = 1.15
assert all(0 < b - a < EPS for a, b in zip(T, T[1:]))
for k in range(1, 5):
    assert min(T[k], T[k + 1]) - max(T[0], T[k]) == 0

ALT = ("At the top an interval with six marked points and the names K1 to K5 of its pieces. Below it five rows. Row k "
       "is the interval L k from the first point to the point k. Its last piece is colored, so each row is longer than "
       "the row above by one colored piece.")


@figure("a10-drvf-interval", size=(FULL, 2.5), alt=ALT)
def interval(c):
    y = 2.35
    c.segment((T[0], y), (T[5], y), color="ink", width=0.8)
    for k, t in enumerate(T):
        c.point((t, y), f"t_{k}", pos="below", color="ink", r=1.6, size="footnotesize")
        if k:
            c.label(((T[k - 1] + t) / 2, y), f"K_{k}", pos="above", size="footnotesize")
    for k in range(1, 6):
        z = 1.65 - 0.4 * (k - 1)
        c.label((-0.4, z), f"L_{k}", pos="center", size="footnotesize")
        if k > 1:
            c.segment((T[0], z), (T[k - 1], z), color="ink", width=0.9)
        c.segment((T[k - 1], z), (T[k], z), color="accent", width=1.3)
        for j in {0, k - 1, k}:
            c.point((T[j], z), color="accent" if j == k - 1 and k > 1 else "ink", r=1.5)
