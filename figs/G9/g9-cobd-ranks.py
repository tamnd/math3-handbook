"""G9, Chapter 8, fig:cobd-ranks. The dimension of the group N_n for n <= 12.

The dimension is the number of partitions of n into parts that are not of the form 2^j - 1. The program counts them in two ways, by a list of
the partitions and by the product of the series 1 / (1 - x^i).
"""

from mhb.figlib import FULL, figure

TOP = 12
PARTS = [i for i in range(1, TOP + 1) if (i & (i + 1)) != 0]
assert PARTS == [2, 4, 5, 6, 8, 9, 10, 11, 12]


def partitions(n, largest):
    if n == 0:
        return [()]
    return [(p, *rest) for p in PARTS if p <= min(n, largest) for rest in partitions(n - p, p)]


series = [1] + [0] * TOP
for i in PARTS:
    for n in range(i, TOP + 1):
        series[n] += series[n - i]
DIM = [len(partitions(n, n)) for n in range(TOP + 1)]
assert DIM == series == [1, 0, 1, 0, 2, 1, 3, 1, 5, 3, 8, 5, 12]

ALT = ("A bar chart with the numbers n from 0 to 12 on the horizontal axis. The heights of the bars are 1, 0, 1, 0, 2, 1, 3, 1, 5, 3, 8, 5 "
       "and 12. The bars for odd n have the second colour.")


@figure("g9-cobd-ranks", size=(FULL, 2.0), alt=ALT)
def ranks(a):
    u = 0.32                                     # the height of one unit
    for k in (4, 8, 12):
        a.segment((-0.6, k * u), (TOP + 0.6, k * u), color="light", width=0.4)
        a.label((-0.6, k * u), str(k), pos="left", gap=3)
    for n, d in enumerate(DIM):
        if d:
            c = "series2" if n % 2 else "series1"
            a.path([(n - 0.32, 0), (n + 0.32, 0), (n + 0.32, d * u), (n - 0.32, d * u)], color=c, width=0.6, closed=True, fill=f"{c}!45!white")
        a.label((n, d * u), str(d), pos="above", gap=2, halo=True)
        a.label((n, 0), str(n), pos="below", gap=4)
    a.segment((-0.6, 0), (TOP + 0.6, 0), color="ink", width=0.6)
    a.label((-0.6, 0), "0", pos="left", gap=3)
    a.label((TOP + 0.7, 0), "n", pos="right", gap=3)
