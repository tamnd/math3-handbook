"""P3, Chapter 2, fig:pexp-opening. The spikes X_n = n 1{U < 1/n}: they tend to 0 and keep the mean 1.

(a) The functions X_n on the sample space (0, 1) for n = 2, 4, 8: each is a block of height n over (0, 1/n), so each
has the area 1. (b) A simulation on one probability space: 4000 uniform numbers U_i (Python's random with seed 1)
and, for n = 1, ..., 400, the fraction of the i with X_n(U_i) > 0 (it falls like 1/n) and the sample mean of
X_n(U_i) (it stays near 1 but jumps, since a few large values carry it). The program checks that the fraction is
1/n within five standard errors at n = 10, 100 and 400, and that the sample means are within 0.5 of 1 for n <= 100.
"""

import random

from mhb.figlib import FULL, figure, tint

M, NMAX = 4000, 400
rng = random.Random(1)
us = [rng.random() for _ in range(M)]
frac, mean = [], []
for n in range(1, NMAX + 1):
    hits = sum(u < 1 / n for u in us)
    frac.append(hits / M)
    mean.append(n * hits / M)
for n in (10, 100, 400):
    p = 1 / n
    assert abs(frac[n - 1] - p) < 5 * (p * (1 - p) / M) ** 0.5
assert all(abs(m - 1) < 0.5 for m in mean[:100])

ALT = ("Two panels. (a) Three nested blocks on the unit interval: height 2 over (0, 1/2), height 4 over (0, 1/4) "
       "and height 8 over (0, 1/8), each of area 1. (b) Against n from 1 to 400, a falling curve, the fraction of "
       "simulated points where X_n is not zero, and a jagged curve near the dashed level 1, the sample mean.")


@figure("p3-pexp-opening", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 1, 0, 8.5, xlabel="u", ylabel="", xticks=[0.125, 0.25, 0.5, 1],
           xticklabels=[r"\tfrac18", r"\tfrac14", r"\tfrac12", "1"], yticks=[2, 4, 8], origin=(0, 0), over=0.08)
    for n, k in ((2, 0.85), (4, 0.7), (8, 0.55)):
        w = 1 / n
        a.path([(0, n), (w, n), (w, 0)], color="accent", width=0.8)
        a.region([(0, 0), (w, 0), (w, n), (0, n)], color="accent", k=k)
        a.label((w, n), f"X_{n}", pos="right", size="footnotesize")
    a.caption = r"$X_n$ on $(0, 1)$, area $1$"
    b.axes(0, NMAX, 0, 1.6, xlabel="n", ylabel="", xticks=[100, 200, 300, 400], yticks=[0.5, 1, 1.5],
           origin=(0, 0), over=0.06)
    b.helper((0, 1), (NMAX, 1))
    b.curve([(n + 1, m) for n, m in enumerate(mean)], color="accent", width=0.6)
    b.curve([(n + 1, f) for n, f in enumerate(frac)], color="ink", width=0.9)
    b.text((250, 1.42), "sample mean of $X_n$", size="footnotesize", color="accent")
    b.text((250, 0.22), "fraction with $X_n > 0$", size="footnotesize")
    b.caption = r"$4000$ points, seed $1$"
