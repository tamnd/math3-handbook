"""N7, Chapter 11, fig:gelf-algebras. Four commutative Banach algebras and their character spaces.

From left to right: C(K) for an interval K, with the character of the evaluation at a point s; l^1(Z) with the unit
circle, a character being the point w = phi(e_1) with |w| = 1; l^1(N) with the closed unit disc; the disc algebra
with the closed unit disc. The program checks that x -> sum x_n w^n is multiplicative for the convolution on random
finite sequences, for |w| = 1 and for |w| < 1.
"""

import cmath

import numpy as np

from mhb.figlib import FULL, figure

_rng = np.random.default_rng(11)
for _w in (cmath.exp(0.8j), 0.55 * cmath.exp(2.2j)):
    _x, _y = _rng.normal(size=6), _rng.normal(size=5)
    _ev = lambda c: sum(c[k] * _w ** k for k in range(len(c)))   # noqa: E731
    assert abs(_ev(np.convolve(_x, _y)) - _ev(_x) * _ev(_y)) < 1e-12

W2 = cmath.exp(0.8j)
W3 = 0.55 * cmath.exp(2.2j)
W4 = 0.6 * cmath.exp(-0.7j)

ALT = ("Four small panels. First: a closed interval drawn as a segment with a marked point s, captioned C(K). "
       "Second: the unit circle with a marked point w on it, captioned l^1(Z). Third: the closed unit disc, shaded, "
       "with a marked point w inside, captioned l^1(N). Fourth: the closed unit disc, shaded, with a marked point w "
       "inside, captioned the disc algebra.")


@figure("n7-gelf-algebras", size=(FULL, 1.5), panels=4, share=True, aspect="equal", alt=ALT)
def algebras(a, b, c, d):
    for cv in (a, b, c, d):
        cv.view(-1.25, 1.25, -1.25, 1.25)
    a.segment((-1, 0), (1, 0), color="series1", width=1.0)
    a.point((-1, 0), r=1.4, color="series1")
    a.point((1, 0), r=1.4, color="series1")
    a.point((0.3, 0), "s", pos="above", color="ink")
    a.caption = r"$C(K)$"
    b.circle((0, 0), 1, color="series1", width=1.0)
    b.point((W2.real, W2.imag), "w", pos="above right", color="ink")
    b.caption = r"$\ell^1(\mathbb{Z})$"
    for cv, w, cap in ((c, W3, r"$\ell^1(\mathbb{N})$"), (d, W4, r"$\mathcal{A}(\mathbb{D})$")):
        disc = [(np.cos(u), np.sin(u)) for u in np.linspace(0, 2 * np.pi, 145)[:-1]]
        cv.region(disc, color="series1")
        cv.circle((0, 0), 1, color="series1", width=1.0)
        cv.point((w.real, w.imag), "w", pos="above", color="ink")
        cv.caption = cap
