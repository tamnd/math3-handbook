"""D14, Chapter 8, fig:bqpc-paths. The four paths of two steps of a fair coin and of the quantum coin.

The program multiplies the numbers of the steps along each path and adds the paths with the same end.
"""

from fractions import Fraction
from math import isclose, sqrt

from mhb.figlib import FULL, figure

FAIR = {(a, b): 0.5 for a in (0, 1) for b in (0, 1)}
QUANTUM = {(a, b): (-1) ** (a * b) / sqrt(2) for a in (0, 1) for b in (0, 1)}


def paths(step):
    """The numbers of the paths 0 -> a -> b, by the end b and the middle a."""
    return {(b, a): step[0, a] * step[a, b] for b in (0, 1) for a in (0, 1)}


P, Q = paths(FAIR), paths(QUANTUM)
assert all(isclose(v, 0.25) for v in P.values())
assert all(isclose(v, -0.5 if k == (1, 1) else 0.5) for k, v in Q.items())
assert isclose(Q[0, 0] + Q[0, 1], 1) and isclose(Q[1, 0] + Q[1, 1], 0, abs_tol=1e-12)

ALT = ("Two trees with arrows from left to right, with the titles fair coin and quantum coin. Each tree has the root 0, the middle positions 0 and 1, and four ends in the order 0, 0, 1, 1. "
       "From each middle position one arrow goes to an end 0 and one to an end 1. In the left tree the number 1/4 stands at each end. "
       "Braces give the sums, probability 1/2 for the end 0 and 1/2 for the end 1. In the right tree the numbers are 1/2, 1/2, 1/2 and minus 1/2. The arrows of the "
       "path from 0 to 1 to 1 are thick and coloured, and so is its number. The braces give the amplitude 1 for the end 0 and 0 for the end 1.")

R = 0.21
ROOT = (0.0, 0.0)
MID = {0: (1.55, 0.95), 1: (1.55, -0.95)}
END = {(0, 0): (3.2, 1.45), (0, 1): (3.2, 0.62), (1, 0): (3.2, -0.62), (1, 1): (3.2, -1.45)}


def tex(v):
    f = Fraction(v).limit_denominator(8)
    return ("-" if f < 0 else "") + rf"\tfrac{{{abs(f.numerator)}}}{{{f.denominator}}}"


@figure("d14-bqpc-paths", size=(FULL, 1.9), alt=ALT)
def draw(c):
    for x0, title, numbers, sums in ((0.0, "fair coin", P, (r"\text{probability } \tfrac12", r"\text{probability } \tfrac12")),
                                     (6.9, "quantum coin", Q, (r"\text{amplitude } 1", r"\text{amplitude } 0"))):
        def at(p):
            return (p[0] + x0, p[1])

        def arrow(p, q, on):
            d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
            u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
            g = R + 0.04
            c.arrow(at((p[0] + g * u[0], p[1] + g * u[1])), at((q[0] - g * u[0], q[1] - g * u[1])),
                    color="accent" if on else "ink", width=1.6 if on else 0.8)

        minus = {k for k, v in numbers.items() if v < 0}
        for a in (0, 1):
            arrow(ROOT, MID[a], (1, a) in minus)
        for (b, a), p in END.items():
            arrow(MID[a], p, (b, a) in minus)
            c.label((p[0] + x0 + 0.55, p[1]), tex(numbers[b, a]), pos="center", size="small",
                    color="accent" if (b, a) in minus else "ink")
        for p, name in ((ROOT, 0), (MID[0], 0), (MID[1], 1), *((p, k[0]) for k, p in END.items())):
            c.circle(at(p), R, width=0.8, fill="white")
            c.label(at(p), str(name), pos="center", size="footnotesize")
        for b, (hi, lo) in enumerate(((1.68, 0.39), (-0.39, -1.68))):
            c.brace(at((4.1, hi)), at((4.1, lo)))
            c.label(at((4.38, (hi + lo) / 2)), sums[b], pos="right", size="footnotesize")
        c.text(at((0.55, 1.95)), title, size="small")
    c.view(-0.4, 13.0, -1.9, 2.2)
