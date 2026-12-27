"""F8 Chapter 6, fig:rcfm-sturm. The number V(x) of changes of sign in the Sturm chain of x^3 - 3x + 1.

The program computes V exactly at the rational points k/100 of [-2.5, 2.5] and checks that it is 3, 2, 1, 0 on the
four intervals between the roots. At a root the value 0 of p is dropped, and V takes the value on its right.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

CHAIN = [lambda x: x ** 3 - 3 * x + 1, lambda x: 3 * x * x - 3, lambda x: 2 * x - 1, lambda x: Q(9, 4)]
ROOTS = (-1.8793852415718, 0.3472963553339, 1.5320888862380)


def V(x):
    s = [(v > 0) - (v < 0) for v in (f(x) for f in CHAIN)]
    s = [a for a in s if a != 0]
    return sum(1 for a, b in zip(s, s[1:]) if a != b)


for k in range(-250, 251):
    x = Q(k, 100)
    assert V(x) == 3 - sum(1 for r in ROOTS if r <= x)
EPS = Q(1, 10 ** 9)
assert [V(Q(r) - EPS) for r in ROOTS] == [3, 2, 1] and [V(Q(r) + EPS) for r in ROOTS] == [2, 1, 0]
# at a root p_0 = 0 is dropped, and the signs of p_1, p_2, p_3 there give the value on the right
AT_ROOT = []
for r in ROOTS:
    s = [(v > 0) - (v < 0) for v in (f(r) for f in CHAIN[1:])]
    AT_ROOT.append(sum(1 for a, b in zip(s, s[1:]) if a != b))
assert AT_ROOT == [2, 1, 0]

ALT = ("A step function on the x axis from -2.5 to 2.5, with values from 0 to 3 on the vertical axis V. It is 3 up "
       "to the first root near -1.88, then 2 up to the root near 0.35, then 1 up to the root near 1.53, then 0. At "
       "each root an empty circle ends the higher step and a full dot starts the lower step.")


@figure("f8-rcfm-sturm", size=(FULL * 0.86, 1.9), aspect="auto", alt=ALT)
def sturm(c):
    c.axes(-2.8, 2.5, 0, 3.2, ylabel="V(x)", xticks=(-2, -1, 0, 1, 2), yticks=(0, 1, 2, 3), origin=(-2.8, 0))
    ends = [-2.5, *ROOTS, 2.5]
    for i in range(4):
        c.segment((ends[i], 3 - i), (ends[i + 1], 3 - i), color="accent", width=1.4)
    for i, r in enumerate(ROOTS):
        c.point((r, 3 - i), r=2.0, hollow=True, color="accent")
        c.point((r, 2 - i), r=2.0, color="accent")
        c.helper((r, 0), (r, 2 - i))
