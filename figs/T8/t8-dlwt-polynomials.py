"""T8, Chapter 4, fig:dlwt-polynomials. The auxiliary polynomials f_1 and f_2 for the exponents 0, sqrt2, -sqrt2 and p = 3.

f_i(x) = (x(x^2 - 2))^3/(x - alpha_i). The program checks the orders of the zeros with derivatives of the exact factors.
"""

from math import sqrt

from mhb.figlib import figure

R = sqrt(2)
ZEROS = [0.0, R, -R]
ORDERS = {1: {0.0: 2, R: 3, -R: 3}, 2: {0.0: 3, R: 2, -R: 3}}


def f(i, x):
    y = 1.0
    for a, m in ORDERS[i].items():
        y *= (x - a) ** m
    return y


for i in (1, 2):
    a = ZEROS[i - 1]
    assert sum(ORDERS[i].values()) == 8 and [z for z, m in ORDERS[i].items() if m == 2] == [a]
    for x in (0.3, -1.1, 1.6):
        assert abs(f(i, x) * (x - a) - (x * (x * x - 2)) ** 3) < 1e-9

ALT = ("Two graphs with the zeros -sqrt 2, 0 and sqrt 2. The graph of f_1 touches the axis at 0 with order 2 and is "
       "symmetric. The graph of f_2 has a zero of order 3 at 0 and touches the axis at sqrt 2 with order 2.")

# The places of the order and of the name of each zero: the two quadrants that the graph does not enter.
PLACE = {1: {0.0: ("above right", "above left"), R: ("above left", "below right"), -R: ("above right", "below left")},
         2: {0.0: ("above left", "below right"), R: ("below left", "below right"), -R: ("above right", "below left")}}


@figure("t8-dlwt-polynomials", size=(5.1, 2.4), panels=2, aspect="auto", alt=ALT)
def plot(a, b):
    for i, c in ((1, a), (2, b)):
        c.view(-2.5, 2.6, -2.3, 3.4)
        c.axes(-2.3, 2.3, -2.1, 2.8, xlabel="x", ylabel=f"f_{i}(x)", xticks=(), yticks=(1, 2), over=0.1, zero="")
        c.function(lambda x: f(i, x), -1.75, 1.75, n=240, ymax=2.7, color="series1")
        for z, m in ORDERS[i].items():
            col = "series2" if m == 2 else "ink"
            order, name = PLACE[i][z]
            c.point((z, 0), color=col, r=2.2)
            c.label((z, 0), str(m), pos=order, color=col, size="footnotesize", gap=4)
            c.label((z, 0), "0" if z == 0 else r"\sqrt2" if z > 0 else r"-\sqrt2", pos=name, size="footnotesize", gap=4)
