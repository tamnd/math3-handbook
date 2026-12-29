"""P6, Chapter 12, fig:fkac-reversal. Two points, spread by noise and brought back by the reversed equation.

dX = -X dt + sqrt(2) dB from mass 1/2 at -1 and at 1, so p_t is the mixture with equal weights of N(m, v) and
N(-m, v), m = e^{-t}, v = 1 - e^{-2t}. (a) p_t at t = 0.05, 0.3, 1 and 3. (b) Reverse (examples/P6/feynmankac) with
the seed 126: 2000 particles drawn from p_3 and run by dY = (Y + 2 d_y log p_{3 - s}(Y)) ds + sqrt(2) dW in 3000 steps
up to s = 3 - 0.01. The histograms, in bins of width 0.1 and as densities, of the starts (light) and the ends (dark),
with p_3 and p_{0.01} as curves. The program checks the mean 0.9855 and the standard deviation 0.1397 of |Y| at the
end and the fraction 0.5110 above 0 of ex:fkac-reversal.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _fkac import bars, curve, legend, mixture, reverse

TIMES = (0.05, 0.3, 1.0, 3.0)
DASH = ("solid", "dashed", "dotted", "dash dot")
START, END = reverse(126, 3.0, 0.01, 3000, 2000)
EDGES = np.linspace(-4.2, 4.2, 85)
H0 = np.histogram(START, EDGES)[0] / (len(START) * 0.1)
H1 = np.histogram(END, EDGES)[0] / (len(END) * 0.1)
A = np.abs(END)

assert abs(A.mean() - 0.9855) < 5e-5 and abs(math.sqrt((END ** 2).mean() - A.mean() ** 2) - 0.1397) < 5e-5
assert abs((END > 0).mean() - 0.5110) < 5e-5
assert -4.2 < START.min() and START.max() < 4.2 and H1.max() < 1.75
assert abs(float(mixture(3.0, 0.0)) - 1 / math.sqrt(2 * math.pi * (1 - math.exp(-6)))
           * math.exp(-math.exp(-6) / (2 * (1 - math.exp(-6))))) < 1e-12

ALT = ("Two panels. The first one shows four curves over y from -3.5 to 3.5: the curve for t = 0.05 has two narrow "
       "peaks near -0.95 and 0.95, the curve for t = 0.3 has two lower and wider peaks closer to 0, and the curves "
       "for t = 1 and t = 3 have one hump at 0, the last one close to the standard normal bell; a key names the "
       "four times. The second one "
       "shows a light wide histogram around 0 that follows a bell curve, and a dark histogram with two tall narrow "
       "peaks near -1 and 1 that follows a curve with two peaks of about 1.4.")


@figure("p6-fkac-reversal", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def reversal(a, b):
    a.axes(-3.5, 3.5, 0, 0.7, xlabel="y", ylabel="", xticks=[-3, -1, 0, 1, 3], yticks=[0.25, 0.5], over=0.2,
           zero="", origin=(-3.5, 0))
    for i, t in enumerate(TIMES):
        a.curve(curve(lambda y, t=t: mixture(t, y), -3.5, 3.5, 400), color=f"series{i + 1}", width=1.0,
                dash=DASH[i])
    legend(a, 1.6, 0.66, 0.075, 0.55,
           [(f"t = {t:g}", f"series{i + 1}", DASH[i]) for i, t in enumerate(TIMES)])
    b.axes(-4.2, 4.2, 0, 1.6, xlabel="y", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.5, 1, 1.5],
           over=0.2, zero="", origin=(-4.2, 0))
    bars(b, EDGES, [round(float(y), 4) for y in H0], color="series1", k=0.8)
    bars(b, EDGES, [round(float(y), 4) for y in H1], color="series2", k=0.35)
    b.curve(curve(lambda y: mixture(3.0, y), -4.2, 4.2, 300), color="series1", width=0.9)
    b.curve(curve(lambda y: mixture(0.01, y), -4.2, 4.2, 1200), color="series2", width=0.9)
