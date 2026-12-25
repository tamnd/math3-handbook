"""N1, Chapter 16, fig:elem-sin-cos. The sine and cosine on [-2 pi, 2 pi], computed from their power series.

sin and cos are summed from their series (30 terms each) and checked against math.sin and math.cos. The graph of
cos is the graph of sin moved left by pi/2. The zeros of sin are the multiples of pi; the zeros of cos are the odd
multiples of pi/2. The method: the program checks the series values, the shift cos x = sin(x + pi/2), and the
zeros.
"""

import math

from mhb.figlib import FULL, figure, style


def sin_s(x, terms=30):
    s, t = 0.0, x
    for n in range(terms):
        s += t
        t *= -x * x / ((2 * n + 2) * (2 * n + 3))
    return s


def cos_s(x, terms=30):
    s, t = 0.0, 1.0
    for n in range(terms):
        s += t
        t *= -x * x / ((2 * n + 1) * (2 * n + 2))
    return s


P = math.pi
for k in range(-200, 201):
    x = k * 2 * P / 200
    assert abs(sin_s(x) - math.sin(x)) < 1e-12 and abs(cos_s(x) - math.cos(x)) < 1e-12
    assert abs(cos_s(x) - sin_s(x + P / 2)) < 1e-12
for k in range(-2, 3):
    assert abs(sin_s(k * P)) < 1e-12
for k in (-3, -1, 1, 3):
    assert abs(cos_s(k * P / 2)) < 1e-12

ALT = ("The graphs of sin x and cos x for x from -2 pi to 2 pi. Both waves stay between -1 and 1. The sine "
       "passes through 0 at 0, plus or minus pi and plus or minus 2 pi; the cosine has its peak 1 at 0 and "
       "crosses 0 at the odd multiples of pi/2.")


@figure("n1-sin-cos", size=(FULL, 1.8), aspect="auto", alt=ALT)
def sin_cos(c):
    xt = [-2 * P, -3 * P / 2, -P, -P / 2, P / 2, P, 3 * P / 2, 2 * P]
    xl = [r"-2\pi", r"-\tfrac{3\pi}{2}", r"-\pi", r"-\tfrac{\pi}{2}", r"\tfrac{\pi}{2}", r"\pi", r"\tfrac{3\pi}{2}", r"2\pi"]
    c.axes(-2 * P, 2 * P, -1.3, 1.3, xlabel="", ylabel="", yticks=[-1, 1], yticklabels=["-1", ""],
           xticks=xt, xticklabels=[""] * len(xt), zero="")
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    for t, lab in zip(xt, xl):
        rising = (cos_s(t) if abs(sin_s(t)) < 1e-9 else -sin_s(t)) > 0
        c.label((t, 0), lab, pos="below right" if rising else "below left", size="footnotesize", gap=2.6)
    c.label((0, 1), "1", pos="above left", size="footnotesize", gap=4)
    c.function(sin_s, -2 * P, 2 * P, n=400, color="accent")
    c.function(cos_s, -2 * P, 2 * P, n=400, color="ink", width=style.VECTOR, dash="dashed")
    c.label((P / 2, 1), r"\sin", pos="above", color="accent", size="footnotesize")
    c.label((2 * P, 1), r"\cos", pos="above", size="footnotesize")
