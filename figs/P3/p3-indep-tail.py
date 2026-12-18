"""P3, Chapter 3, fig:indep-tail. Two sequences that differ in their first k places and agree after.

(a) Two sequences of tosses (Python's random with seed 3), drawn as rows of squares for the first 40 places; the
second row has the first k = 8 tosses changed (each one flipped) and is equal to the first after place 8. (b) The
running frequency of heads of both sequences for n up to 2000. The two curves differ by at most 8/n, so they meet,
and the event "the frequency tends to 1/2" holds for both or for neither: it is a tail event. The program checks the
bound 8/n and that the two rows agree after place 8.
"""

import random

from mhb.figlib import FULL, figure

K, NMAX, SHOW = 8, 2000, 40
rng = random.Random(3)
xs = [rng.random() < 0.5 for _ in range(NMAX)]
ys = [not x for x in xs[:K]] + xs[K:]
assert ys[K:] == xs[K:]
fx, fy, sx, sy = [], [], 0, 0
for n in range(1, NMAX + 1):
    sx += xs[n - 1]
    sy += ys[n - 1]
    fx.append(sx / n)
    fy.append(sy / n)
    assert abs(sx - sy) / n <= K / n + 1e-12

ALT = ("Two panels. (a) Two rows of 40 squares, filled for heads; the first eight squares of the rows differ and "
       "are framed, the other 32 agree. (b) Two running frequencies of heads against n up to 2000: they start far "
       "apart and merge into one curve near the dashed level 1/2.")


@figure("p3-indep-tail", size=(FULL, 2.0), panels=2, share=False, aspect="auto", ratios=(1.15, 1), alt=ALT)
def tail(a, b):
    for row, seq, col in ((1.3, xs, "series1"), (0, ys, "series2")):
        for i in range(SHOW):
            a.polygon([(i, row), (i + 0.8, row), (i + 0.8, row + 0.8), (i, row + 0.8)],
                      fill=col if seq[i] else None, color="muted", width=0.4)
    a.polygon([(-0.25, -0.25), (K - 0.05, -0.25), (K - 0.05, 2.35), (-0.25, 2.35)], color="ink", width=0.9)
    a.text((K / 2, 2.75), f"first ${K}$ places changed", size="footnotesize")
    a.text((K + (SHOW - K) / 2, 2.75), "equal after", size="footnotesize")
    a.caption = r"two sequences, the first $40$ places"
    b.axes(0, NMAX * 1.05, 0, 1, xlabel="n", ylabel="", xticks=[500, 1000, 1500, 2000], yticks=[0.5, 1],
           origin=(0, 0), over=0.06)
    b.helper((0, 0.5), (NMAX, 0.5))
    b.curve([(n + 1, f) for n, f in enumerate(fx)], color="series1", width=0.7)
    b.curve([(n + 1, f) for n, f in enumerate(fy)], color="series2", width=0.7)
    b.caption = r"the frequency of heads up to $n$"
