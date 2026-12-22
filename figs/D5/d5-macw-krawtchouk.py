"""D5, Chapter 10, fig:macw-krawtchouk. The Krawtchouk polynomials K_1 to K_4 for n = 12 and q = 2, divided by K_k(0).

The program computes the values at the integers with the formula of the definition and with the coefficients of
(1 + z)^(12 - i) (1 - z)^i, and checks that both agree and that the orthogonality relation holds.
"""

from math import comb, factorial, prod

from mhb.figlib import FULL, figure

N = 12


def binom(x, j):
    return prod(x - i for i in range(j)) / factorial(j)


def kraw(k, x):
    return sum((-1) ** j * binom(x, j) * binom(N - x, k - j) for j in range(k + 1))


def coefficients(i):
    p = [1]
    for s in [1] * (N - i) + [-1] * i:
        p = [(p[k] if k < len(p) else 0) + s * (p[k - 1] if k else 0) for k in range(len(p) + 1)]
    return p


for i in range(N + 1):
    assert all(abs(kraw(k, i) - coefficients(i)[k]) < 1e-9 for k in range(5))
for k in range(1, 5):
    for m in range(1, 5):
        s = sum(comb(N, i) * kraw(k, i) * kraw(m, i) for i in range(N + 1))
        assert abs(s - (2**N * comb(N, k) if k == m else 0)) < 1e-6

ALT = ("Four curves over the integers 0 to 12, with points at the integers, all at height 1 for i = 0. For k = 1 it is a "
       "straight line to -1. For k = 2 it is a parabola with the lowest value -1/11 at 6 and height 1 at 12. For k = 3 the curve "
       "has three zeros and ends at -1. For k = 4 it has four zeros and ends at 1.")
assert abs(kraw(2, 6) / 66 + 1 / 11) < 1e-12 and [round(kraw(k, 12) / comb(12, k)) for k in range(1, 5)] == [-1, 1, -1, 1]


@figure("d5-macw-krawtchouk", size=(FULL, 2.7), aspect="auto", alt=ALT)
def krawtchouk(c):
    c.axes(0, 12, -1, 1, xlabel="i", ylabel=r"K_k(i)/K_k(0)", xticks=list(range(1, 13)), yticks=[-1, -0.5, 0.5, 1],
           yticklabels=["-1", "-0.5", "0.5", "1"], over=0.25, bare=[f"x{i}" for i in range(1, 13)])
    for i in range(0, 13, 2):
        c.label((i, -1.02), str(i), pos="below", size="footnotesize", color="muted")
    for k, col, dash in ((1, "series1", "solid"), (2, "series2", "dashed"), (3, "series3", "dash dot"), (4, "series4", "dotted")):
        top = comb(N, k)
        c.curve([(x / 20, kraw(k, x / 20) / top) for x in range(20 * N + 1)], color=col, width=0.9, dash=dash)
        for i in range(N + 1):
            c.point((i, kraw(k, i) / top), color=col, r=1.7)
    for (x, y), k, col in (((3.1, 0.55), 1, "series1"), ((9.0, 0.48), 2, "series2"), ((9.55, -0.36), 3, "series3"),
                           ((11.75, 0.33), 4, "series4")):
        c.label((x, y), f"k={k}", pos="right", size="footnotesize", color=col)
