"""F12, Chapter 1, fig:srcm-decay. The fraction F = 2^(-t/5568) of the modern activity against the conventional age t
(Libby's half-life of 5568 years), with the age read off for F = 0.87 and the half-life marked at F = 1/2."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

HALF = 5568.0
TAU = HALF / math.log(2)


def frac(t):
    return 2.0 ** (-t / HALF)


def age(f):
    return -TAU * math.log(f)


assert round(TAU) == 8033
T87 = age(0.87)
assert round(T87) == 1119
assert math.isclose(frac(T87), 0.87, rel_tol=1e-12)
assert math.isclose(frac(HALF), 0.5, rel_tol=1e-12)
assert math.isclose(frac(2 * HALF), 0.25, rel_tol=1e-12)

# The x axis is in thousands of years.
K = 1000.0
X1 = 12.0

ALT = ("A graph of F against t, with t from 0 to 12 thousand years and F from 0 to 1. A falling curve starts at F = 1 "
       "for t = 0. A dashed line at F = 0.87 meets the curve above t = 1119 years, and a dashed line drops from there "
       "to the t axis. A second pair of dashed lines marks F = 1/2 at t = 5568 years.")


@figure("f12-srcm-decay", size=(4.25, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, X1, 0, 1.0, xlabel=r"t\ (10^3\ \mathrm{yr})", ylabel="F", xticks=[0, 2, 4, 6, 8, 10, 12],
           yticks=[0.5, 1.0], yticklabels=["0.5", "1"])
    c.function(lambda s: frac(s * K), 0, X1, n=240, color="accent", width=style.CURVE)
    for f, t in ((0.87, T87), (0.5, HALF)):
        p = (t / K, f)
        c.segment((0, f), p, color="muted", width=style.CTRL, dash="dashed")
        c.segment(p, (t / K, 0), color="muted", width=style.CTRL, dash="dashed")
        c.point(p, color="ink")
    c.label((T87 / K, 0.87), r"F=0.87,\ t\approx 1119", pos="above right")
    c.label((HALF / K, 0.5), r"F=\tfrac12,\ t=5568", pos="above right")
