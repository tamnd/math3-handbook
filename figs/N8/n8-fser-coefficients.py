"""N8, Chapter 1, fig:fser-coefficients. How fast the Fourier coefficients of three functions decay.

Both axes are logarithmic: the point (log10 n, log10 |c_n|) is drawn for n = 1, ..., 99. The square wave, with a jump,
has |c_n| = 2/(pi n) for odd n: a line of slope -1. The triangle wave, continuous with a corner, has |c_n| = 2/(pi n^2)
for odd n: a line of slope -2. The function e^{cos theta} is smooth; its coefficients are the values I_n(1) =
sum_m (1/2)^(2m + n)/(m! (m + n)!) of the modified Bessel function: 0.565, 0.136, 0.0222, 0.00274, 0.000271 and
0.0000225 for n = 1, ..., 6, falling faster than every power of n. The program computes the three sets of coefficients
by the trapezoid rule with 4096 points and checks them against these formulas.
"""

import cmath
import math

from mhb.figlib import figure

PI = math.pi
M = 4096
GRID = [2 * PI * j / M for j in range(M)]


def trap(f, n):
    return sum(f(t) * cmath.exp(-1j * n * t) for t in GRID) / M


def square(t):
    return 0.0 if t in (0.0, PI) else (1.0 if t < PI else -1.0)


def triangle(t):
    return t if t <= PI else 2 * PI - t


def bessel(n):
    return sum(0.5 ** (2 * m + n) / (math.factorial(m) * math.factorial(m + n)) for m in range(30))


for n in (1, 2, 3, 5, 9):
    assert abs(abs(trap(square, n)) - (2 / (PI * n) if n % 2 else 0)) < 1e-4
    assert abs(abs(trap(triangle, n)) - (2 / (PI * n * n) if n % 2 else 0)) < 1e-6
SMOOTH = [bessel(n) for n in range(1, 7)]
for n in range(1, 7):
    assert abs(trap(lambda t: math.exp(math.cos(t)), n) - SMOOTH[n - 1]) < 1e-12
assert [round(x, 2 - int(math.floor(math.log10(x)))) for x in SMOOTH] == [0.565, 0.136, 0.0222, 0.00274, 0.000271,
                                                                          0.0000225]

L = math.log10
ODD = range(1, 100, 2)

ALT = ("Both axes logarithmic, n from 1 to 100 across and the size of the n-th Fourier coefficient from 10^-5 to 1 up. "
       "The coefficients of the square wave lie on a line of slope -1, those of the triangle wave on a steeper line of "
       "slope -2. The coefficients of the smooth function e^(cos theta) plunge below both lines and leave the picture "
       "after n = 6.")


@figure("n8-fser-coefficients", size=(3.9, 2.3), aspect="auto", alt=ALT)
def coefficients(c):
    c.axes(0, 2.05, -5.0, 0.2, xlabel="n", ylabel="", xticks=[0, 1, 2], xticklabels=["1", "10", "100"],
           yticks=[-5, -4, -3, -2, -1, 0], yticklabels=["10^{-5}", "10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"],
           over=0.12, zero="", origin=(0, -5.0))
    for n in ODD:
        c.point((L(n), L(2 / (PI * n))), r=1.1, color="series1")
        c.point((L(n), L(2 / (PI * n * n))), r=1.1, color="series2", hollow=True)
    for n in range(1, 7):
        c.point((L(n), L(SMOOTH[n - 1])), r=1.2, color="series3")
    c.label((L(99), L(2 / (PI * 99))), r"\tfrac{2}{\pi n}", pos="above", size="scriptsize", color="series1", gap=3)
    c.label((L(99), L(2 / (PI * 99 * 99))), r"\tfrac{2}{\pi n^2}", pos="above", size="scriptsize", color="series2",
            gap=3)
    c.label((L(5), L(SMOOTH[4])), r"e^{\cos\theta}", pos="left", size="scriptsize", color="series3", gap=4)
