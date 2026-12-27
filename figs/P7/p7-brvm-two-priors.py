"""P7, Chapter 11, fig:brvm-two-priors. The laws Beta(1 + k, 1 + n - k) and Beta(20 + k, 5 + n - k) for k = 0.3 n heads in
n = 0, 10 and 100 tosses. The program checks the posterior means of the example.
"""

import math

from mhb.figlib import FULL, figure


def beta(a, b):
    c = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
    return lambda x: math.exp(c + (a - 1) * math.log(x) + (b - 1) * math.log1p(-x))


def laws(n):
    k = 0.3 * n
    return beta(1 + k, 1 + n - k), beta(20 + k, 5 + n - k)


for n, want in ((10, (0.333, 0.657)), (100, (0.304, 0.400))):
    for f, m in zip(laws(n), want):
        xs = [(i + 0.5) / 20000 for i in range(20000)]
        assert abs(sum(map(f, xs)) / 20000 - 1) < 1e-6 and abs(sum(x * f(x) for x in xs) / 20000 - m) < 5e-4

ALT = ("(a) A flat solid line at the height 1 and a dashed bell curve near 0.8. (b) After ten tosses the solid curve has its top at 0.3 "
       "and the dashed one its top near 0.67. (c) After 100 tosses the two curves have the same width and the tops 0.3 and 0.4. A dotted vertical "
       "line stands at 0.3 in each panel.")


@figure("p7-brvm-two-priors", size=(FULL, 1.8), panels=3, share=False, aspect="auto", alt=ALT)
def two_priors(a, b, c):
    for p, n, yt in ((a, 0, [1, 5, 10]), (b, 10, [5, 10]), (c, 100, [5, 10])):
        p.axes(0, 1, 0, 10.7, xlabel="\\theta", ylabel="", xticks=[0.3, 1], yticks=yt, over=0.08, zero="0")
        p.segment((0.3, 0), (0.3, 10), color="muted", width=0.9, dash="dotted")
        f, g = laws(n)
        xs = [0.002 + 0.996 * i / 160 for i in range(161)]
        p.curve([(x, f(x)) for x in xs])
        p.curve([(x, g(x)) for x in xs], color="ink", dash="dashed", width=0.9)
        p.caption = f"$n = {n}$"
