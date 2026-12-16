"""N5, Chapter 11, fig:ent-hadamard.

The function cos sqrt(x) for -3 <= x <= 130, a function of order 1/2. For x < 0 it is cosh sqrt(|x|). Its zeros on the
positive axis are ((k - 1/2) pi)^2: 2.47, 22.2, 61.7 and 120.9 in this range.

The method: the program checks the zeros and that there are four of them below 130.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return math.cos(math.sqrt(x)) if x >= 0 else math.cosh(math.sqrt(-x))


ZS = [((k - 0.5) * math.pi) ** 2 for k in range(1, 6)]
ZS = [z for z in ZS if z <= 130]
assert len(ZS) == 4
assert [round(ZS[0], 2), round(ZS[1], 1), round(ZS[2], 1), round(ZS[3], 1)] == [2.47, 22.2, 61.7, 120.9]
for z in ZS:
    assert abs(f(z)) < 1e-12
assert 2.9 < f(-3) < 3.0
ALT = ("A graph over x from -3 to 130. On the left of 0 the curve rises to about 2.9 at x = -3. On the right it "
       "is a wave between -1 and 1 whose zeros, marked by dots at 2.47, 22.2, 61.7 and 120.9, spread farther apart.")


@figure("n5-ent-hadamard", size=(FULL * 0.62, 1.6), aspect="auto", alt=ALT)
def hadamard(a):
    a.view(-8, 140, -1.5, 3.4)
    a.axes(-3, 132, -1.2, 3.0, xlabel="x", ylabel="", xticks=[25, 50, 75, 100], yticks=[-1, 1, 2, 3],
           over=3)
    a.function(f, -3, 132, n=1500, color="accent", width=1.0)
    for z in ZS:
        a.point((z, 0), color="ink", r=1.5)
