"""D12, Chapter 3, fig:dac-multiplication-history. The cost of the best known method to multiply integers, by year.

The plot shows the exponent e of the bound n^e for the methods of the chapter and its notes: the school method
(exponent 2), Karatsuba 1962 (log2 3, karatsuba1962), Toom's splitting into three parts 1963 (log3 5, knuth1997,
Section 4.3.3), and the methods of Schoenhage and Strassen 1971 (n log n log log n, schonhage1971) and of Harvey and
van der Hoeven 2021 (n log n, harvey2021), whose exponent is 1 with factors of logarithms that the labels give. The
method: the program checks the exponents log2 3 = 1.585 and log3 5 = 1.465 to three places, that splitting into k
parts with 2k - 1 products gives log_k (2k - 1) > 1 for k = 2, ..., 50 with the values falling toward 1, and that
the years increase.
"""

import math

from mhb.figlib import FULL, figure, style

STEPS = [
    (1955, 2.0, r"n^2"),
    (1962, math.log2(3), r"n^{\log_2 3}"),
    (1963, math.log(5, 3), r"n^{\log_3 5}"),
    (1971, 1.0, r"n \log n \log\log n"),
    (2021, 1.0, r"n \log n"),
]
assert round(STEPS[1][1], 3) == 1.585 and round(STEPS[2][1], 3) == 1.465
TOOM = [math.log(2 * k - 1, k) for k in range(2, 51)]
assert all(e > 1 for e in TOOM) and all(a > b for a, b in zip(TOOM, TOOM[1:]))
assert [y for y, _, _ in STEPS] == sorted(y for y, _, _ in STEPS)

ALT = ("A step plot of the exponent of the best known method for multiplying two numbers of n digits against the "
       "year, from 1955 to 2025. The exponent is 2 until 1962, falls to log2 3 = 1.585 with Karatsuba, then to "
       "log3 5 = 1.465 with Toom in 1963, and then toward 1 with more parts. In 1971 Schoenhage and Strassen reach "
       "n log n log log n, and in 2021 Harvey and van der Hoeven reach n log n; both are marked at the level 1.")


@figure("d12-dac-multiplication-history", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def history(c):
    c.axes(1955, 2025, 0.9, 2.05, xlabel=r"\text{year}", ylabel="", xticks=[1960, 1980, 2000, 2020],
           xticklabels=["1960", "1980", "2000", "2020"], yticks=[1, 1.25, 1.5, 1.75, 2],
           yticklabels=["1", "1.25", "1.5", "1.75", "2"], origin=(1955, 0.9), zero="", over=0.12)
    c.path([(1955, 2.0), (1962, 2.0), (1962, STEPS[1][1]), (1963, STEPS[1][1]), (1963, STEPS[2][1])],
           color="accent", width=style.VECTOR)
    xs = [1963 + 8 * k / 48 for k in range(49)]
    c.path([(x, e) for x, e in zip(xs, TOOM)], color="accent", width=style.CTRL, dash="dashed")
    c.path([(1971, 1.0), (2025, 1.0)], color="ink", width=style.VECTOR)
    for y, e, t in STEPS:
        c.point((y, e), color="accent" if e > 1 else "ink", r=1.9)
    c.label((1955, 2.0), r"\text{school } n^2", pos="above right", size="footnotesize", gap=2)
    c.label((1962, STEPS[1][1]), r"\text{Karatsuba } n^{\log_2 3}", pos="above right", size="footnotesize", gap=3)
    c.label((1963, STEPS[2][1]), r"\text{Toom } n^{\log_3 5}", pos="right", size="footnotesize", gap=5)
    c.label((1971, TOOM[-1]), r"n^{\log_k (2k-1)}", pos="right", size="footnotesize", color="accent", gap=4)
    c.label((1971, 1.0), r"n \log n \log\log n", pos="above right", size="footnotesize", gap=3)
    c.label((2021, 1.0), r"n \log n", pos="above", size="footnotesize", gap=3)
    c.label((1955, 2.2), r"\text{exponent of } n", pos="right", size="footnotesize", gap=3)
