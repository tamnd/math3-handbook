"""N4, Chapter 4, fig:dep-local-global. Local errors that add up to the global error.

Euler's method for y' = y, y(0) = 1 with h = 0.5 gives y_k = 1.5^k at t_k = k/2. Through each point (t_k, y_k)
runs the exact solution y_k e^{t - t_k} (dashed). At t_{k+1} it differs from y_{k+1} by the local error
y_k (e^h - 1 - h) of the step, a short segment in the accent colour. The flow carries each local error to t = 2,
where it becomes the gap y_k e^{2 - t_k} - y_{k+1} e^{2 - t_{k+1}} between two neighbouring dashed curves. The four
gaps add up to the global error e^2 - 1.5^4 = 2.3266, and the program checks this, and that each carried gap is
the local error times e^{2 - t_{k+1}}.
"""

import math

from mhb.figlib import HALF, figure, style

H = 0.5
TK = [k * H for k in range(5)]
YK = [1.5 ** k for k in range(5)]
END = [y * math.exp(2 - t) for t, y in zip(TK, YK)]
GAPS = [END[k] - END[k + 1] for k in range(4)]
LOCAL = [YK[k] * (math.exp(H) - 1 - H) for k in range(4)]
for k in range(4):
    assert abs(GAPS[k] - LOCAL[k] * math.exp(2 - TK[k + 1])) < 1e-12
assert abs(sum(GAPS) - (math.e ** 2 - 1.5 ** 4)) < 1e-12 and round(math.e ** 2 - 1.5 ** 4, 4) == 2.3266

ALT = ("A solid exponential curve from (0, 1) to (2, 7.4). Below it the broken line of Euler's method joins five "
       "dots. From each of the three inner dots a dashed exponential curve runs to the time 2, so the dashed curves "
       "form a fan. Short coloured segments at the dots show the error of each step, and a brace at the time 2 marks "
       "the global error, the sum of the gaps of the fan.")
H_IN = 2.5


@figure("n4-dep-local-global", size=(HALF, H_IN), aspect="auto", alt=ALT)
def local_global(c):
    c.view(-0.25, 2.75, 0.3, 8.4)
    c.axes(0, 2.15, 0.5, 7.7, xlabel="t", ylabel="y", xticks=[0.5, 1, 1.5, 2], yticks=[1, 3, 5, 7],
           origin=(0, 0.5), zero="")
    n = 100
    for t0, y0 in zip(TK[1:], YK[1:]):
        c.path([(t0 + (2 - t0) * i / n, y0 * math.exp((2 - t0) * i / n)) for i in range(n + 1)], color="muted",
               width=style.CTRL, dash="dashed")
    c.curve([(2 * i / n, math.exp(2 * i / n)) for i in range(n + 1)], color="ink")
    c.path(list(zip(TK, YK)), color="ink", width=style.VECTOR)
    for k in range(4):
        c.segment((TK[k + 1], YK[k] * math.exp(H)), (TK[k + 1], YK[k + 1]), color="accent", width=style.CURVE)
    for p in zip(TK, YK):
        c.point(p, r=1.6)
    c.brace((2.06, math.e ** 2), (2.06, 1.5 ** 4), label=r"\text{global}", size="footnotesize")
