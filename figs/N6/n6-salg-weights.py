"""N6, Chapter 2, fig:salg-weights. A measure on a finite set as stems.

The set {a, b, c, d, e} with the weights 0.10, 0.30, 0.15, 0.25, 0.20, drawn as stems. The measure of a set is the
sum of the weights of its points: for A = {b, d} it is 0.30 + 0.25 = 0.55. The stems of A are drawn in the accent
colour.

The program checks that the weights add up to 1 and computes mu(A).
"""

from fractions import Fraction

from mhb.figlib import figure

POINTS = ["a", "b", "c", "d", "e"]
W = [Fraction(10, 100), Fraction(30, 100), Fraction(15, 100), Fraction(25, 100), Fraction(20, 100)]
A = {"b", "d"}
assert sum(W) == 1
MU_A = sum(w for p, w in zip(POINTS, W) if p in A)
assert MU_A == Fraction(55, 100)
ALT = ("Five points a to e on a line, each with a vertical stem: heights 0.10, 0.30, 0.15, 0.25 and 0.20. The "
       "stems over b and d are coloured, and a note says that the measure of {b, d} is 0.55.")


@figure("n6-salg-weights", size=(3.2, 1.9), aspect="auto", alt=ALT)
def weights(c):
    c.axes(0, 5.6, 0, 0.36, xlabel="", ylabel=r"\mu(\{x\})", xticks=(), yticks=[0.1, 0.2, 0.3],
           yticklabels=["0.1", "0.2", "0.3"], over=0.04)
    for i, (p, w) in enumerate(zip(POINTS, W)):
        x = i + 1
        col = "accent" if p in A else "ink"
        c.segment((x, 0), (x, float(w)), color=col, width=1.4 if p in A else 0.8)
        c.point((x, float(w)), color=col, r=2.0)
        c.label((x, 0), p, pos="below", size="footnotesize")
    c.label((4.2, 0.335), r"\mu(\{b, d\}) = 0.30 + 0.25 = 0.55", pos="center", size="footnotesize",
            color="accent")
