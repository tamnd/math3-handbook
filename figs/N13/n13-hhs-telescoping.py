"""N13, Chapter 8, fig:hhs-telescoping. 1_[0,1) - (1/8) 1_[0,8) as a sum of three atoms.

The program checks on the 8 unit cells that the atoms add up to the function, that each has the sum 0, and that each has a modulus
of at most the inverse of the length of its interval.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure


def h(j):
    return [Fraction(1, 2 ** j) if i < 2 ** j else Fraction(0) for i in range(8)]


F = [a - b for a, b in zip(h(0), h(3))]
A = [[a - b for a, b in zip(h(j), h(j + 1))] for j in range(3)]
assert [sum(v) for v in zip(*A)] == F
for j, a in enumerate(A):
    assert sum(a) == 0 and max(map(abs, a)) <= Fraction(1, 2 ** (j + 1)) and not any(a[2 ** (j + 1):])

ALT = ("Four graphs over the interval from 0 to 8. The first is 7/8 on [0, 1) and -1/8 up to 8. The other three are steps from a "
       "positive to a negative value of the same size, on [0, 2), [0, 4) and [0, 8), and each is half as high as the one before.")


def steps(v):
    pts = [(0, 0)]
    for i, y in enumerate(v):
        pts += [(i, float(y)), (i + 1, float(y))]
    pts.append((8, 0))
    return [p for i, p in enumerate(pts) if i == 0 or p != pts[i - 1]]


@figure("n13-hhs-telescoping", size=(FULL * 0.95, 2.9), panels=4, cols=2, share=True, aspect="auto", alt=ALT)
def telescoping(*panels):
    names = [r"$1_{[0, 1)} - \frac18 1_{[0, 8)}$", "$h_0 - h_1$", "$h_1 - h_2$", "$h_2 - h_3$"]
    for c, v, name in zip(panels, [F] + A, names):
        c.axes(0, 8.3, -0.7, 1.0, xlabel="", ylabel="", xticks=[1, 2, 4, 8], yticks=[-0.5, 0, 0.5],
               yticklabels=[r"-\tfrac12", "0", r"\tfrac12"], origin=(0, -0.7), zero="", over=0.1)
        c.segment((0, 0), (8.3, 0), color="muted", width=0.6)
        c.path(steps(v), color="accent", width=1.4)
        c.caption = name
