"""D4, Chapter 6, fig:drch-turan. How far the general bound sits above the Kovari, Sos and Turan bound.

For H = K_(2,2) the theorem gives ex(n, H) < 4 n^(3/2), with h = a + b = 4 and r = 2. The Kovari, Sos and Turan
theorem gives ex(n, K_(2,2)) <= (1/2) n^(3/2) + n/2. For H = K_(3,3) the theorem gives 6 n^(5/3), and the Kovari, Sos
and Turan theorem gives (1/2) 2^(1/3) n^(5/3) + n. The method: the program plots the ratio of the two bounds
against log_10 n for n from 10 to 10^8, and checks that both ratios increase toward their limits 8 and
12 / 2^(1/3) = 9.524, and stay below them.
"""

from mhb.figlib import FULL, figure


def ratio2(n):
    return 4 * n ** 1.5 / (0.5 * n ** 1.5 + 0.5 * n)


def ratio3(n):
    return 6 * n ** (5 / 3) / (0.5 * 2 ** (1 / 3) * n ** (5 / 3) + n)


LIM2, LIM3 = 8.0, 12 / 2 ** (1 / 3)
XS = [1 + i / 40 for i in range(281)]
R2 = [ratio2(10 ** x) for x in XS]
R3 = [ratio3(10 ** x) for x in XS]
assert all(u < v for u, v in zip(R2, R2[1:])) and all(u < v for u, v in zip(R3, R3[1:]))
assert R2[-1] < LIM2 and R3[-1] < LIM3 and LIM2 - R2[-1] < 0.01 and LIM3 - R3[-1] < 0.01
assert abs(LIM3 - 9.524) < 1e-3 and abs(R2[0] - 6.08) < 0.01 and abs(R3[0] - 7.10) < 0.01

ALT = ("A plot of two rising curves against log base 10 of n, from 1 to 8, with the vertical axis from 0 to 10. "
       "The lower curve, for K_{2,2}, starts near 6.1 and rises toward a dashed line at 8. The upper curve, "
       "for K_{3,3}, starts near 7.1 and rises toward a dashed line at 9.52.")


@figure("d4-drch-turan", size=(FULL, 2.2), aspect="auto", alt=ALT)
def turan(c):
    c.axes(1, 8.3, 0, 10.5, xlabel=r"\log_{10} n", ylabel="", xticks=[1, 2, 3, 4, 5, 6, 7, 8],
           yticks=[0, 2, 4, 6, 8, 10], origin=(1, 0))
    c.curve([(1, LIM2), (8, LIM2)], color="muted", dash="dashed")
    c.curve([(1, LIM3), (8, LIM3)], color="muted", dash="dashed")
    c.curve(list(zip(XS, R2)), color="series1")
    c.curve(list(zip(XS, R3)), color="series2")
    c.label((6.5, ratio2(10 ** 6.5)), r"K_{2,2}", pos="below", size="footnotesize", color="series1")
    c.label((6.5, ratio3(10 ** 6.5)), r"K_{3,3}", pos="above", size="footnotesize", color="series2")
    c.label((8, LIM2), r"8", pos="right", size="footnotesize")
    c.label((8, LIM3), r"9.52", pos="right", size="footnotesize")
