"""T8, Chapter 2, fig:dcfr-e-integrals. The integrands of A_n, B_n, C_n for n = 1 and n = 2.

The program checks with Simpson's rule that the integrals are the errors q e - p of the convergents 3, 8/3, 11/4 and 19/7,
87/32, 106/39 of e, up to the signs of the text, and that the bound e/(n! 4^n) holds.
"""

from math import e, exp, factorial

from mhb.figlib import FULL, figure


def f(kind, n, x):
    a, b = {"A": (n, n), "B": (n + 1, n), "C": (n, n + 1)}[kind]
    return x ** a * (x - 1) ** b * exp(x) / factorial(n)


def simpson(g, k=400):
    return sum((1 if i in (0, k) else 4 if i % 2 else 2) * g(i / k) for i in range(k + 1)) / (3 * k)


WANT = {("A", 1): e - 3, ("B", 1): 8 - 3 * e, ("C", 1): 11 - 4 * e,
        ("A", 2): 7 * e - 19, ("B", 2): 87 - 32 * e, ("C", 2): 106 - 39 * e}
for (kind, n), w in WANT.items():
    assert abs(simpson(lambda x: f(kind, n, x)) - w) < 1e-8
    assert all(abs(f(kind, n, i / 200)) <= e / (factorial(n) * 4 ** n) for i in range(201))

ALT = ("Two panels over the interval from 0 to 1. For n = 1 the integrands A and B are negative bumps and C is a positive one, all between "
       "-0.68 and 0.68. For n = 2 A and B are positive bumps and C is negative, all between -0.085 and 0.085.")


@figure("t8-dcfr-e-integrals", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def plot(a, b):
    for c, n, top, ticks in ((a, 1, 0.72, [-0.5, 0.5]), (b, 2, 0.09, [-0.05, 0.05])):
        c.view(-0.2, 1.22, -1.12 * top, 1.18 * top)
        c.axes(0, 1.12, -top, 1.15 * top, xlabel="", xticks=[1], yticks=ticks, over=0)
        c.label((1.12, 0), "x", pos="right", gap=2)
        m = e / (factorial(n) * 4 ** n)
        for s in (-m, m):
            c.segment((0, s), (1, s), color="muted", width=0.5, dash="dashed")
        for kind, col, dash in (("A", "series1", "solid"), ("B", "series2", "dashed"), ("C", "series3", "dotted")):
            c.path([(i / 80, f(kind, n, i / 80)) for i in range(81)], color=col, width=1.0, dash=dash)
        c.label((0.5, 1.02 * top), f"n = {n}", pos="above", size="scriptsize")
        for kind, col, x, where in (("A", "series1", 0.38, "above left" if n == 2 else "below left"),
                                    ("B", "series2", 0.64, "below" if n == 2 else "above"), ("C", "series3", 0.4, "below" if n == 2 else "above")):
            c.label((x, f(kind, n, x)), f"{kind}_{n}", pos=where, size="scriptsize", color=col, gap=3)
