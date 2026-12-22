"""P4, Chapter 5, fig:ppp-earthquakes. The earthquakes of magnitude 7 or more from 1990 to 2019 as points in time.

Panel (a) draws a tick for each of the 457 earthquakes of examples/P4/data/earthquakes-m7.csv, in three rows of ten
years. Panel (b) draws the 30 yearly counts as bars, with the mean 457/30. The program checks the number of
earthquakes, the smallest count 7 in 2017 and the largest count 24 in 2010.
"""

from collections import Counter

from _ppp import bar, quakes
from mhb.figlib import FULL, figure

T, _ = quakes()
YEAR = Counter(int(t) for t in T)
assert len(T) == 457 and sorted(YEAR) == list(range(1990, 2020))
assert [y for y in YEAR if YEAR[y] == min(YEAR.values())] == [2017] and YEAR[2017] == 7
assert [y for y in YEAR if YEAR[y] == max(YEAR.values())] == [2010] and YEAR[2010] == 24
MEAN = 457 / 30

ALT = ("Two panels. (a) Three time lines of ten years each, from 1990 to 2019, with a tick for each of the 457 "
       "earthquakes. The ticks are spread irregularly, with some clusters and gaps. (b) Bars for the 30 yearly "
       "counts, between 7 in 2017 and 24 in 2010, with a dashed line at the mean 15.23.")


@figure("p4-ppp-earthquakes", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def earthquakes(a, b):
    a.view(-0.5, 10.5, -0.8, 3.0)
    for r in range(3):
        y, y0 = 2.2 - 1.15 * r, 1990 + 10 * r
        a.segment((0, y), (10, y), color="muted", width=0.5)
        for t in T:
            if y0 <= t < y0 + 10:
                a.segment((t - y0, y), (t - y0, y + 0.45), color="series1", width=0.4)
        for k in (0, 5, 10):
            a.segment((k, y), (k, y - 0.08), color="muted", width=0.5)
            a.text((k, y - 0.26), str(y0 + k), size="scriptsize")
    b.axes(1989, 2021, 0, 27, xlabel="", ylabel="", xticks=[1990, 2000, 2010, 2019], yticks=[0, 10, 20], over=0.6,
           origin=(1989, 0), zero="")
    for y in range(1990, 2020):
        bar(b, y - 0.4, y + 0.4, YEAR[y], "series1")
    b.segment((1989, MEAN), (2020, MEAN), color="series2", width=0.8, dash="dashed")
