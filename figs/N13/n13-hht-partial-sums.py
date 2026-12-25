"""N13, Chapter 3, fig:hht-partial-sums. Partial sums of the Fourier series of |x|^(-1/2) on (-1/2, 1/2).

The coefficient c_k is 4 times the integral of cos(2 pi k u^2) over [0, 1/sqrt 2]. The program computes the distance
of S_N f and f in the norm with the exponent 3/2 for N = 1, 2, 4, ..., 64 with the substitution x = v^4/2, checks that
the distances decrease and that their ratios decrease to a number near 2^(-1/6), and that
c_0 = 2 sqrt 2.
"""

import numpy as np

from mhb.figlib import FULL, figure

n = 20000
u = (np.arange(n) + 0.5) / n * np.sqrt(0.5)
C = np.array([4 * np.sum(np.cos(2 * np.pi * k * u * u)) * np.sqrt(0.5) / n for k in range(65)])
assert abs(C[0] - 2 * np.sqrt(2)) < 1e-9
assert np.sum(C[1:] ** 2 * np.arange(1, 65) > 0.2) == 64          # c_k^2 is like 1/k, so f is not in L^2


def S(N, x):
    s = np.full_like(x, C[0])
    for k in range(1, N + 1):
        s += 2 * C[k] * np.cos(2 * np.pi * k * x)
    return s


v = (np.arange(n) + 0.5) / n
X = v ** 4 / 2


def dist(N):
    return float(2 * np.sum(np.abs(S(N, X) - X ** -0.5) ** 1.5 * 2 * v ** 3) / n) ** (2 / 3)


NS = [1, 2, 4, 8, 16, 32, 64]
D = [dist(N) for N in NS]
assert all(a > b for a, b in zip(D, D[1:]))
Q = [b / a for a, b in zip(D, D[1:])]
assert all(a > b > 2 ** (-1 / 6) for a, b in zip(Q, Q[1:])) and Q[-1] - 2 ** (-1 / 6) < 0.006

ALT = ("Two panels. Left: the curve |x|^(-1/2) with a pole at 0 over (-1/2, 1/2), and two partial sums that wave "
       "about it and have finite peaks at 0, a low one for N = 4 and a higher one for N = 16. Right: dots for the "
       "distance in the norm of L^(3/2) against N = 1, 2, 4, ..., 64 on a logarithmic scale; they decrease slowly "
       "and from N = 16 on lie on a dashed falling curve.")


@figure("n13-hht-partial-sums", size=(FULL * 0.95, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def partial_sums(left, right):
    top = 13
    left.axes(-0.5, 0.5, 0, 16, xlabel="x", ylabel="", xticks=[-0.5, 0, 0.5],
              xticklabels=[r"-\frac12", "0", r"\frac12"], yticks=[5, 10, 15], origin=(-0.5, 0), zero="", over=0.05)
    xs = np.linspace(-0.5, 0.5, 801)
    for sign in (-1, 1):
        ys = np.linspace(1 / top ** 2, 0.5, 800)
        left.path([(sign * y, y ** -0.5) for y in ys], color="ink", width=0.7)
    s4, s16 = S(4, xs), S(16, xs)
    left.path(list(zip(xs.tolist(), s4.tolist())), color="accent", width=1.1, dash="dashed")
    left.path(list(zip(xs.tolist(), s16.tolist())), color="accent", width=1.3)
    left.label((0.03, float(S(4, np.array([0.03]))[0])), "N = 4", pos="right", color="accent", size="scriptsize", gap=9)
    left.label((0.01, float(S(16, np.array([0.01]))[0])), "N = 16", pos="right", color="accent", size="scriptsize", gap=9)
    left.caption = "$S_N f$"
    m = max(D)
    hi = np.ceil(m * 5) / 5
    right.axes(0, 6, 0, hi, xlabel="N", ylabel="", xticks=list(range(7)), xticklabels=[str(N) for N in NS],
               over=0.35)
    right.path([(k, D[-1] * (64 / N) ** (1 / 6)) for k, N in enumerate(NS)], color="muted", width=0.6, dash="dashed")
    for k, d in enumerate(D):
        right.point((k, d), color="accent", r=1.8)
    right.caption = r"$\Vert S_N f - f \Vert_{3/2}$"
