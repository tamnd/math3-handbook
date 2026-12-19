"""N6, Chapter 10, fig:ldiff-opening. Averages of a step function and its maximal function.

f = 1 on [0, 1), f = 2 on [1, 1.5] and f = 0 elsewhere. The average over (x - r, x + r) is
A_r f(x) = (F(x + r) - F(x - r)) / 2r with the primitive F, which is exact here. Left: f and A_r f for r = 0.3 and
r = 0.05. Right: Mf, the largest average over the radii r = 0.001, 0.002, ..., 12, which is enough on [-3, 4.5].

The program checks that A_r f tends to f away from the jumps, that A_r f(1) tends to the mean 3/2 of the two values,
and that Mf(-3) = Mf(4.5) = 2/9, from the ball of radius 4.5 that holds the mass 2 of f. Far from the steps
Mf(x) falls like 1/|x|.
"""

from mhb.figlib import FULL, figure


def f(x):
    return 1.0 if 0 <= x < 1 else 2.0 if 1 <= x <= 1.5 else 0.0


def F(x):
    if x <= 0:
        return 0.0
    if x <= 1:
        return x
    if x <= 1.5:
        return 1 + 2 * (x - 1)
    return 2.0


def avg(x, r):
    return (F(x + r) - F(x - r)) / (2 * r)


RADII = [0.001 * k for k in range(1, 12001)]


def M(x):
    return max(avg(x, r) for r in RADII)


assert abs(avg(0.5, 1e-4) - 1) < 1e-12 and abs(avg(1.25, 1e-4) - 2) < 1e-12
assert abs(avg(1.0, 1e-4) - 1.5) < 1e-9
assert abs(M(1.25) - 2) < 1e-9 and abs(M(-3) - 2 / 9) < 1e-6 and abs(M(4.5) - 2 / 9) < 1e-6

ALT = ("Two graphs. Left: a step function with value 1 on [0, 1), 2 on [1, 1.5] and 0 elsewhere, and two smoothed "
       "copies, its averages over windows of half width 0.3 and 0.05; the narrow one follows the steps closely. "
       "Right: the maximal function, which is 2 near the top step and falls slowly on both sides like 1 over |x|.")


@figure("n6-ldiff-opening", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(-1, 2.5, 0, 2.3, xlabel="x", ylabel="", xticks=[1, 2], yticks=[1, 2], over=0.25)
    for lo, hi, v in ((-1, 0, 0), (0, 1, 1), (1, 1.5, 2), (1.5, 2.5, 0)):
        a.segment((lo, v), (hi, v), color="ink", width=0.9)
    a.function(lambda x: avg(x, 0.3), -1, 2.5, n=400, color="muted", width=0.8)
    a.function(lambda x: avg(x, 0.05), -1, 2.5, n=700, color="accent", width=1.0)
    a.caption = r"$f$ and $A_r f$"
    b.axes(-3, 4.5, 0, 2.3, xlabel="x", ylabel="", xticks=[-2, 2, 4], yticks=[1, 2], over=0.4)
    for lo, hi, v in ((-3, 0, 0), (0, 1, 1), (1, 1.5, 2), (1.5, 4.5, 0)):
        b.segment((lo, v), (hi, v), color="ink", width=0.7)
    b.function(M, -3, 4.5, n=300, color="accent", width=1.1)
    b.caption = r"$Mf$"
