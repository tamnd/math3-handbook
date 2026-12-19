"""A4, Chapter 5, fig:pring-rational-roots. The candidates for the rational roots of 6x^3 - 5x^2 - 2x + 1.

The rational root theorem allows p/q with p | 1 and q | 6, so the candidates are +-1, +-1/2, +-1/3 and +-1/6. They
sit on a number line above the graph of the polynomial. The roots -1/2, 1/3 and 1 are filled, the other five hollow.
The program lists the candidates, evaluates the polynomial at each in exact arithmetic, and checks the factorization
(x - 1)(3x - 1)(2x + 1).
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure


def f(x):
    return 6 * x**3 - 5 * x**2 - 2 * x + 1


CANDS = sorted({s * Q(p, q) for p in (1,) for q in (1, 2, 3, 6) for s in (1, -1)})
assert len(CANDS) == 8
ROOTS = [x for x in CANDS if f(x) == 0]
assert ROOTS == [Q(-1, 2), Q(1, 3), Q(1)]
for t in range(-5, 6):
    assert f(Q(t)) == (t - 1) * (3 * t - 1) * (2 * t + 1)


def tex(x):
    if x.denominator == 1:
        return str(x.numerator)
    s = "-" if x < 0 else ""
    return rf"{s}\tfrac{{{abs(x.numerator)}}}{{{x.denominator}}}"


ALT = ("A number line from -1 to 1 with eight dots at -1, -1/2, -1/3, -1/6, 1/6, 1/3, 1/2 and 1. The dots at -1/2, "
       "1/3 and 1 are filled and the others hollow. Below it, the graph of 6x^3 - 5x^2 - 2x + 1 for x from about "
       "-0.7 to 1.1 crosses the x axis at the same three points.")

YL = 2.4     # the height of the number line


@figure("a4-pring-rational-roots", size=(FULL, 2.9), aspect="auto", alt=ALT)
def rational_roots(c):
    c.number_line(-1, 1, step=1.0, y=YL, labels=False, arrows="<->")
    for x in CANDS:
        root = x in ROOTS
        c.point((float(x), YL), color="accent" if root else "ink", hollow=not root, r=2.2)
        c.label((float(x), YL), tex(x), pos="above", size="scriptsize", gap=3)
    c.axes(-1.15, 1.15, -1.6, 1.4, xlabel="x", ylabel="", xticks=[-1, 1], yticks=(), xticklabels=["-1", ""])
    c.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    c.function(lambda x: f(x), -0.66, 1.13, ymax=1.5)
    for x in ROOTS:
        c.helper((float(x), 0), (float(x), YL))
        c.point((float(x), 0), color="accent", r=2.2)
