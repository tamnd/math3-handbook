"""N10, Chapter 8, fig:symb-zeta. The numbers N_n of points with sigma^n(s) = s in the shift of the matrix B of
fig:symb-graphs, from a search of all words, beside the traces of B^n, for n = 1, ..., 12.

A periodic point of period n is a word of length n that the graph of B allows, together with the step from its
last symbol back to its first. The program counts these words among all 3^n words (alg:symb-count), checks that
the counts equal tr B^n (thm:symb-trace), that they satisfy N_n = N_(n-1) + N_(n-3), the recursion of the
characteristic polynomial t^3 - t^2 - 1, and that the coefficients of 1/(1 - t - t^3) are those of exp(sum N_n t^n
/ n) up to t^12 (thm:symb-zeta), in exact rational arithmetic. The dashed curve is lambda^n with lambda = 1.4656.
"""

from fractions import Fraction as Q

from n10symb import THREE, perron, search, trace

from mhb.figlib import WIDE, figure, style

NS = range(1, 13)
COUNT = [search(THREE, n)[1] for n in NS]
TR = [trace(THREE, n) for n in NS]
assert COUNT == TR
P = [3] + TR
assert all(P[n] == P[n - 1] + P[n - 3] for n in range(3, 13))
# exp(g) with g = sum N_n t^n / n: e_0 = 1 and m e_m = sum_{k=1}^m k g_k e_(m-k).
G = [Q(0)] + [Q(x, n) for n, x in zip(NS, TR)]
E = [Q(1)]
for m in NS:
    E.append(sum(k * G[k] * E[m - k] for k in range(1, m + 1)) / m)
Z = [1]
for m in NS:
    Z.append(Z[m - 1] + (Z[m - 3] if m >= 3 else 0))
assert E == [Q(z) for z in Z]
LAM = perron(THREE)

ALT = ("Twelve bars over n from 1 to 12, of heights 1, 1, 4, 5, 6, 10, 15, 21, 31, 46, 67, 98, with a hollow dot at "
       "the top of each bar, and a dashed curve rising like an exponential that passes close to the tops.")


@figure("n10-symb-zeta", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def zeta(c):
    c.view(-1.2, 14.2, -12, 112)
    c.axes(0, 13, 0, 100, xlabel="n", ylabel="N_n", xticks=[2, 4, 6, 8, 10, 12], yticks=[25, 50, 75, 100],
           over=0.6)
    for n, t in zip(NS, TR):
        c.region([(n - 0.3, 0), (n + 0.3, 0), (n + 0.3, t), (n - 0.3, t)], color="accent", k=0.6)
    for n, x in zip(NS, COUNT):
        c.point((n, x), color="ink", hollow=True, r=1.6)
    c.path([(0.6 + k / 20, LAM ** (0.6 + k / 20)) for k in range(229)], color="muted", width=style.CTRL,
           dash="dashed")
