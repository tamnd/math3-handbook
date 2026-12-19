"""C3, Chapter 6, fig:ept-random-perturbations. Two matrices of order 5 with the eigenvalues 1, 2, 3, 4, 5: the
diagonal matrix D, which is normal, and the upper triangular T with this diagonal and every entry above it equal
to 5. For 100 complex matrices E, read from the stream lcg(5000, 2) 25 real parts and 25 imaginary parts
at a time, scaled to ||E||_2 = 10^{-3}, the program draws the eigenvalues of D + E and of T + E. It checks that no eigenvalue of D + E moves by more than 10^{-3}, that the condition numbers of the eigenvalues of T are 16,
77, 178, 196 and 80, and that the eigenvalues of T + E move by up to 0.105, below the first-order estimate
196 * 10^{-3}."""

import numpy as np

from _arn import lcg
from _ept import eig_condition
from mhb.figlib import WIDE, figure

LAM = np.arange(1.0, 6.0)
D = np.diag(LAM)
T = D + 5 * np.triu(np.ones((5, 5)), 1)
ES = []
for re, im in lcg(5000, 2).reshape(100, 2, 5, 5):
    E = re + 1j * im
    ES.append(E * 1e-3 / np.linalg.norm(E, 2))
MD = np.concatenate([np.linalg.eigvals(D + E) for E in ES])
MT = np.concatenate([np.linalg.eigvals(T + E) for E in ES])


def move(mu):
    return max(np.min(np.abs(m - LAM)) for m in mu)


assert move(MD) <= 1e-3
_, KAP = eig_condition(T)
assert np.all(np.abs(KAP - [15.8, 76.7, 177.8, 195.9, 79.8]) < 0.1)
assert 0.104 < move(MT) < 0.106 < KAP.max() * 1e-3

ALT = ("Two panels with the same axes, the real axis from 0.5 to 5.5 and the imaginary axis from -0.12 to 0.12. "
       "(a) For the diagonal matrix, 500 grey dots sit on top of the five black dots at 1, 2, 3, 4 and 5 and "
       "cannot be told apart from them. (b) For the triangular matrix, the grey dots form clouds about the black "
       "dots, small at 1, wide at 3 and 4, where they reach 0.105 from the eigenvalue.")


def panel(c, mu, title):
    c.axes(0.5, 5.6, -0.12, 0.12, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[1, 2, 3, 4, 5],
           yticks=[-0.1, 0, 0.1], origin=(0.5, -0.12), zero="", grid=False, over=0.15)
    for z in mu:
        c.point((z.real, z.imag), r=0.45, color="muted")
    for lam in LAM:
        c.point((lam, 0), r=1.1, color="ink")
    c.text((0.6, 0.1), title, pos="right", size="footnotesize")


@figure("c3-ept-random-perturbations", size=(WIDE, 3.0), panels=2, cols=1, aspect="auto", alt=ALT)
def random_perturbations(a, b):
    panel(a, MD, "normal")
    panel(b, MT, "triangular")
