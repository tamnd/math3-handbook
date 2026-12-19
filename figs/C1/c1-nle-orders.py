"""C1, Chapter 2, fig:nle-orders. The errors of six methods on x^3 - 2x - 5 = 0 against the number of evaluations.

Each method runs in double precision as its Go function in examples/C1/roots does: bisection, regula falsi and the
Illinois method from [2, 3], the secant method from 3 and 2, Brent's method from [2, 3], and Newton's method from 3.
An evaluation of f or of f' counts 1, so a Newton step costs 2, and the methods from [2, 3] or from two points start
with 2. The program checks the counts of the text: bisection needs 52 midpoints, regula falsi 33 points with the
rate 0.3684, Illinois 8, the secant method 7 points after x0 and x1, and Brent 6 steps with the points of the run in
the text. Errors of 0 are drawn at 10^-17.
"""

import math

from _c1 import logaxes
from mhb.figlib import FULL, figure, style

P = 2.0945514815423265
U = 2.0 ** -53


def f(x):
    return x * x * x - 2 * x - 5


def bisect(a, b):
    fa, xs = f(a), []
    while True:
        m = a + (b - a) / 2
        xs.append(m)
        if m in (a, b):
            return xs
        fm = f(m)
        if fm == 0:
            return xs
        if (fm < 0) == (fa < 0):
            a, fa = m, fm
        else:
            b = m


def falsi(a, b, illinois, tol=1e-15):
    fa, fb, side, xs = f(a), f(b), 0, []
    for k in range(100):
        x = b - fb * (b - a) / (fb - fa)
        fx = f(x)
        xs.append(x)
        if fx == 0 or (k > 0 and abs(x - xs[k - 1]) <= tol):
            return xs
        if (fx < 0) == (fa < 0):
            a, fa = x, fx
            if illinois and side == 1:
                fb /= 2
            side = 1
        else:
            b, fb = x, fx
            if illinois and side == -1:
                fa /= 2
            side = -1
    return xs


def secant(x0, x1, tol=1e-15):
    xs, f0, f1 = [x0, x1], f(x0), f(x1)
    while f1 != f0:
        dx = f1 * (xs[-1] - xs[-2]) / (f1 - f0)
        xs.append(xs[-1] - dx)
        if abs(dx) <= tol:
            break
        f0, f1 = f1, f(xs[-1])
    return xs


def newton(x, tol=1e-15):
    xs = [x]
    while True:
        dx = f(xs[-1]) / (3 * xs[-1] * xs[-1] - 2)
        xs.append(xs[-1] - dx)
        if abs(dx) <= tol:
            return xs


def brent(a, b, t=0.0):
    fa, fb = f(a), f(b)
    c, fc, d = a, fa, b - a
    e, steps = d, []
    while True:
        if (fb > 0) == (fc > 0):
            c, fc, d = a, fa, b - a
            e = d
        if abs(fc) < abs(fb):
            a, b, c, fa, fb, fc = b, c, b, fb, fc, fb
        tol = 4 * U * abs(b) + t
        m = (c - b) / 2
        if abs(m) <= tol or fb == 0:
            return b, steps
        kind = "bisection"
        if abs(e) >= tol and abs(fa) > abs(fb):
            s = fb / fa
            if a == c:
                p, q, kind = 2 * m * s, 1 - s, "secant"
            else:
                q, r = fa / fc, fb / fc
                p = s * (2 * m * q * (q - r) - (b - a) * (r - 1))
                q = (q - 1) * (r - 1) * (s - 1)
                kind = "inverse quadratic"
            if p > 0:
                q = -q
            else:
                p = -p
            if 2 * p < 3 * m * q - abs(tol * q) and p < abs(e * q / 2):
                e, d = d, p / q
            else:
                kind = "bisection"
        if kind == "bisection":
            d = e = m
        a, fa = b, fb
        b += d if abs(d) > tol else math.copysign(tol, m)
        fb = f(b)
        steps.append((b, kind))


BI, RF, IL = bisect(2.0, 3.0), falsi(2.0, 3.0, False), falsi(2.0, 3.0, True)
SE, NE = secant(3.0, 2.0), newton(3.0)
XB, BR = brent(2.0, 3.0)
assert len(BI) == 52 and len(RF) == 33 and len(IL) == 8 and round((RF[20] - P) / (RF[19] - P), 4) == 0.3684
assert len(SE) - 2 == 7 and SE[-1] == P and NE[5] == 2.0945514815423474
assert [x for x, _ in BR] == [2.0588235294117645, 2.0956589322913497, 2.094528891117347, 2.0945514674640098,
                              2.094551481542327, 2.0945514815423261]
assert [k for _, k in BR] == ["secant", "inverse quadratic", "secant", "secant", "inverse quadratic", "secant"]


def lg(x):
    return math.log10(max(abs(x - P), 1e-17))


SERIES = [  # (points as (evaluations, x), colour, dash, label, label position)
    ([(k + 2, x) for k, x in enumerate(BI)], "series1", "solid", r"\text{bisection}"),
    ([(k + 3, x) for k, x in enumerate(RF)], "series2", "dashed", r"\text{regula falsi}"),
    ([(k + 3, x) for k, x in enumerate(IL)], "series3", "dotted", r"\text{Illinois}"),
    ([(k + 1, x) for k, x in enumerate(SE)][1:], "series4", "dash dot", r"\text{secant}"),
    ([(2 * k, x) for k, x in enumerate(NE)], "series5", "densely dashed", r"\text{Newton}"),
]

ALT = ("A plot of the error against the number of evaluations of f, from 0 to 36, on a scale of powers of ten from "
       "10^-17 to 1. Bisection falls along a straight line with slope log10 2 per evaluation and reaches about "
       "10^-10 at 36. Regula falsi falls along a steeper straight line and reaches 10^-15 near 35. The Illinois, "
       "secant and Newton curves bend down ever faster and reach the root within 8 to 14 evaluations; Brent's "
       "points, drawn as dots, do the same in 8.")


@figure("c1-nle-orders", size=(FULL, 2.5), aspect="auto", alt=ALT)
def orders(c):
    logaxes(c, 0, 36.5, -17, 0.5, xlabel=r"\text{evaluations}", ylabel=r"\lvert x - p \rvert",
            xticks=[0, 5, 10, 15, 20, 25, 30, 35], xlog=False, yticks=[-16, -12, -8, -4, 0], over=0.6)
    for pts, col, dash, lab in SERIES:
        pts = [(n, lg(x)) for n, x in pts if n <= 36]
        c.polyline(pts, color=col, width=style.VECTOR, dash=dash)
        c.label(pts[-1] if col in ("series1", "series2") else pts[-2], lab, pos="above right", size="footnotesize",
                color=col, halo=True)  # the steep curves run through the labels near the foot
    for k, (x, _) in enumerate(BR):
        c.point((k + 3, lg(x)), r=1.3)
    c.label((5, lg(BR[2][0])), r"\text{Brent}", pos="left", size="footnotesize")
