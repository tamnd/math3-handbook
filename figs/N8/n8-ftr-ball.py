"""N8, Chapter 5, fig:ftr-ball. Radial transforms: the unit disc of R^2 and e^{-|x|} in dimensions 1, 2, 3.

(a) The transform J_1(2 pi rho)/rho of the indicator of the unit disc, with the value pi (the area) at 0, zeros at
j_{1,1}/(2 pi) = 0.6098 and j_{1,2}/(2 pi) = 1.1166, minimum -0.4156 near rho = 0.817, and the dashed envelope
+-rho^{-3/2}/pi. J_1(z) is computed from Bessel's integral (1/pi) int_0^pi cos(t - z sin t) dt by the trapezoid
rule with 400 points and checked against its power series; the transform is checked against the chord integral
int_{-1}^{1} 2 sqrt(1 - x^2) cos(2 pi rho x) dx at rho = 0.3, 1, 2. (b) (1 + 4 pi^2 rho^2)^{-(n+1)/2} for n = 1, 2, 3.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def j1(z, m=400):
    h = PI / m
    s = 0.5 * (math.cos(0) + math.cos(PI))
    s += sum(math.cos(k * h - z * math.sin(k * h)) for k in range(1, m))
    return s * h / PI


def j1_series(z):
    return sum((-1) ** k * (z / 2) ** (2 * k + 1) / (math.factorial(k) * math.factorial(k + 1)) for k in range(40))


def disc(rho):
    return PI if rho == 0 else j1(2 * PI * rho) / rho


def chord(rho, m=200000):
    h = 2 / m
    xs = (-1 + (k + 0.5) * h for k in range(m))
    return sum(2 * math.sqrt(1 - x * x) * math.cos(2 * PI * rho * x) for x in xs) * h


for z in (0.5, 3.0, 7.0, 15.0):
    assert abs(j1(z) - j1_series(z)) < 1e-10
for rho in (0.3, 1, 2):
    assert abs(chord(rho) - disc(rho)) < 1e-6


def zero(a, b):
    for _ in range(60):
        m = (a + b) / 2
        a, b = (a, m) if disc(a) * disc(m) <= 0 else (m, b)
    return a


Z1, Z2 = zero(0.5, 0.7), zero(1.0, 1.2)
assert round(Z1, 4) == 0.6098 and round(Z2, 4) == 1.1166
assert round(2 * PI * Z1, 7) == 3.8317060
lo = min((disc(0.7 + 0.0001 * k), 0.7 + 0.0001 * k) for k in range(3000))
assert round(lo[0], 4) == -0.4156 and round(lo[1], 3) == 0.817
for rho in (5.3, 10.1, 20.2):
    assert abs(disc(rho)) <= rho ** -1.5 / PI * 1.02


def radial(n, rho):
    return (1 + 4 * PI * PI * rho * rho) ** (-(n + 1) / 2)


E0, E1 = (1 / (0.6 * PI)) ** (2 / 3), (1 / (3.4 * PI)) ** (2 / 3)

ALT = ("Two panels. Left: the transform of the unit disc against rho from 0 to 2.5, starting at pi, crossing zero "
       "at 0.6098 and 1.1166, with waves that shrink inside the dashed envelope plus and minus rho^(-3/2)/pi. Right: "
       "three decreasing curves from 1 at rho = 0, for n = 1 (solid), 2 (dashed) and 3 (dotted); the higher the "
       "dimension, the faster the fall.")


@figure("n8-ftr-ball", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", ratios=(1.5, 1), alt=ALT)
def ball(left, right):
    left.axes(0, 2.6, -0.6, 3.4, xlabel=r"\rho", ylabel="", xticks=[1, 2], yticks=[0, 1, 3], origin=(0, -0.6), over=0.12)
    left.path([(0, 0), (2.6, 0)], color="muted", width=0.4)
    left.function(lambda r: r ** -1.5 / PI, E1, 2.5, n=300, color="muted", width=0.6, dash="dashed")
    left.function(lambda r: -r ** -1.5 / PI, E0, 2.5, n=300, color="muted", width=0.6, dash="dashed")
    left.function(disc, 0, 2.5, n=500, color="series1", width=0.9)
    for z in (Z1, Z2):
        left.point((z, 0), r=1.1, color="series1")
    left.caption = r"$J_1(2\pi\rho)/\rho$"
    right.axes(0, 1.05, 0, 1.1, xlabel=r"\rho", ylabel="", xticks=[0.5, 1], yticks=[1], over=0.08)
    for n, dash, col in ((1, "solid", "series1"), (2, "dashed", "series2"), (3, "dotted", "series3")):
        right.function(lambda r, n=n: radial(n, r), 0, 1, n=300, color=col, width=0.9, dash=dash)
    right.caption = r"$(1 + 4\pi^2\rho^2)^{-(n+1)/2}$"
