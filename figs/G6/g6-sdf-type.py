"""G6, Chapter 3, fig:sdf-type. A real covector on C and its parts of type (1, 0) and (0, 1).

The covector is alpha = P dx + Q dy with P = 1.2 and Q = 0.8, so alpha^{1,0} = a dz with a = (P - iQ)/2 = 0.6 - 0.4i,
and alpha^{0,1} is conj(a) d zbar. The tangent vector v = e^{it} runs once round the unit circle. (a) The values
a e^{it}. (b) The values conj(a) e^{-it}. (c) Their sum P cos t + Q sin t, which stays on the real segment from -2|a|
to 2|a|. The dots are at t = 0, pi/4 and pi/2. The program checks that the parts add up to alpha, that the first is
C-linear and the second antilinear, and that the largest value of alpha on the circle is 2|a| = 1.4422.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

P, Q = 1.2, 0.8
A = complex(P, -Q) / 2


def f10(v):
    return A * v


def f01(v):
    return A.conjugate() * v.conjugate()


def alpha(v):
    return P * v.real + Q * v.imag


VS = [cmath.exp(1j * t) for t in np.linspace(0, 2 * math.pi, 721)]
for v in VS:
    assert abs(f10(v) + f01(v) - alpha(v)) < 1e-12
    assert abs(f10(1j * v) - 1j * f10(v)) < 1e-12 and abs(f01(1j * v) + 1j * f01(v)) < 1e-12
assert abs(max(alpha(v) for v in VS) - 2 * abs(A)) < 1e-4 and abs(2 * abs(A) - 1.4422) < 1e-4

MARKS = [(0, "0"), (math.pi / 4, r"\frac{\pi}{4}"), (math.pi / 2, r"\frac{\pi}{2}")]
ALT = ("Three panels with a real and an imaginary axis. (a) A circle round 0 with dots marked 0, pi over 4 and pi "
       "over 2 that follow each other counterclockwise from the lower right. (b) The mirror image: the dots follow "
       "each other clockwise from the upper right. (c) A thick segment on the real axis from -2|a| to 2|a|, with "
       "three dots near its right end, those of 0 and pi over 4 further right than that of pi over 2.")


def axes(c):
    c.path([(-1.6, 0), (1.6, 0)], color="muted", width=0.45)
    c.path([(0, -0.95), (0, 0.95)], color="muted", width=0.45)


def xy(z):
    return (z.real, z.imag)


@figure("g6-sdf-type", size=(FULL * 0.95, 1.6), panels=3, share=True, alt=ALT)
def plot(a, b, c):
    r = abs(A)
    for pan, f, s in ((a, f10, 1), (b, f01, -1)):
        axes(pan)
        pan.circle((0, 0), r, color="accent", width=1.1)
        for k, (t, name) in enumerate(MARKS):
            z = f(cmath.exp(1j * t))
            pan.point(xy(z), r=1.9)
            pan.label(xy(z), name, pos=s * (-40, 35, 50)[k], size="footnotesize", gap=3.5)
        t0 = 2.4
        z0, z1 = f(cmath.exp(1j * t0)), f(cmath.exp(1j * (t0 + 0.12)))
        pan.arrow(xy(z0), xy(z1), color="accent", width=1.1)
    axes(c)
    c.segment((-2 * r, 0), (2 * r, 0), color="accent", width=1.8)
    for k, (t, name) in enumerate(MARKS):
        x = alpha(cmath.exp(1j * t))
        c.point((x, 0), r=1.9)
        c.label((x, 0), name, pos=("below", "above", "above")[k], size="footnotesize", gap=6 if k else 4)
    c.label((2 * r, 0), "2|a|", pos="below right", size="footnotesize", gap=4)
    c.label((-2 * r, 0), "-2|a|", pos="below", size="footnotesize", gap=4)
