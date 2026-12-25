"""N1, Chapter 14, fig:fs-moving-bump. Tents of area 1 that tend to 0 at each point.

g_n is 0 outside [0, 1/n], rises linearly from (0, 0) to its peak (1/(2n), 2n) and falls to (1/n, 0). Its area is
(1/2)(1/n)(2n) = 1. (a) g_1, g_2 and g_4. (b) The values g_n(0.3) for n = 1, ..., 10: they are 1.2, 3.2, 1.2 and
then 0, because 0.3 lies outside [0, 1/n] for n >= 4. The integrals stay at 1 (the dashed line). The program checks
the areas with the trapezoid rule and the values at 0.3.
"""

from mhb.figlib import FULL, figure, style


def g(n, x):
    if x <= 0 or x >= 1 / n:
        return 0.0
    return 4 * n * n * x if x <= 1 / (2 * n) else 4 * n - 4 * n * n * x


def area(n, m=20000):
    h = 1 / m
    return sum(g(n, i * h) for i in range(1, m)) * h


VALS = [g(n, 0.3) for n in range(1, 11)]
assert all(abs(area(n) - 1) < 1e-6 for n in (1, 2, 4, 8))
assert [round(v, 9) for v in VALS[:4]] == [1.2, 3.2, 1.2, 0.0] and all(v == 0 for v in VALS[3:])


@figure("n1-moving-bump", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt="Left: three triangles on the x-axis, each twice as high and half as wide as the one before, all starting at 0. Right: dots for the values of the triangles at x = 0.3 against n, which are 1.2, 3.2, 1.2 and then 0, under a dashed line at height 1 for the areas.")
def bump(a, b):
    a.axes(0, 1.1, 0, 8.6, xlabel="x", ylabel="", xticks=[0.25, 0.5, 1], yticks=[2, 4, 8],
           xticklabels=[r"\tfrac14", r"\tfrac12", "1"])
    for i, n in enumerate((1, 2, 4)):
        a.path([(0, 0), (1 / (2 * n), 2 * n), (1 / n, 0)], color="accent", width=style.CURVE, dash=style.SERIES_DASH[i])
        # g_2 has its name on the falling side, clear of the dashed line
        a.label((0.335, 2.5) if n == 2 else (1 / (2 * n), 2 * n), f"g_{n}", pos="right" if n == 4 else "above right")
    a.segment((0.3, 0), (0.3, 8.2), color="muted", width=style.CTRL, dash="dashed")
    a.label((0.3, 8.2), "x = 0.3", pos="right", size="footnotesize")
    a.caption = r"$g_1$, $g_2$, $g_4$: area 1 each"
    b.axes(0, 10.8, 0, 3.6, xlabel="n", ylabel="", xticks=[1, 2, 3, 4, 10], yticks=[1, 2, 3])
    b.segment((0.5, 1), (10.5, 1), color="muted", width=style.CTRL, dash="dashed")
    b.label((10.5, 1), r"\int_0^1 g_n = 1", pos="above left", size="footnotesize")
    for n, v in enumerate(VALS, start=1):
        b.point((n, v), color="accent")
    b.caption = r"$g_n(0.3) \to 0$"
