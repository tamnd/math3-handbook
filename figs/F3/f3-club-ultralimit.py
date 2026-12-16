"""F3, Chapter 9, fig:club-ultralimit. A bounded sequence and its limit along an ultrafilter.

x_n = (-1)^n (1 + 1/(n + 1)) for n = 0, ..., 20. An ultrafilter that contains the even numbers sends the sequence to 1.
The band |x - 1| < 0.15 holds the even terms from n = 6 on, in colour.
"""

from mhb.figlib import FULL, figure

N = 20
EPS = 0.15
X = [(-1) ** n * (1 + 1 / (n + 1)) for n in range(N + 1)]
IN = [n for n in range(N + 1) if abs(X[n] - 1) < EPS]
assert IN == list(range(6, N + 1, 2))

ALT = ("A plot of x_n against n for n from 0 to 20. The even terms lie just above 1 and come down towards 1; the odd "
       "terms lie just below -1 and go up towards -1. A shaded band from 0.85 to 1.15 runs across the plot, with a "
       "dashed line at 1 labelled L = 1. The even terms from n = 6 on lie in the band and are in colour.")


@figure("f3-club-ultralimit", size=(FULL * 0.85, 2.4), alt=ALT)
def ultralimit(c):
    c.region([(0, 1 - EPS), (N + 0.5, 1 - EPS), (N + 0.5, 1 + EPS), (0, 1 + EPS)])
    c.axes(0, N + 0.5, -2.2, 2.2, xlabel="n", ylabel="x_n", xticks=[5, 10, 15], yticks=[-2, -1, 1, 2])
    c.segment((0, 1), (N + 0.5, 1), color="accent", dash="dashed", width=0.5)
    c.label((N + 0.5, 1), "L = 1", pos="right", color="accent", size="footnotesize")
    for n, x in enumerate(X):
        c.point((n, x), r=1.8 if n in IN else 1.3, color="accent" if n in IN else "ink")
