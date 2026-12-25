"""T2, Chapter 1, fig:nfld-opening. The squares that are 26 less than a cube.

Left: y = sqrt(x^3 - 26) for 3 <= x <= 38, with its integer points (3, 1) and (35, 207). Right: for each integer x in
the range, the distance from sqrt(x^3 - 26) to the nearest integer. The program computes the distances with integers
and checks that they are 0 at x = 3 and x = 35 only, here and in a search up to 100000.
"""

import math

from mhb.figlib import FULL, figure

X0, X1 = 3, 38


def square(x):
    v = x ** 3 - 26
    return math.isqrt(v) ** 2 == v


assert [x for x in range(3, 100001) if square(x)] == [3, 35]
assert 3 ** 3 - 26 == 1 and 35 ** 3 - 26 == 207 ** 2
DIST = {x: 0.0 if square(x) else abs(math.sqrt(x ** 3 - 26) - round(math.sqrt(x ** 3 - 26))) for x in range(X0, X1 + 1)}
assert all((d == 0) == (x in (3, 35)) for x, d in DIST.items()) and min(d for d in DIST.values() if d) > 0.004

ALT = ("Two panels. Left: the curve y = sqrt(x^3 - 26) rises from (3, 1) to x = 38, with two marked integer points, "
       "(3, 1) and (35, 207). Right: a stem for each integer x from 3 to 38 shows the distance from the square root to "
       "the nearest integer, between 0 and one half. It is 0 at x = 3 and x = 35, and these two are marked.")


@figure("t2-nfld-opening", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def plot(a, b):
    a.axes(0, 40, 0, 240, xlabel="x", ylabel="y", xticks=[10, 20, 30, 40], yticks=[100, 200], over=2, grid=False)
    a.curve([(x, math.sqrt(x ** 3 - 26)) for x in [X0 + (X1 - X0) * i / 200 for i in range(201)]])
    a.point((3, 1), color="accent", label="(3, 1)", pos="above", size="scriptsize")
    a.point((35, 207), color="accent", label="(35, 207)", pos="left", size="scriptsize")
    b.axes(0, 40, 0, 0.5, xlabel="x", ylabel="", xticks=[10, 20, 30, 40], yticks=[0.25, 0.5], over=0.02, grid=False)
    for x, d in DIST.items():
        if d:
            b.segment((x, 0), (x, d), color="muted", width=0.6)
            b.point((x, d), color="muted", r=1.0)
        else:
            b.point((x, 0), color="accent", r=2.0, label=str(x), pos="below", size="scriptsize")
