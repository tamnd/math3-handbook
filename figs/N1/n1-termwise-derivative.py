"""N1, Chapter 15, fig:ps-termwise. Term by term differentiation of the geometric series.

(a) f(x) = 1/(1 - x) (black) and its partial sums s_4 and s_8 on [-1, 0.8]. (b) f'(x) = 1/(1 - x)^2 and the
derivatives s_4' and s_8', which are the partial sums 1 + 2x + ... + n x^(n-1) of the derived series. Both
families converge on (-1, 1), the derivatives more slowly near the ends. The method: the program forms s_n' from
the coefficients n c_n and checks it against a difference quotient of s_n and against the error formula of
1/(1 - x)^2.
"""

from mhb.figlib import FULL, figure, style

NS = (4, 8)


def s(n, x):
    return sum(x ** k for k in range(n + 1))


def ds(n, x):
    return sum(k * x ** (k - 1) for k in range(1, n + 1))


for x in (-0.7, 0.1, 0.6):
    for n in NS:
        h = 1e-6
        assert abs((s(n, x + h) - s(n, x - h)) / (2 * h) - ds(n, x)) < 1e-6
assert abs(ds(40, 0.5) - 4) < 1e-6 and abs(ds(8, 0.8) - 25) > 5

ALT = ("Two panels. On the left, the black graph of 1/(1 - x) on the interval from -1 to 0.8 and two polynomial "
       "curves that follow it closely near 0 and fall below it toward 0.8. On the right, the black graph of 1/(1 - "
       "x)^2, which rises faster, and the two derivative polynomials, which fall further below it near 0.8 and also "
       "fall below it near -1.")


@figure("n1-termwise-derivative", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def termwise(a, b):
    a.axes(-1, 0.85, 0, 5.2, xticks=[-1, -0.5, 0.5], yticks=[1, 2, 3, 4, 5], yticklabels=["", "2", "3", "4", "5"])
    a.label((0, 1), "1", pos="above left", size="footnotesize", gap=2.6)
    for i, n in enumerate(NS):
        a.function(lambda x, n=n: s(n, x), -1, 0.8, color=f"series{i + 1}", width=style.VECTOR,
                   dash=style.SERIES_DASH[i])
        a.label((0.8, s(n, 0.8)), f"s_{n}", pos="right", color=f"series{i + 1}", size="footnotesize", gap=2)
    a.function(lambda x: 1 / (1 - x), -1, 0.8, color="ink", width=style.CURVE)
    a.label((0.8, 5), "f", pos="right", size="footnotesize", gap=2)
    a.caption = "$f(x) = 1/(1 - x)$"
    b.axes(-1, 0.85, -7, 26, xticks=[-1, -0.5, 0, 0.5], yticks=[-5, 5, 10, 15, 20], origin=(0, -7))
    b.segment((-1, 0), (0.85, 0), color="muted", width=style.CTRL, dash="dashed")
    for i, n in enumerate(NS):
        b.function(lambda x, n=n: ds(n, x), -1, 0.8, color=f"series{i + 1}", width=style.VECTOR,
                   dash=style.SERIES_DASH[i])
        b.label((0.8, ds(n, 0.8)), f"s_{n}'", pos="right", color=f"series{i + 1}", size="footnotesize", gap=2)
    b.function(lambda x: 1 / (1 - x) ** 2, -1, 0.8, color="ink", width=style.CURVE)
    b.label((0.8, 25), "f'", pos="right", size="footnotesize", gap=2)
    b.caption = "$f'(x) = 1/(1 - x)^2$"
