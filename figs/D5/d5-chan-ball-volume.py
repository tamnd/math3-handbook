"""D5, Chapter 1, fig:chan-ball-volume. The exponent of a binary Hamming ball against the entropy function.

For n = 20, 100 and 1000 the program computes f_n(x) = log_2 V_2(n, floor(xn)) / n with exact integers
(V_2(n, r) = sum_{i <= r} C(n, i), thm:chan-ball-volume) at 501 values of x in [0, 1/2], and draws each as a curve;
the curves are steps because the radius changes only when xn passes an integer. The top curve is h(x). The program
checks the two bounds of thm:chan-ball-entropy, h(x) - log_2(n + 1)/n <= f_n(x) <= h(x), at every sample with
floor(xn) = xn, the upper bound at every sample, and the values at x = 0.1 that Section 1.5 gives.
"""

from math import comb, floor, log2

from mhb.figlib import FULL, figure

NS = (20, 100, 1000)
XS = [k / 1000 for k in range(501)]


def h(x):
    return 0.0 if x in (0, 1) else -x * log2(x) - (1 - x) * log2(1 - x)


def f(n, x):
    r = floor(x * n + 1e-9)
    return log2(sum(comb(n, i) for i in range(r + 1))) / n


CURVES = {n: [(x, f(n, x)) for x in XS] for n in NS}
for n in NS:
    for x, v in CURVES[n]:
        r = floor(x * n + 1e-9)
        assert v <= h(r / n) + 1e-12 and v <= h(x) + 1e-12
        if abs(r - x * n) < 1e-9:
            assert v >= h(x) - log2(n + 1) / n - 1e-12
assert sum(comb(100, i) for i in range(11)) == 19415908147836
assert round(f(100, 0.1), 4) == 0.4414 and round(f(1000, 0.1), 4) == 0.4646 and round(h(0.1), 4) == 0.469

ALT = ("A plot against x from 0 to 0.5, with the vertical axis from 0 to 1. A smooth rising curve h(x) goes from 0 "
       "to 1 at x = 0.5. Three step curves, for n = 20, 100 and 1000, lie below it; the larger n is, the closer the "
       "steps come to the smooth curve. A legend at the lower right names the three step curves, and the smooth curve is dark.")


@figure("d5-chan-ball-volume", size=(FULL, 2.4), aspect="auto", alt=ALT)
def ball_volume(c):
    c.axes(0, 0.52, 0, 1.05, xlabel="x", ylabel="", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
           xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"], yticks=[0, 0.25, 0.5, 0.75, 1],
           yticklabels=["0", "0.25", "0.5", "0.75", "1"], over=0.04)
    c.curve([(x, h(x)) for x in XS], color="ink", width=1.6)
    for k, n in enumerate(NS):
        col = f"series{k + 1}"
        c.curve(CURVES[n], color=col, width=0.8)
        y = 0.36 - 0.11 * k
        c.segment((0.36, y), (0.40, y), color=col, width=0.8)
        c.label((0.41, y), f"n = {n}", pos="right", size="scriptsize", color=col)
    c.label((0.12, h(0.12)), "h(x)", pos="above left", size="footnotesize")
