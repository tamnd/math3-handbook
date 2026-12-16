"""G3, Chapter 11, fig:msf-catenoid-break.

The areas of the two catenoids r = a cosh(z/a) through the rings r = 1 at z = -c and z = c, and of the two flat discs
in the rings, against the half distance c of the rings, for 0 < c <= c*.

The method: as alg:msf-catenoid, the program finds t* with t tanh t = 1 and c* = t*/cosh t* by bisection, and the two
roots of t/cosh t = c on each side of t*, so that a = c/t. The area of a catenoid is pi a (2c + a sinh(2c/a)). The
program checks the values of the tests of examples/G3/minimal at c = 0.5, that the wide catenoid has less area than
the narrow one, and that its area equals 2 pi at c_G = 0.5277 to four digits.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def bisect(f, lo, hi, n=200):
    """A root of f in [lo, hi], where f changes sign."""
    flo = f(lo)
    for _ in range(n):
        m = (lo + hi) / 2
        if (f(m) < 0) == (flo < 0):
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


TS = bisect(lambda t: t * math.tanh(t) - 1, 0.5, 2.0)
CS = TS / math.cosh(TS)


def catenoids(c):
    t1 = bisect(lambda t: t / math.cosh(t) - c, 1e-12, TS)
    t2 = bisect(lambda t: t / math.cosh(t) - c, TS, 50.0)
    return c / t1, c / t2


def area(a, c):
    return math.pi * a * (2 * c + a * math.sinh(2 * c / a))


assert abs(TS - 1.199679) < 1e-6 and abs(CS - 0.662743) < 1e-6
a1, a2 = catenoids(0.5)
assert abs(a1 - 0.848338) < 1e-6 and abs(a2 - 0.235095) < 1e-6
assert abs(area(a1, 0.5) - 5.991797) < 1e-6 and abs(area(a2, 0.5) - 6.845655) < 1e-6
CG = bisect(lambda c: area(catenoids(c)[0], c) - 2 * math.pi, 0.3, 0.65)
assert round(CG, 4) == 0.5277
CS_ = np.linspace(0.02, CS - 1e-9, 160)
WIDE = [(c, area(catenoids(c)[0], c)) for c in CS_]
NARROW = [(c, area(catenoids(c)[1], c)) for c in CS_]
assert all(w[1] < n[1] for w, n in zip(WIDE, NARROW))
YMAX = 8.0
ALT = ("A graph of area against the half distance c from 0 to 0.7. The area of the wide catenoid rises from 0 and "
       "crosses the horizontal line of the two discs at height 2 pi near c = 0.53. The area of the narrow catenoid "
       "starts near 2 pi and rises above the line. The two curves meet at c* = 0.66, where both end.")


@figure("g3-msf-catenoid-break", size=(FULL * 0.8, 2.3), alt=ALT)
def catenoid_break(a):
    a.aspect = "auto"
    a.axes(0, 0.72, 0, YMAX, xlabel="c", ylabel="A", xticks=[0.2, 0.4, 0.6], yticks=[2, 4, 2 * math.pi],
           yticklabels=["2", "4", r"2\pi"])
    a.path([(0, 2 * math.pi), (0.72, 2 * math.pi)], color="series3", width=1.0)
    a.path(WIDE, color="series1", width=1.1)
    a.path(NARROW, color="series2", width=1.1)
    for c, lab in ((CG, "c_G"), (CS, "c^*")):
        a.path([(c, 0), (c, YMAX)], color="muted", width=0.3, dash="dotted")
        a.label((c, YMAX), lab, pos="above", size="footnotesize")
    a.point((CG, 2 * math.pi), r=1.3)
    a.point((CS, area(catenoids(CS - 1e-9)[0], CS)), r=1.3)
    a.label((0.33, area(catenoids(0.33)[0], 0.33)), r"\text{wide}", pos="below right", size="footnotesize")
    a.label((0.3, area(catenoids(0.3)[1], 0.3) + 0.15), r"\text{narrow}", pos="above", size="footnotesize")
    a.label((0.06, 2 * math.pi), r"\text{two discs}", pos="below right", size="footnotesize")
