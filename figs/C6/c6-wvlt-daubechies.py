"""C6, Chapter 7, fig:wvlt-daubechies. Scaling functions and wavelets for 2, 3 and 4 vanishing moments.

The taps come from the zeros of B_p(y) = sum C(p - 1 + k, k) y^k, with the zeros of the filter inside the unit disc.
The values of phi at the integers are the eigenvector of the matrix (sqrt 2 h[2i - j]) for 1, with the sum 1, and the
equation of refinement gives those on the grid of step 2^-7. The program checks the equations of the filter, and that
the sums of x^m psi(x) over the grid are 0 for m < p.
"""

from math import comb

import numpy as np

from mhb.figlib import FULL, figure

S = 7


def taps(p):
    r = np.array([1.0 + 0j])
    for y in np.roots([comb(p - 1 + k, k) for k in range(p)][::-1]):
        b = 1 - 2 * y
        z = b + np.sqrt(b * b - 1 + 0j)
        r = np.convolve(r, [-(z if abs(z) > 1 else 1 / z), 1])
    r = r.real / r.real.sum()
    for _ in range(p):
        r = np.convolve(r, [0.5, 0.5])
    return np.sqrt(2) * r


def functions(h):
    n = len(h)
    a = np.array([[np.sqrt(2) * h[2 * i - j] if 0 <= 2 * i - j < n else 0 for j in range(n)] for i in range(n)])
    values, vectors = np.linalg.eig(a)
    v = vectors[:, np.argmin(abs(values - 1))].real
    v = v / v.sum()
    for s in range(S):
        w = np.zeros(2 * len(v) - 1)
        for i, t in enumerate(h):
            part = np.sqrt(2) * t * v
            lo = i * 2 ** s
            w[lo:lo + len(v)] += part[:max(0, len(w) - lo)]
        v = w
    g = [(-1) ** i * h[1 - i] for i in range(2 - n, 2)]
    # psi(x) = sqrt 2 sum g[i] phi(2x - i) at x = k 2^-(S + 1), starting at x = 1 - n/2
    psi = np.zeros(2 ** S * (n - 1) * 2 + 1)
    for i, t in enumerate(g):
        lo = i * 2 ** S
        psi[lo:lo + len(v)] += np.sqrt(2) * t * v
    return v, psi


DATA = []
for p in (2, 3, 4):
    h = taps(p)
    for k in range(p):
        assert abs(np.dot(h[2 * k:], h[:len(h) - 2 * k]) - (k == 0)) < 1e-12
    phi, psi = functions(h)
    xs = np.arange(len(phi)) / 2 ** S
    xt = 1 - p + np.arange(len(psi)) / 2 ** (S + 1)
    assert xs[-1] == 2 * p - 1 and xt[-1] == p and abs(phi.sum() / 2 ** S - 1) < 1e-10
    assert all(abs((xt ** m * psi).sum() / 2 ** (S + 1)) < 1e-9 for m in range(p))
    assert abs((psi ** 2).sum() / 2 ** (S + 1) - 1) < 0.02
    DATA.append((p, xs, phi, xt, psi))

ALT = ("Two rows of three graphs. Top: the scaling functions on [0, 3], [0, 5] and [0, 7], each a high hump and then "
       "small waves. Bottom: the wavelets on [-1, 2], [-2, 3] and [-3, 4], with a deep and a high peak in the "
       "middle. The graphs on the left have many corners, and those on the right look smooth.")


@figure("c6-wvlt-daubechies", size=(FULL * 0.95, 3.2), panels=6, cols=3, share=False, aspect="auto", alt=ALT)
def six(*panels):
    for i, (p, xs, phi, xt, psi) in enumerate(DATA):
        c, d = panels[i], panels[i + 3]
        over = 0.06 * (2 * p - 1)
        c.axes(0, 2 * p - 1, -0.5, 1.5, xlabel="", ylabel="", xticks=[1, 2 * p - 1], yticks=[1], over=over)
        c.path(list(zip(xs, phi, strict=True)), color="accent", width=0.9)
        c.label((1.25 * p, 1.1), rf"\varphi, \; p = {p}", pos="center", size="footnotesize")
        d.axes(1 - p, p, -1.6, 2, xlabel="", ylabel="", xticks=[1 - p, p], yticks=[1],
               over=over, zero="", bare="y1")
        d.path(list(zip(xt, psi, strict=True))[::2], color="accent", width=0.9)
        d.label((0.68 * p, 1.4), rf"\psi, \; p = {p}", pos="center", size="footnotesize")
