"""N12, Chapter 11, fig:trid-images. The Dirichlet heat kernel of an interval by the method of images.

On I = (-1, 1) the eigenfunctions are sin(k pi (x + 1)/2) with eigenvalues (k pi/2)^2, so p_I(t, x, 0) is a sum over
odd k. The method of images writes the same kernel as sum_j (-1)^j K_t(x - 2j) with the free kernel
K_t(x) = exp(-x^2/(4t))/sqrt(4 pi t). (a) The kernel for t = 0.1 on [-3, 3] with the three Gaussians at 0 and +-2.
(b) sqrt(4 pi t) p_I(t, 0, 0) and the lower bound 1 - 2 exp(-1/t) of the lemma. The program checks that the two
formulas agree on I, that the image sum vanishes at +-1, and the lower bound.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = 0.1


def K(t, x):
    return np.exp(-np.asarray(x) ** 2 / (4 * t)) / math.sqrt(4 * math.pi * t)


def images(t, x, J=12):
    return sum((-1) ** abs(j) * K(t, np.asarray(x) - 2 * j) for j in range(-J, J + 1))


def eigen(t, x, kmax=400):
    k = np.arange(1, kmax + 1)
    lam = (k * math.pi / 2) ** 2
    phi0 = np.sin(k * math.pi / 2)
    return np.sum(np.exp(-t * lam)[:, None] * phi0[:, None] * np.sin(np.outer(k, np.asarray(x) + 1) * math.pi / 2),
                  axis=0)


def centre(t):
    return math.sqrt(4 * math.pi * t) * float(images(t, 0.0))


XS = np.linspace(-0.99, 0.99, 199)
for t in (0.02, 0.1, 0.5, 1.0):
    assert np.allclose(images(t, XS), eigen(t, XS), atol=1e-10)
    assert np.allclose(images(t, [-1.0, 1.0]), 0, atol=1e-12)
TS = np.linspace(0.02, 1.0, 99)
for t in TS:
    c = centre(t)
    assert 1 - 2 * math.exp(-1 / t) - 1e-12 <= c <= 1 + 1e-12
assert math.isclose(centre(1.0), sum((-1) ** abs(j) * math.exp(-j * j) for j in range(-20, 21)), rel_tol=1e-12)

ALT = ("Two panels. Left: on the line from -3 to 3, three dashed Gaussian bumps, an upward one at 0 and downward "
       "ones at 2 and -2, and a solid curve, the sum of all the images, which is zero at x = 1 and "
       "x = -1, marked by dotted vertical lines. Right: for t from 0.02 to 1, a solid curve that starts at 1 and falls "
       "to about 0.3, and a dashed curve just below it, the lower bound 1 - 2 exp(-1/t).")


@figure("n12-trid-images", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def images_fig(a, b):
    a.axes(-3.2, 3.7, -1, 1, xlabel="x", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[-0.5, 0, 0.5], over=0.1,
           origin=(-3.2, 0), bare=("x-1", "x1"))
    a.label((-1, 0), "-1", pos="above left", size="footnotesize", gap=4)
    a.label((1, 0), "1", pos="above right", size="footnotesize", gap=4)
    for j in (-1, 0, 1):
        a.function(lambda x, j=j: (-1) ** abs(j) * float(K(T, x - 2 * j)), -3.1, 3.1, n=300, color="series2",
                   dash="dashed", width=0.6)
    a.function(lambda x: float(images(T, x)), -3.1, 3.1, n=400, color="series1")
    for s in (-1, 1):
        a.segment((s, -0.95), (s, 0.95), color="muted", dash="dotted", width=0.5)
    b.axes(0, 1.05, 0, 1.1, xlabel="t", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[0.5, 1], over=0.05)
    b.curve([(t, centre(t)) for t in TS], color="series1")
    b.function(lambda t: 1 - 2 * math.exp(-1 / t), 0.02, 1.0, color="series2", dash="dashed", width=0.6)
    a.caption = r"$p_I(0.1, x, 0)$ and its images"
    b.caption = r"$(4\pi t)^{1/2} p_I(t, 0, 0)$"
