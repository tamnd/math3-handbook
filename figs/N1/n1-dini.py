"""N1, Chapter 14, fig:fs-dini. Increasing continuous functions with a continuous limit on [0, 1], and a counterexample.

(a) The polynomials p_0 = 0, p_{n+1}(x) = p_n(x) + (x - p_n(x)^2)/2 for n = 1, 2, 4 and 8, under the limit sqrt(x).
They increase with n at each point, so Dini's theorem makes the convergence uniform. The largest error on [0, 1] is
0.5, 0.2590, 0.1336 and 0.0681. (b) h_n(x) = n x/(1 + n^2 x^2) for n = 2, 5 and 20. They tend to 0 at each point, but
each has the peak value 1/2 at x = 1/n, so the convergence is not uniform; the h_n do not decrease with n. The program
checks the monotonicity, the errors and the peaks on a grid.
"""

from mhb.figlib import FULL, figure, style

GRID = [i / 4000 for i in range(4001)]


def p(n, x):
    v = 0.0
    for _ in range(n):
        v = v + (x - v * v) / 2
    return v


def h(n, x):
    return n * x / (1 + n * n * x * x)


for x in GRID:
    vals = [p(n, x) for n in range(0, 12)]
    assert all(u <= v + 1e-15 for u, v in zip(vals, vals[1:])) and vals[-1] <= x ** 0.5 + 1e-15
ERR = {n: max(x ** 0.5 - p(n, x) for x in GRID) for n in (1, 2, 4, 8)}
assert abs(ERR[1] - 0.5) < 1e-9 and abs(ERR[2] - 0.2590) < 1e-3 and abs(ERR[4] - 0.1336) < 1e-3
assert abs(ERR[8] - 0.0681) < 1e-3
for n in (2, 5, 20):
    assert abs(h(n, 1 / n) - 0.5) < 1e-15 and max(h(n, x) for x in GRID) <= 0.5 + 1e-15
assert h(5, 0.1) > h(2, 0.1) and h(5, 0.5) < h(2, 0.5)    # no monotone order in n


@figure("n1-dini", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt="Left: the square root curve on the interval from 0 to 1, with four polynomial curves below it that move up towards it. Right: three humps of height one half, which get narrower and move towards the y-axis.")
def dini(a, b):
    a.axes(0, 1.1, 0, 1.12, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1])
    a.function(lambda x: x ** 0.5, 0, 1, n=400, color="ink", width=style.VECTOR)
    for i, n in enumerate((1, 2, 4, 8)):
        a.function(lambda x, n=n: p(n, x), 0, 1, color="accent", dash=style.SERIES_DASH[(i + 1) % 5])
    a.label((0.25, 0.5), r"\sqrt{x}", pos="above left")
    a.label((1, p(1, 1)), "p_1", pos="right")
    a.label((1, p(2, 1)), "p_2", pos="right")
    a.caption = r"$p_n \uparrow \sqrt{x}$: uniform"
    b.axes(0, 1.1, 0, 0.62, xlabel="x", ylabel="", xticks=[0.05, 0.2, 0.5, 1], yticks=[0.5],
           xticklabels=[r"\tfrac1{20}", r"\tfrac15", r"\tfrac12", "1"], yticklabels=[r"\tfrac12"])
    for i, n in enumerate((2, 5, 20)):
        b.function(lambda x, n=n: h(n, x), 0, 1, n=400, color="accent", dash=style.SERIES_DASH[i])
        b.label((1 / n, 0.5), f"h_{{{n}}}", pos="above right" if n in (5, 20) else "above")
    b.caption = r"$h_n \to 0$, peaks $\tfrac12$: not uniform"
