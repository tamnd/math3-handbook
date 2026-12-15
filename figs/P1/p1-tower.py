"""P1, Chapter 8, fig:ce-tower. Averaging in two steps: the die and the coins.

Roll a fair die and toss a fair coin as many times as the die shows; H is the number of heads. Panel (a): for each
face n, the binomial law of the heads in n tosses, drawn as horizontal bars of length proportional to the
probability, with the mean n/2 marked by a triangle. Panel (b): the six group means n/2, each with the weight 1/6,
and their mean 7/4. The program checks that each law sums to 1 with the mean n/2, and that the mean of the group
means equals the mean of H computed from its law.
"""

from fractions import Fraction
from math import comb

from mhb.figlib import FULL, figure, style

LAW = {n: [Fraction(comb(n, k), 2 ** n) for k in range(n + 1)] for n in range(1, 7)}
for n, p in LAW.items():
    assert sum(p) == 1 and sum(k * q for k, q in enumerate(p)) == Fraction(n, 2)
MEAN = sum(Fraction(1, 6) * Fraction(n, 2) for n in range(1, 7))
H = sum(Fraction(1, 6) * LAW[n][h] * h for n in range(1, 7) for h in range(n + 1))
assert MEAN == H == Fraction(7, 4)
SCALE = 1.5  # the length of a bar of probability 1, in units of n

ALT = ("Two panels. (a) For each die face n from 1 to 6, a column of short horizontal bars at the heights 0 to n, "
       "longest in the middle, showing the chance of each number of heads; a triangle marks the mean n/2. (b) Six "
       "dots on the line y = x/2 at x = 1 to 6, and a dashed horizontal line at 7/4, their average.")


def triangle(c, x, y, w=0.16, h=0.22, color="accent"):
    c.polygon([(x - w, y - h), (x - w, y + h), (x, y)], fill=color, color=color, width=0.4)


@figure("p1-tower", size=(FULL, 2.4), panels=2, share=False, ratios=(1.3, 1), aspect="auto", alt=ALT)
def tower(a, b):
    a.axes(0, 7, 0, 6.4, xlabel="n", ylabel="h", xticks=list(range(1, 7)), yticks=list(range(0, 7)))
    for n, p in LAW.items():
        for k, q in enumerate(p):
            a.segment((n, k), (n + SCALE * float(q), k), color="accent", width=2.2)
        triangle(a, n - 0.05, n / 2, color="ink")
    a.caption = r"heads given $N = n$"
    b.axes(0, 7, 0, 3.4, xlabel="n", ylabel="", xticks=list(range(1, 7)), yticks=[1, 2, 3])
    b.helper((0, 1.75), (7, 1.75))
    b.segment((0, 1.75), (7, 1.75), color="accent", width=style.VECTOR, dash="dashed")
    for n in range(1, 7):
        b.point((n, n / 2), color="ink", r=2)
    b.label((6.9, 1.75), r"\tfrac74", pos="below left", color="accent", size="footnotesize")
    b.label((6, 3), r"\tfrac{n}{2}", pos="left", size="footnotesize")
    b.caption = r"$\mathbb{E}[H] = \tfrac16 \sum_n \tfrac n2 = \tfrac74$"
