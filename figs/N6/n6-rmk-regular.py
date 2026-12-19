"""N6, Chapter 12, fig:rmk-regular. Functions in C_c that increase to the indicator of an open set.

Here U = (0, 4), with the compact sets L_n = [2^(-n), 4 - 2^(-n)] that increase to U. The function f_n is 1 on L_n, 0
outside (2^(-n-1), 4 - 2^(-n-1)) and linear between. Its support [2^(-n-1), 4 - 2^(-n-1)] is L_{n+1}, a compact
subset of U, so L_n < f_n < U, and f_{n+1} = 1 on the support of f_n. The figure draws f_1, ..., f_4 over the shaded
set U. Their integrals are 4 - 3 * 2^(-n-1), and they increase to m(U) = 4.

The program checks that f_n <= f_{n+1} on a grid, that f_{n+1} = 1 where f_n > 0, and the integrals by the midpoint
rule with cells of width 2^(-12) (to 1e-12).
"""

import numpy as np

from mhb.figlib import FULL, figure

NS = [1, 2, 3, 4]


def f(n, x):
    e = 2.0 ** -n
    return np.clip(np.minimum((x - e / 2) / (e / 2), (4 - e / 2 - x) / (e / 2)), 0, 1)


XM = (np.arange(4 * 2 ** 12) + 0.5) / 2 ** 12
for n in NS:
    assert abs(f(n, XM).sum() / 2 ** 12 - (4 - 3 * 2.0 ** (-n - 1))) < 1e-12
    assert np.all(f(n, XM) <= f(n + 1, XM))
    assert np.all(f(n + 1, XM)[f(n, XM) > 0] == 1)

ALT = ("An open interval U from 0 to 4 is shaded. Four functions in four colours equal 1 on most of it and fall "
       "to 0 near its ends. Each one is 1 wherever the one before it is positive, so they rise towards the "
       "indicator of U.")


@figure("n6-rmk-regular", size=(FULL, 1.5), aspect="auto", alt=ALT)
def regular(a):
    a.axes(-0.3, 4.3, 0, 1.15, xlabel="x", ylabel="", xticks=[0.5, 1, 2, 3, 4],
           xticklabels=[r"\tfrac12", "1", "2", "3", "4"], yticks=[1], over=0.12)
    a.region([(0, 0), (4, 0), (4, 1.15), (0, 1.15)], color="series1", k=0.9)
    a.label((2, 1.15), "U", pos="above", size="footnotesize")
    xs = np.linspace(-0.3, 4.3, 4601)
    for n in NS:
        a.path(list(zip(xs, f(n, xs))), color=f"series{n}", width=0.9)
    a.label((0.375, 0.5), "f_1", pos="right", size="footnotesize", gap=5)
