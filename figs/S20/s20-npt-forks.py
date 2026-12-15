"""S20, Chapter 1, fig:npt-forks (04-npt-many-rules.md).

Two rules that both start 1, 2, 4. Doubling, 2^(n-1), goes on 8, 16, 32. Adding 1, 2, 3, ..., (n^2 - n + 2)/2,
goes on 7, 11, 16. The dots agree for n = 1, 2, 3 and part after that.
"""
from mhb.figlib import FULL, figure

dbl = [(n, 2 ** (n - 1)) for n in range(1, 7)]
add = [(n, (n * n - n + 2) // 2) for n in range(1, 7)]
assert all((n * n - n + 2) % 2 == 0 for n in range(1, 7))
assert [v for _, v in dbl] == [1, 2, 4, 8, 16, 32]
assert [v for _, v in add] == [1, 2, 4, 7, 11, 16]
assert dbl[:3] == add[:3]


@figure("s20-npt-forks", size=(FULL * 0.62, 2.5), aspect="auto", alt="Axes with n from 1 to 6. The dots of two sequences share the first three points (1, 1), (2, 2) and (3, 4). After that the doubling sequence goes up to 8, 16 and 32, and the second sequence goes up more slowly to 7, 11 and 16.")
def forks(c):
    c.axes(0, 6.6, 0, 34, xlabel="n", ylabel="a_n", xticks=list(range(1, 7)), yticks=[10, 20, 30])
    c.polyline(dbl, color="series1", dash="dotted")
    c.polyline(add, color="series2", dash="dotted")
    c.points(dbl[3:], color="series1", r=2.4)
    c.points(add[3:], color="series2", r=2.4)
    c.points(dbl[:3], color="ink", r=2.4)
    c.label(dbl[-1], r"\text{double: } 8, 16, 32", pos="left", color="series1", size="footnotesize")
    c.label(add[-1], r"\text{add } 1, 2, 3, \dots\text{: } 7, 11, 16", pos="below right", color="series2", size="footnotesize")
