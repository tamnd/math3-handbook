"""N10, Chapter 8, fig:symb-growth. The number W_n of allowed words of length n, on a logarithmic scale, for the
full shift on two symbols, the golden mean shift and the shift of the matrix B of fig:symb-graphs.

The counts are the sums of the entries of A^(n-1) (alg:symb-count), for n = 1, ..., 16. The dashed lines have the
slopes log lambda, with lambda = 2, the golden ratio 1.6180 and 1.4656, the Perron roots of the three matrices
(thm:symb-growth). The program checks the counts against a search of all words for n <= 10, that the golden mean
counts are the Fibonacci numbers F_(n+2), that W_(n+1)/W_n is within 10^-3 of lambda at n = 15, and that
log W_n / n is within 0.1 of log lambda at n = 16.
"""

import math

from n10symb import FULL2, GOLDEN, PHI, THREE, perron, search, words

from mhb.figlib import WIDE, figure, style

NS = range(1, 17)
CASES = [(FULL2, "accent", "2"), (GOLDEN, "ink", "\\varphi"), (THREE, "muted", "\\lambda_B")]
W = {}
for a, _, _ in CASES:
    lam = perron(a)
    w = [words(a, n) for n in NS]
    for n in range(1, 11):
        assert search(a, n)[0] == w[n - 1]
    assert abs(w[15] / w[14] - lam) < 1e-3
    assert abs(math.log(w[15]) / 16 - math.log(lam)) < 0.1
    W[id(a)] = (lam, w)
fib = [1, 1]
while len(fib) < 20:
    fib.append(fib[-1] + fib[-2])
assert W[id(GOLDEN)][1] == fib[2:18]
assert abs(W[id(GOLDEN)][0] - PHI) < 1e-9 and abs(W[id(THREE)][0] - 1.4655712) < 1e-6

ALT = ("Three rows of dots rising from left to right over n from 1 to 16, on a logarithmic vertical scale from 1 to "
       "100000, each row along a dashed straight line. The steepest row ends near 65536, the middle one near 2584 "
       "and the lowest near 900.")


@figure("n10-symb-growth", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def growth(c):
    c.view(-1.5, 19.5, -0.45, 5.75)
    c.axes(0, 17, 0, 5, xlabel="n", ylabel="W_n", xticks=[4, 8, 12, 16], yticks=[1, 2, 3, 4, 5],
           yticklabels=["10", "10^2", "10^3", "10^4", "10^5"], zero="1", over=0.5)
    for a, col, name in CASES:
        lam, w = W[id(a)]
        y16 = math.log10(w[15])
        c.path([(1, y16 - 15 * math.log10(lam)), (16, y16)], color=col, width=style.CTRL, dash="dashed")
        for n, x in zip(NS, w):
            c.point((n, math.log10(x)), color=col, r=1.4)
        c.label((16.3, y16), f"\\lambda = {name}", pos="right", size="scriptsize", color=col)
