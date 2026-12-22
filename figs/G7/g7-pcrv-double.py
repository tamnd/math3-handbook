"""G7, Chapter 6, fig:pcrv-double. The curves y^2 = x^(n + 1) for n = 1, 2, 3, 4.

For odd n the right side is the square of x^((n + 1)/2), so the curve is the union of two graphs. For even n the curve
is (s^2, s^(n + 1)).
"""

import numpy as np

from mhb.figlib import FULL, figure, style

R = 1.2


def branches(n):
    x = np.linspace(-R, R, 81)
    if n % 2:
        return [(x, x**((n + 1) // 2)), (x, -x**((n + 1) // 2))]
    s = np.linspace(-np.sqrt(R), np.sqrt(R), 81)
    return [(s**2, s**(n + 1))]


for n in range(1, 5):
    assert len(branches(n)) == 2 - (n + 1) % 2
    assert all(np.allclose(y**2, x**(n + 1)) for x, y in branches(n))

ALT = ("Four curves. The first is a pair of lines that cross, the second has a cusp, the third is a pair of curves that "
       "touch, and the fourth has a sharper cusp.")


@figure("g7-pcrv-double", size=(FULL, 1.6), panels=4, alt=ALT)
def double(*cs):
    for n, c in enumerate(cs, 1):
        c.view(-R, R, -R, R)
        for x, y in branches(n):
            c.path(np.column_stack([x, y]), color="accent", width=style.CURVE)
        c.point((0, 0), color="ink")
        c.caption = f"$A_{n}$"
