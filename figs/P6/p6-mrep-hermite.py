"""P6, Chapter 8, fig:mrep-hermite. The Hermite polynomials He_0, ..., He_4 of probability on [-3, 3].

(a) He_0 = 1, He_1 = x and He_2 = x^2 - 1. (b) He_3 = x^3 - 3x and He_4 = x^4 - 6x^2 + 3, with their zeros marked,
cut where |y| > 8. The polynomials come from the recurrence He_{k+1} = x He_k - k He_{k-1} of the function Hermite of
examples/P6/representation, and the program checks them against the coefficients and the value He_3(1.5) = -1.125
of the test TestHermite.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _mrep import hermite

COEF = {2: [-1, 0, 1], 3: [0, -3, 0, 1], 4: [3, 0, -6, 0, 1]}
XS = np.linspace(-3, 3, 61)
for n, c in COEF.items():
    assert np.allclose([hermite(n, x) for x in XS], np.polynomial.polynomial.polyval(XS, c))
assert math.isclose(hermite(3, 1.5), -1.125)
Z3 = [-math.sqrt(3), 0.0, math.sqrt(3)]
Z4 = [s * math.sqrt(3 + e * math.sqrt(6)) for s in (-1, 1) for e in (-1, 1)]
assert all(math.isclose(hermite(3, z), 0, abs_tol=1e-12) for z in Z3)
assert all(math.isclose(hermite(4, z), 0, abs_tol=1e-12) for z in Z4)

ALT = ("Two panels over x from -3 to 3. The first one shows the constant 1, the line x and the parabola x squared "
       "minus 1, which has its least value -1 at 0 and crosses 0 at -1 and 1. The second one shows the odd cubic "
       "He 3, with the value 2 at -1, the value -2 at 1 and zeros at minus root 3, 0 and root 3 marked by filled "
       "dots, and the even quartic He 4, with the value 3 at 0, two dips to -6 at plus and minus root 3 and four "
       "zeros near -2.33, -0.74, 0.74 and 2.33 marked by open dots. Both curves leave the panel at the heights 8 "
       "and -8.")


@figure("p6-mrep-hermite", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def hermite_figure(a, b):
    a.axes(-3, 3, -3, 8, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[-2, 2, 4, 6, 8], over=0.3)
    for n, color, at in [(0, "series1", (3, 1)), (1, "series2", (3, 3)), (2, "series3", (2.9, 7.4))]:
        a.function(lambda x, n=n: hermite(n, x), -3, 3, n=120, ymax=8, color=color, width=0.9)
        a.label(at, f"\\mathrm{{He}}_{n}", pos="right" if n < 2 else "left", color=color)
    b.axes(-3, 3, -8, 8, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[-6, -3, 3, 6], over=0.3)
    b.function(lambda x: hermite(3, x), -3, 3, n=160, ymax=8, color="series4", width=0.9)
    b.function(lambda x: hermite(4, x), -3, 3, n=160, ymax=8, color="series5", width=0.9)
    b.label((2.2, 7.2), "\\mathrm{He}_3", pos="left", color="series4")
    b.label((-2.75, 7.2), "\\mathrm{He}_4", pos="right", color="series5")
    for z in Z3:
        b.point((z, 0), color="series4", r=1.3)
    for z in Z4:
        b.point((z, 0), color="series5", r=1.3, hollow=True)
