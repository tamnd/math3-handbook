"""N1, Chapter 15, fig:ps-opening. Partial sums of two geometric series and the functions they approach.

(a) The function 1/(1 - x) (black) and the partial sums s_2, s_5 and s_10 of the series 1 + x + x^2 + ... (series
colours). Inside (-1, 1) the partial sums close in on the function; at x = 1 the function has a vertical asymptote
(dashed). (b) The function 1/(1 + x^2) and the partial sums of 1 - x^2 + x^4 - ... of degree 4, 10 and 20. The
partial sums leave the function at |x| = 1 (dashed lines), although the function is smooth on the whole line. The
method: the program evaluates the partial sums as polynomials and checks the error formula x^(n+1)/(1 - x), the
small error inside and the large values outside.
"""

from mhb.figlib import FULL, figure, style


def geo(n, x):
    return sum(x ** k for k in range(n + 1))


def alt(deg, x):
    return sum((-1) ** k * x ** (2 * k) for k in range(deg // 2 + 1))


def f(x):
    return 1 / (1 - x)


def g(x):
    return 1 / (1 + x * x)


for x in (-0.9, -0.5, 0.3, 0.7):
    for n in (2, 5, 10):
        assert abs(f(x) - geo(n, x) - x ** (n + 1) / (1 - x)) < 1e-12
assert abs(geo(10, 0.5) - 2) < 1e-3
assert abs(alt(20, 0.5) - g(0.5)) < 1e-6 and abs(alt(20, 1.2)) > 5 and abs(alt(10, -1.15)) > 1

GEO = (2, 5, 10)
ALT_DEG = (4, 10, 20)
ALT = ("Two panels. On the left, the black graph of 1/(1 - x) rises steeply toward a dashed vertical line at x = 1, "
       "and three polynomial curves follow it on the interval from -1 to 1; to the left of -1 they swing up and down "
       "away from it. On the right, the black bell-shaped graph of 1/(1 + x^2) and three polynomial curves that agree "
       "with it between the dashed lines at -1 and 1 and turn sharply away outside them.")


@figure("n1-geometric-partial-sums", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.view(-1.9, 1.6, -1.2, 5.4)
    a.axes(-1.5, 1.5, -1, 5, xticks=[-1, 1], yticks=[1, 2, 3, 4], xticklabels=["", ""], origin=(-1.5, 0))
    a.label((-1, 0), "-1", pos="below right", size="footnotesize", gap=2.6)
    a.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    a.segment((1, -1), (1, 5), color="muted", width=style.CTRL, dash="dashed")
    for i, n in enumerate(GEO):
        a.function(lambda x, n=n: geo(n, x), -1.5, 1.5, ymax=6, color=f"series{i + 1}", width=style.VECTOR,
                   dash=style.SERIES_DASH[i])
    a.function(f, -1.5, 0.98, ymax=6, color="ink", width=style.CURVE)
    a.label((0.82, 5), "\\frac{1}{1 - x}", pos="left", size="footnotesize", gap=2)
    a.label((1.5, geo(2, 1.5)), "s_2", pos="right", color="series1", size="footnotesize", gap=2)
    a.label((-1.45, -0.95), "s_5", pos="right", color="series2", size="footnotesize", gap=3)
    a.label((-1.12, 3.2), "s_{10}", pos="right", color="series3", size="footnotesize", gap=3)
    a.caption = "$\\sum x^n$"
    b.view(-2.0, 1.7, -0.7, 1.6)
    b.axes(-1.6, 1.6, -0.6, 1.3, xticks=[-1, 1], yticks=[0.5, 1], xticklabels=["", ""], origin=(-1.6, 0))
    b.label((-1, 0), "-1", pos="below right", size="footnotesize", gap=2.6)
    b.label((1, 0), "1", pos="below left", size="footnotesize", gap=2.6)
    for x0 in (-1, 1):
        b.segment((x0, 0), (x0, 1.3), color="muted", width=style.CTRL, dash="dashed")
    for i, d in enumerate(ALT_DEG):
        b.function(lambda x, d=d: alt(d, x), -1.6, 1.6, ymax=3, color=f"series{i + 1}", width=style.VECTOR,
                   dash=style.SERIES_DASH[i])
    b.function(g, -1.6, 1.6, color="ink", width=style.CURVE)
    b.label((1.45, g(1.45)), "\\frac{1}{1 + x^2}", pos="above", size="footnotesize", gap=3)
    b.label((1.22, 1.5), "4", pos="right", color="series1", size="footnotesize", gap=2)
    b.label((1.1, -0.55), "10", pos="right", color="series2", size="footnotesize", gap=2)
    b.label((0.98, 1.5), "20", pos="left", color="series3", size="footnotesize", gap=2)
    b.caption = "$\\sum (-1)^n x^{2n}$"
