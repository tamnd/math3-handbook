"""N13, Chapter 5, fig:hlp-square. The absolute value and the square function of a sum of three cosines on [-1, 1].

f(x) = cos 2 pi x + cos 8 pi x + cos 32 pi x on [-1, 1] and 0 elsewhere. The program finds the pieces with the fast Fourier transform
on the interval [-32, 32] with 2^17 samples, for -5 <= j <= 10, and checks that the norm of Sf in L^2 is 0.978 of the norm
of f and that Sf stays below 3.
"""

import numpy as np

from mhb.figlib import FULL, figure

n, L = 2 ** 17, 64.0


def eta(s):
    return np.where(s > 0, np.exp(-1 / np.where(s > 0, s, 1)), 0.0)


def phi(x):
    x = np.abs(x)
    return eta(2 - x) / (eta(2 - x) + eta(x - 1))


X = (np.arange(n) - n // 2) * L / n
F = np.where(np.abs(X) <= 1, np.cos(2 * np.pi * X) + np.cos(8 * np.pi * X) + np.cos(32 * np.pi * X), 0.0)
F[np.abs(np.abs(X) - 1) < 1e-12] /= 2
XI = np.fft.fftfreq(n, L / n)
C = np.fft.fft(F)
S = np.zeros(n)
for j in range(-5, 11):
    S += np.abs(np.fft.ifft(C * (phi(XI / 2.0 ** j) - phi(2 * XI / 2.0 ** j)))) ** 2
S = np.sqrt(S)
RATIO = np.sqrt(np.sum(S ** 2) / np.sum(F ** 2))
print("ratio", RATIO, "sup", S.max(), "at 0", S[n // 2])
assert abs(RATIO - 0.978) < 5e-4 and np.sqrt(0.5) < RATIO < 1
assert S.max() < 1.8 and S[np.abs(X) < 0.98].min() > 0.35 and abs(np.abs(F).max() - 3) < 1e-9

ALT = ("Two panels over [-1.5, 1.5] with heights up to 3. Left: many thin arches between -1 and 1, with the height 3 at -1, "
       "0 and 1, and 0 outside. Right: a curve with many thin waves between about 0.4 and 1.8 on [-1, 1] and "
       "small tails outside.")


@figure("n13-hlp-square", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def square(left, right):
    keep = np.nonzero(np.abs(X) <= 1.5)[0]
    for c, v, step, cap in ((left, np.abs(F), 2, r"$\vert f \vert$"), (right, S, 2, "$Sf$")):
        c.axes(-1.5, 1.5, 0, 3, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[1, 2, 3], origin=(-1.5, 0), zero="", over=0.08)
        c.path([(float(X[i]), float(v[i])) for i in keep[::step]], color="accent", width=0.8)
        c.caption = cap
