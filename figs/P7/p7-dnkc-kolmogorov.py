"""P7, Chapter 7, fig:dnkc-kolmogorov. The exact distribution function of sqrt(n/2) D for two samples of the size n = 10 and
n = 100, and the limit K. The program compares the exact tails with a count by a recursion over all paths for n = 10.
"""

import math
from fractions import Fraction

from mhb.figlib import WIDE, figure


def tail(n, k):
    """P(n D >= k), by the alternating sum."""
    total = sum((-1) ** (j + 1) * math.comb(2 * n, n + j * k) for j in range(1, n // k + 1))
    return Fraction(2 * total, math.comb(2 * n, n))


def inside(n, k):
    """The number of paths from 0 to 0 with 2n steps that stay between -k and k."""
    ways = {0: 1}
    for _ in range(2 * n):
        new = {}
        for h, w in ways.items():
            for g in (h - 1, h + 1):
                if abs(g) < k:
                    new[g] = new.get(g, 0) + w
        ways = new
    return ways.get(0, 0)


for m in range(1, 11):
    assert 1 - tail(10, m) == Fraction(inside(10, m), math.comb(20, 10))


def limit(x):
    return 1 - 2 * sum((-1) ** (j + 1) * math.exp(-2 * j * j * x * x) for j in range(1, 60))


assert abs(limit(1.3581) - 0.95) < 5e-5
LEFT, RIGHT = 0.2, 2.2


def steps(n):
    """The distribution function of sqrt(n/2) D from LEFT to RIGHT. It jumps at x = k/n sqrt(n/2)."""
    pts, now = [(LEFT, 0.0)], 0.0
    for k in range(1, n + 1):
        x = k / math.sqrt(2 * n)
        new = float(1 - tail(n, k + 1)) if k < n else 1.0
        if LEFT < x < RIGHT:
            pts += [(x, now), (x, new)]
        elif x <= LEFT:
            assert new < 1e-6
        now = new
    return pts + [(RIGHT, pts[-1][1])]


ALT = ("Three functions rise from 0 near 0.4 to nearly 1 at 2. The thin steps for samples of size 10 are wide and high. The thick "
       "steps for samples of size 100 are small and stay near the smooth curve of the limit.")


@figure("p7-dnkc-kolmogorov", size=(WIDE * 1.06, 2.3), aspect="auto", alt=ALT)
def kolmogorov(c):
    c.axes(LEFT, RIGHT, 0, 1, xlabel="x", ylabel="", xticks=[0.5, 1, 1.5, 2], yticks=[0.5, 1], over=0.06, zero="",
           origin=(LEFT, 0))
    c.curve(steps(10), color="ink", width=0.5)
    c.curve(steps(100), color="ink", width=1.3)
    c.curve([(LEFT + 0.02 * i, limit(LEFT + 0.02 * i)) for i in range(101)], color="accent", width=1.0)
