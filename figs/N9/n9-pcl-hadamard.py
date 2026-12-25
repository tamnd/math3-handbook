"""N9, Chapter 1, fig:pcl-hadamard. The sizes of the data and of the solution in Hadamard's example at y = 1.

The data have the size exp(-sqrt n), the solution has the size exp(-sqrt n) sinh(n)/n (eq:pcl-hadamard-size). The
picture shows the decimal logarithms. The program checks both sizes at n = 100: 4.54e-5 and 6.10e36.
"""

import math

from mhb.figlib import WIDE, figure


def data(n):
    return -math.sqrt(n) / math.log(10)


def solution(n):
    return (-math.sqrt(n) + n + math.log(-math.expm1(-2 * n) / (2 * n))) / math.log(10)


assert abs(10 ** data(100) / 4.54e-5 - 1) < 1e-3
assert abs(10 ** solution(100) / 6.10e36 - 1) < 1e-3
assert abs(10 ** solution(100) / (math.exp(-10) * math.sinh(100) / 100) - 1) < 1e-10

ALT = ("Logarithmic plot against n from 1 to 110. The size of the data falls slowly, to 4.5 times 10 to the minus 5 at "
       "n = 100. The size of the solution rises almost along a straight line, to 6.1 times 10 to the 36 at n = 100.")


@figure("n9-pcl-hadamard", size=(WIDE * 0.95, 2.2), aspect="auto", alt=ALT)
def hadamard(c):
    c.axes(0, 112, -9, 44, xlabel="n", ylabel="", xticks=[50, 100], yticks=[10, 20, 30, 40],
           yticklabels=["10^{10}", "10^{20}", "10^{30}", "10^{40}"], xticklabels=["", ""], over=4, zero="1")
    c.function(solution, 1, 112, n=300, color="series1")
    c.function(data, 1, 112, n=300, color="series2", dash="dashed")
    c.point((100, solution(100)), color="series1")
    c.point((100, data(100)), color="series2")
    c.label((100, solution(100)), r"6.1 \cdot 10^{36}", pos="left", color="series1", size="footnotesize", gap=6)
    c.label((100, data(100)), r"4.5 \cdot 10^{-5}", pos="below", color="series2", size="footnotesize", gap=4)
    c.label((50, 0), "50", pos="above", size="footnotesize", gap=3)
    c.label((100, 0), "100", pos="above", size="footnotesize", gap=3)
    c.text((46, solution(46)), "solution", pos="above left", color="series1", size="footnotesize", gap=3)
    c.text((30, data(30)), "data", pos="below", color="series2", size="footnotesize", gap=4)
