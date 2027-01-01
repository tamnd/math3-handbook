"""C13, Chapter 5, fig:qmcd-error-decay. Errors for h_5(x) = prod_{j<=5} e^(x_j)/(e - 1), with integral 1, against n
on log scales. Monte Carlo: the exact root mean square error sigma/sqrt(n), sigma^2 = ((e + 1)/(2(e - 1)))^5 - 1.
Halton: |Q_n - 1| for the first n Halton points in the bases 2, 3, 5, 7, 11. Lattice: the standard error of ten
random shifts of the CBC rule for prime n, with alpha = 1 and gamma_j = 1/j^2; the shifts come from Go's PCG with
the seed (2026, 5), as in the program of examples/C13/qmc.
Checked: for n = 1021 the CBC vector is (1, 374, 428, 453, 240), and the ten shifts give the mean 0.9995929 and
the standard error 6.95e-4, as in Section 5.8; the least squares slopes of log error against log n are in
[-0.6, -0.4] for Monte Carlo and in [-1.25, -0.75] for Halton and for the lattice."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

M64 = (1 << 64) - 1
MUL = (2549297995355413924 << 64) | 4865540595714422341
INC = (6364136223846793005 << 64) | 1442695040888963407


class PCG:
    """The generator rand.NewPCG(a, b) of Go, with the output DXSM and Float64 = (low 53 bits)/2^53."""

    def __init__(self, a, b):
        self.s = (a << 64) | b

    def float64(self):
        self.s = (self.s * MUL + INC) & ((1 << 128) - 1)
        hi, lo = self.s >> 64, self.s & M64
        hi ^= hi >> 32
        hi = (hi * 0xda942042e4dd58b5) & M64
        hi ^= hi >> 48
        hi = (hi * (lo | 1)) & M64
        return (hi & ((1 << 53) - 1)) / 2.0 ** 53


D = 5
E = math.e
SIGMA = math.sqrt(((E + 1) / (2 * (E - 1))) ** D - 1)
GAMMA = [1 / (j + 1) ** 2 for j in range(D)]
BASES = [2, 3, 5, 7, 11]


def h(x):
    return np.prod(np.exp(x), axis=-1) / (E - 1) ** D


def radical_inverse(i, b):
    x, f = np.zeros(len(i)), 1.0 / b
    i = i.copy()
    while i.any():
        x += (i % b) * f
        i //= b
        f /= b
    return x


def cbc(n):
    """z_1 = 1, then each z_s in 1, ..., n - 1 minimizes the squared error; ties go to the smallest z_s. Since z_s
    and n - z_s give the same error, the search runs over z_s <= (n - 1)/2, as rounding could break the tie."""
    k = np.arange(n)
    om = 2 * math.pi ** 2 * ((k / n) ** 2 - k / n + 1 / 6)
    prod = np.ones(n)
    z = []
    for s in range(D):
        cands = np.arange(1, 2) if s == 0 else np.arange(1, (n - 1) // 2 + 1)
        best, arg = math.inf, 0
        for lo in range(0, len(cands), 256):
            c = cands[lo:lo + 256]
            e = (prod[None, :] * (1 + GAMMA[s] * om[(c[:, None] * k[None, :]) % n])).mean(axis=1) - 1
            j = int(np.argmin(e))
            if e[j] < best:
                best, arg = e[j], int(c[j])
        prod *= 1 + GAMMA[s] * om[(arg * k) % n]
        z.append(arg)
    return z


def shifted(n, z, q=10):
    r = PCG(2026, 5)
    base = (np.arange(n)[:, None] * np.array(z)[None, :] % n) / n
    est = []
    for _ in range(q):
        shift = np.array([r.float64() for _ in range(D)])
        y = base + shift
        y[y >= 1] -= 1
        est.append(h(y).mean())
    est = np.array(est)
    return est.mean(), est.std(ddof=1) / math.sqrt(q)


Z1021 = cbc(1021)
assert Z1021 == [1, 374, 428, 453, 240], Z1021
M1021, SE1021 = shifted(1021, Z1021)
assert abs(M1021 - 0.9995929) < 5e-8 and abs(SE1021 - 6.95e-4) < 5e-6, (M1021, SE1021)

PRIMES = [31, 61, 127, 251, 509, 1021, 2039, 4093]
LAT = [(n, shifted(n, cbc(n))[1]) for n in PRIMES]
HN = [2 ** k for k in range(5, 13)] + [3 * 2 ** k for k in range(4, 12)]
HN.sort()
IDX = np.arange(max(HN))
HPTS = np.stack([radical_inverse(IDX, b) for b in BASES], axis=1)
HV = np.cumsum(h(HPTS))
HAL = [(n, abs(HV[n - 1] / n - 1)) for n in HN]
MC = [(n, SIGMA / math.sqrt(n)) for n in (16, 8192)]


def slope(data):
    x = np.log10([a for a, _ in data])
    y = np.log10([b for _, b in data])
    return np.polyfit(x, y, 1)[0]


assert -1.25 <= slope(LAT) <= -0.75, slope(LAT)
assert -1.25 <= slope(HAL) <= -0.75, slope(HAL)
assert abs(slope(MC) + 0.5) < 1e-9

ALT = ("A log-log plot of the error against n, for n from 16 to 10 to the 4. A straight line of slope minus one half "
       "is the Monte Carlo error. The Halton errors are marked points that fall faster and zigzag, and the lattice "
       "standard errors are marked points that fall at a rate close to one over n, below the Monte Carlo line. "
       "Two dashed guide lines have slopes minus one half and minus one.")

L10 = math.log10


@figure("c13-qmcd-error-decay", size=(4.0, 2.9), aspect="auto", alt=ALT)
def draw(c):
    c.axes(1, 4, -4, 0, xlabel="n", ylabel=r"\text{error}", xticks=[1, 2, 3, 4],
           xticklabels=[f"10^{{{j}}}" for j in (1, 2, 3, 4)], yticks=range(-4, 1),
           yticklabels=[f"10^{{{j}}}" for j in range(-4, 1)], origin=(1, -4), over=0.15)
    xs = np.array([L10(16), 4.0])
    c.curve(np.c_[xs, L10(SIGMA) - xs / 2], color="series1")
    c.label((3.6, L10(SIGMA) - 1.8), r"\text{MC}", pos="above right", color="series1", size="footnotesize")
    hp = [(L10(n), L10(e)) for n, e in HAL]
    c.polyline(hp, color="series2", width=style.CTRL)
    for p in hp:
        c.point(p, color="series2", r=1.4)
    c.label(hp[2], r"\text{Halton}", pos="above right", color="series2", size="footnotesize")
    lp = [(L10(n), L10(e)) for n, e in LAT]
    c.polyline(lp, color="series3", width=style.CTRL)
    for p in lp:
        c.point(p, color="series3", r=1.4)
    c.label((3.1, -3.62), r"\text{lattice}", pos="below", color="series3", size="footnotesize")
    y0 = lp[0][1] + 0.5
    xs = np.array([L10(16), 3.8])
    c.curve(np.c_[xs, y0 + 0.5 * (xs[0] - xs)], color="muted", dash="dashed", width=style.CTRL)
    c.curve(np.c_[xs, y0 + 1.0 * (xs[0] - xs)], color="muted", dash="dashed", width=style.CTRL)


if __name__ == "__main__":
    print("lat", [(n, f"{e:.3e}") for n, e in LAT], slope(LAT))
    print("hal", [(n, f"{e:.3e}") for n, e in HAL], slope(HAL))
