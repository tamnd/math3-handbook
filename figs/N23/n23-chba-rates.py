"""N23, Chapter 12, fig:chba-rates. Polynomial and rational errors for |x| on [-1, 1], on a logarithmic scale.

EVEN has E_n(|x|) for n = 2, 4, ..., 50, computed by the exchange method with 40 digits as E_(n/2)(sqrt x) on [0, 1]. The program checks the
first number 1/8 and the size 0.28/n, and computes the errors of Newman's function.
"""

import math

from mhb.figlib import figure

EVEN = [0.125, 0.0676208992778, 0.0459290620669, 0.0346897280844, 0.0278451185536, 0.0232473264554, 0.0199487817828, 0.0174680523497,
        0.0155350365228, 0.0139866216886, 0.0127185416949, 0.0116610596718, 0.0107657790121, 0.00999806636378, 0.00933248688955,
        0.00874994224863, 0.00823581403333, 0.00777872353931, 0.00736968177068, 0.00700149361901, 0.00666833178171, 0.00636542657898,
        0.00608883649472, 0.00583527595706, 0.00560198436905]


def newman(n):
    def error(x):
        R = 1.0
        for k in range(1, n):
            t = math.exp(-k / math.sqrt(n))
            R *= (t - x) / (t + x)
        return abs(2 * x * R / (1 + R))
    return max(error(10 ** (-6 + 6 * k / 6000)) for k in range(6001))


SQUARES = [(n, newman(n)) for n in (5, 9, 16, 25, 36, 49)]
for (_n, _e), _w in zip(SQUARES, (0.0742591, 0.0105868, 0.00147906, 4.18090e-4, 1.25392e-4, 3.89993e-5)):
    assert abs(_e / _w - 1) < 1e-4
assert all(0.25 <= (2 * i + 2) * e < 0.2802 for i, e in enumerate(EVEN))
assert abs(8 * math.exp(-7 * math.pi) / 2.25e-9 - 1) < 0.01

ALT = ("The logarithm of the error against n from 0 to 50. A row of dots falls slowly from about minus 0.9 to minus 2.25. Six squares "
       "fall faster, from about minus 1.1 at n = 5 to minus 4.4 at n = 49. A solid curve falls the fastest, from about minus 0.5 at n = 1 to "
       "minus 8.7 at n = 50.")


@figure("n23-chba-rates", size=(4.77, 2.7), aspect="auto", alt=ALT)
def rates(c):
    c.axes(0, 51, -9, 0, xlabel="n", ylabel=r"\log_{10}", xticks=[10, 20, 30, 40, 50], yticks=[-8, -6, -4, -2, 0], over=0.6, zero="",
           origin=(0, -9))
    c.function(lambda n: math.log10(8) - math.pi * math.sqrt(n) / math.log(10), 1, 50, n=300, color="series3", width=1.3)
    c.points([(2 * i + 2, math.log10(e)) for i, e in enumerate(EVEN)], color="series1", r=1.6)
    for n, e in SQUARES:
        y = math.log10(e)
        c.path([(n - 0.55, y - 0.17), (n + 0.55, y - 0.17), (n + 0.55, y + 0.17), (n - 0.55, y + 0.17)], closed=True, color="series2",
               fill="series2", width=0.4)
