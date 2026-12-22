"""G7, Chapter 3, fig:mrat-square. The diagonal, the Segre map and the Veronese map of degree 2 in one square.

The program checks for vectors with n = 2 that both ways give the symmetric matrix (x_i x_j).
"""

import itertools

import numpy as np

from mhb.figlib import figure

INDEX = [(i, j) for i in range(3) for j in range(i, 3)]
for x in itertools.product(range(-2, 3), repeat=3):
    segre = np.outer(x, x)
    v = {ij: x[ij[0]] * x[ij[1]] for ij in INDEX}
    iota = np.array([[v[min(i, j), max(i, j)] for j in range(3)] for i in range(3)])
    assert np.array_equal(segre, iota)

ALT = ("A square of four spaces. Top left P^n, top right P^n x P^n, bottom left P^N, bottom right P^M. Arrows: delta along "
       "the top, nu_2 down the left side, sigma down the right side, iota along the bottom.")


@figure("g7-mrat-square", size=(2.9, 1.45), alt=ALT)
def square(c):
    w, h = 1.3, 0.55
    for p, name in (((-w, h), r"\mathbb{P}^n"), ((w, h), r"\mathbb{P}^n \times \mathbb{P}^n"),
                    ((-w, -h), r"\mathbb{P}^N"), ((w, -h), r"\mathbb{P}^M")):
        c.label(p, name, pos="center")
    c.arrow((-w + 0.22, h), (w - 0.56, h), color="ink")
    c.arrow((-w + 0.22, -h), (w - 0.27, -h), color="ink")
    c.arrow((-w, h - 0.22), (-w, -h + 0.22), color="accent")
    c.arrow((w, h - 0.22), (w, -h + 0.22), color="accent")
    c.label((-0.17, h), r"\delta", pos="above", size="footnotesize")
    c.label((0, -h), r"\iota", pos="below", size="footnotesize")
    c.label((-w, 0), r"\nu_2", pos="left", size="footnotesize")
    c.label((w, 0), r"\sigma", pos="right", size="footnotesize")
