"""N7, Chapter 3, fig:bop-dual-c0. The sequence a_k = (-1)^(k+1)/k^2 and the sign sequence x^(6).

The functional phi_a on c_0 has the norm ||a||_1 = pi^2/6. The sign sequence x^(6) is sgn(a_k) for k <= 6 and 0
after, so phi_a(x^(6)) = sum_{k <= 6} 1/k^2 = 1.4914 (to four places). The program checks this value, the norm, and
that phi_a(x^(n)) increases to pi^2/6 with the gap below 1/n.
"""

import math

from mhb.figlib import FULL, figure

K = 12


def a(k):
    return (-1) ** (k + 1) / k ** 2


def signs(n, k):
    return math.copysign(1.0, a(k)) if k <= n else 0.0


def phi(n):
    return sum(a(k) * signs(n, k) for k in range(1, n + 1))


assert abs(phi(6) - 1.4914) < 5e-5
NORM = math.pi ** 2 / 6
assert abs(sum(abs(a(k)) for k in range(1, 200001)) - NORM) < 1e-5
assert all(phi(n) < phi(n + 1) and NORM - phi(n) < 1 / n for n in range(1, 200))

ALT = ("Two bar charts over k = 1 to 12. Left, the sequence a: bars of height 1, -1/4, 1/9, -1/16 and so on, "
       "alternating in sign and shrinking fast. Right, the sequence x^(6): bars of height 1, -1, 1, -1, 1, -1 for "
       "k = 1 to 6, with the same signs as a, and nothing after k = 6.")


def bars(c, values, ylo, caption, yticks, labels):
    c.axes(0, K + 0.8, ylo, 1.15, xlabel="k", ylabel="", xticks=[1, 5, 10], yticks=yticks, yticklabels=labels,
           over=0.06)
    for k in range(1, K + 1):
        h = values(k)
        if h != 0:
            c.region([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, h), (k - 0.3, h)], color="accent", k=0.55,
                     edge="accent", width=0.5)
    c.caption = caption


@figure("n7-bop-dual-c0", size=(FULL, 1.8), panels=2, share=False, aspect="auto", alt=ALT)
def dual_c0(left, right):
    bars(left, a, -0.35, "$a_k = (-1)^{k+1}/k^2$", [-0.25, 1], [r"-\tfrac14", "1"])
    bars(right, lambda k: signs(6, k), -1.15, "$x^{(6)}$", [-1, 1], ["-1", "1"])
