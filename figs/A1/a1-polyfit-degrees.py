"""A1, Chapter 11, fig:polyfit-degrees. Least squares fits of degree 1, 3 and 9 to the same ten noisy points.

The method: ten points t_i = i/9 for i = 0, ..., 9, with y_i = sin(2 pi t_i) plus noise drawn from a normal law with
standard deviation 0.15 (a fixed seed, so the figure is the same at each run). For each degree d the program builds the
matrix with the columns 1, t, ..., t^d, finds the least squares coefficients by QR (numpy.linalg.lstsq), and prints
the sum of the squared residuals under the panel. It checks that the sum decreases with the degree and that the fit of
degree 9 passes through all ten points (sum below 1e-16), because ten points fix a polynomial of degree 9.
"""

import numpy as np

from mhb.figlib import FULL, figure

RNG = np.random.default_rng(11)
T = np.arange(10) / 9
Y = np.sin(2 * np.pi * T) + 0.15 * RNG.standard_normal(10)
DEGREES = (1, 3, 9)


def fit(d):
    a = np.vander(T, d + 1, increasing=True)
    coef = np.linalg.lstsq(a, Y, rcond=None)[0]
    r = Y - a @ coef
    return coef, float(r @ r)


FITS = {d: fit(d) for d in DEGREES}
SSE = [FITS[d][1] for d in DEGREES]
assert SSE[0] > SSE[1] > SSE[2] and SSE[2] < 1e-16
ALT = ("Three panels with the same ten points that follow one period of a sine wave with some noise. On the left a "
       "straight line misses the wave. In the middle a cubic follows the wave closely. On the right a polynomial of "
       "degree 9 passes through every point but swings up and down between the points near the ends.")


def panel(c, d):
    coef, s = FITS[d]
    c.axes(0, 1.05, -1.6, 1.6, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 1], xticklabels=["", ""])
    # the last point sits just under the axis at t = 1, and the curves reach it from the left, so the 1 goes above right
    c.label((1, 0), "1", pos="above right", size="footnotesize", gap=2.0)
    c.function(lambda t: float(np.polynomial.polynomial.polyval(t, coef)), 0, 1, n=300, ymax=1.6)
    c.points(list(zip(T, Y, strict=True)))
    words = f"degree {d}: " + (r"sum $0$" if s < 1e-12 else rf"sum ${s:.2f}$")
    c.text((0.5, -2.1), words, size="footnotesize")


@figure("a1-polyfit-degrees", size=(FULL, 2.1), panels=3, aspect="auto", alt=ALT)
def degrees(a, b, c):
    for canvas, d in zip((a, b, c), DEGREES, strict=True):
        panel(canvas, d)
