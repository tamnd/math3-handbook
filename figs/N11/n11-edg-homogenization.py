"""N11, Chapter 9, fig:edg-homogenization. -div(k(x/eps) grad u) = 1 for a checkerboard k of 1 and 9, on x_2 = 0.45.

Finite volumes with 1024 x 1024 cells and harmonic means at the faces. The preconditioner solves with a constant
coefficient in the basis of sines. The limit has the coefficient 3. The program checks the residual, the limit against
the sum of sines, and that the distance to the limit falls with eps.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 1024
MID = (np.arange(N) + 0.5) / N
SINE = np.sin(np.pi * np.outer(np.arange(1, N + 1), MID)) * math.sqrt(2 / N)
SINE[-1] /= math.sqrt(2)
LAM = 4 * np.sin(np.pi * np.arange(1, N + 1) / (2 * N)) ** 2
LAM = LAM[:, None] + LAM[None, :]


def poisson(f):
    return SINE.T @ ((SINE @ f @ SINE.T) / LAM) @ SINE


def solve(k):
    e = 2 * k[:, 1:] * k[:, :-1] / (k[:, 1:] + k[:, :-1])
    f = 2 * k[1:] * k[:-1] / (k[1:] + k[:-1])

    def balance(u):
        w = np.zeros_like(u)
        for side in ((slice(None), 0), (slice(None), -1), (0, slice(None)), (-1, slice(None))):
            w[side] += 2 * k[side] * u[side]
        d = e * (u[:, 1:] - u[:, :-1])
        w[:, 1:] += d
        w[:, :-1] -= d
        d = f * (u[1:] - u[:-1])
        w[1:] += d
        w[:-1] -= d
        return w

    rhs = np.full((N, N), 1 / N ** 2)
    u, r = np.zeros((N, N)), rhs.copy()
    z = poisson(r)
    q, rho = z.copy(), (r * z).sum()
    first = rho
    for _ in range(200):
        w = balance(q)
        a = rho / (q * w).sum()
        u += a * q
        r -= a * w
        z = poisson(r)
        old, rho = rho, (r * z).sum()
        if rho < 1e-22 * first:
            break
        q = z + rho / old * q
    assert abs(balance(u) - rhs).max() < 1e-3 / N ** 2, "residual"
    return u


def board(m):
    """The checkerboard with m squares in a row, 1 in the first one."""
    i = np.arange(N) * m // N
    return np.where((i[:, None] + i[None, :]) % 2 == 0, 1.0, 9.0)


def section(u):
    """The values on the line x_2 = 0.45, linear between two rows."""
    s = 0.45 * N - 0.5
    j = math.floor(s)
    return (1 - s + j) * u[j] + (s - j) * u[j + 1]


LIMIT = section(poisson(np.full((N, N), 1 / N ** 2)) / 3)
SERIES = sum(16 / (3 * math.pi ** 4) * math.sin(m * math.pi / 2) * math.sin(0.45 * n * math.pi)
             / (m * n * (m * m + n * n)) for m in range(1, 80, 2) for n in range(1, 80, 2))
assert abs((LIMIT[N // 2] + LIMIT[N // 2 - 1]) / 2 - SERIES) < 1e-5
COARSE, FINE = section(solve(board(8))), section(solve(board(32)))
GAPS = [float(abs(v - LIMIT).max() / LIMIT.max()) for v in (COARSE, FINE)]
assert GAPS[1] < 0.5 * GAPS[0], GAPS

ALT = ("Two panels with x_1 from 0 to 1 and a smooth thick arch of height 0.024. (a) A curve with eight steep and "
       "flat pieces follows the arch with visible steps. (b) A curve with 32 small steps lies close to the arch.")


@figure("n11-edg-homogenization", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    for c, v in ((one, COARSE), (two, FINE)):
        c.axes(0, 1, 0, 0.03, xlabel="x_1", ylabel="", xticks=[0.5, 1], yticks=[0.01, 0.02, 0.03], over=0.002)
        c.path([(0, 0)] + [(float(MID[i]), float(LIMIT[i])) for i in range(4, N, 8)] + [(1, 0)], color="accent",
               width=2)
        c.path([(0, 0)] + [(float(MID[i]), float(v[i])) for i in range(2, N, 4)] + [(1, 0)], color="ink", width=0.8)
