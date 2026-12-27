"""N24, Chapter 2, fig:fdet-sine. The determinant sin(sqrt(z))/sqrt(z) of the kernel min(x, y) - xy on [0, 1].

The program sums the power series with the terms (-z)^n/(2n+1)!, compares it with the formula with sin and sinh, and
checks the zeros pi^2, 4 pi^2, 9 pi^2 and the product over the first 200000 eigenvalues at z = 1 and z = -4.
"""

import math

from mhb.figlib import FULL, figure


def d(z):
    if z > 0:
        return math.sin(math.sqrt(z)) / math.sqrt(z)
    return math.sinh(math.sqrt(-z)) / math.sqrt(-z) if z < 0 else 1.0


def series(z):
    return sum((-z) ** n / math.factorial(2 * n + 1) for n in range(60))


ZEROS = [(n * math.pi) ** 2 for n in (1, 2, 3)]
for _z in (-4, 0, 1, 20, 50, 100):
    assert abs(series(_z) - d(_z)) < 1e-9
for _n, _z in enumerate(ZEROS):
    assert abs(d(_z)) < 1e-12 and d(_z - 1) * d(_z + 1) < 0
for _z in (1, -4):
    _s = math.fsum(math.log1p(-_z / (n * math.pi) ** 2) for n in range(1, 200001))
    assert abs(math.exp(_s) / d(_z) - 1) < 1e-5
assert abs(d(-4) - 1.8134) < 1e-4 and 100 < (4 * math.pi) ** 2

ALT = ("The curve starts near 1.81 at -4, falls through 1 at 0 and crosses the axis at a dot at pi squared, near 9.9. It "
       "has a minimum near -0.22, crosses the axis upward at 4 pi squared, near 39.5, has a small maximum, and "
       "crosses the axis downward at 9 pi squared, near 88.8.")
_min = min(d(z / 10) for z in range(100, 390))
assert abs(_min + 0.217) < 1e-3


@figure("n24-fdet-sine", size=(FULL * 0.82, 2.4), aspect="auto", alt=ALT)
def sine(c):
    c.axes(-4, 100, -0.4, 1.9, xlabel=r"\lambda", ylabel=r"D(\lambda)", xticks=[20, 60, 80], yticks=[1],
           over=0.15, zero="")
    c.segment((100, 0), (103, 0), color="ink", width=0.5)
    c.function(d, -4, 100, n=500, color="series1", width=1.2)
    for z, name, pos in zip(ZEROS, (r"\pi^2", r"4\pi^2", r"9\pi^2"), ("above right", "above left", "above right")):
        c.point((z, 0), color="ink", r=2.0)
        c.label((z, 0), name, pos=pos, size="footnotesize", gap=3.5)
