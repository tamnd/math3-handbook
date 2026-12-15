"""N1, Chapter 16, fig:elem-niven-integrand. Niven's integrand f_n(x) sin x is positive on (0, pi) and tiny for large n.

Niven's proof uses f_n(x) = x^n (a - b x)^n / n! with pi = a/b. The picture takes the real numbers a = pi, b = 1
(the shape is the same) and draws f_n(x) sin x on [0, pi] for n = 1, 2, 4 and 6. Each curve is symmetric about
pi/2 and has its peak there, of height (pi^2/4)^n/n!. The method: the program checks f_n(x) sin x > 0 inside (0, pi), and checks the bound
max f_n <= (pi^2/4)^n / n! against the values 2.467, 3.044, 1.544 and 0.313 quoted in the text for n = 1, 2, 4, 6,
and that the integral of f_n sin goes to 0.
"""

import math

from mhb.figlib import WIDE, figure, style

P = math.pi


def f(n):
    return lambda x: x ** n * (P - x) ** n / math.factorial(n) * math.sin(x)


BOUND = {n: (P * P / 4) ** n / math.factorial(n) for n in (1, 2, 4, 6)}
assert [round(BOUND[n], 3) for n in (1, 2, 4, 6)] == [2.467, 3.044, 1.544, 0.313]
PEAK = {}
for n in (1, 2, 4, 6):
    vals = [f(n)(P * k / 1000) for k in range(1, 1000)]
    assert min(vals) > 0
    PEAK[n] = max(vals)
    assert PEAK[n] <= BOUND[n] + 1e-12 and abs(f(n)(P / 2) - BOUND[n]) < 1e-12


def integral(n, m=2000):
    h = P / m
    return sum(f(n)((k + 0.5) * h) for k in range(m)) * h


assert integral(10) < integral(6) < integral(2) and integral(20) < 1e-3

ALT = ("Four hump-shaped curves on [0, pi]: f_n(x) sin x for n = 1, 2, 4 and 6, each with its peak at pi/2. The "
       "peak heights are 2.47, 3.04, 1.54 and 0.31: the height first grows and then falls towards 0, and the hump "
       "gets narrower as n grows.")


@figure("n1-niven-integrand", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def niven(c):
    c.axes(0, P, 0, 3.3, xlabel="x", ylabel="", xticks=[P / 2, P], xticklabels=[r"\tfrac{\pi}{2}", r"\pi"],
           yticks=[1, 2, 3])
    dashes = {1: "dotted", 2: "dashed", 4: "dash dot", 6: "solid"}
    for n in (1, 2, 4, 6):
        c.function(f(n), 0, P, n=300, color="accent" if n == 6 else "ink",
                   width=style.CURVE if n == 6 else style.CTRL, dash=dashes[n])
        c.label((P / 2, BOUND[n]), f"n = {n}", pos="above right", math=False, size="scriptsize",
                color="accent" if n == 6 else "ink")
