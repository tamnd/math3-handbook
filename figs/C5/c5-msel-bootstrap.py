"""C5, Chapter 6, fig:msel-bootstrap. The probability 1 - (1 - 1/n)^n that a given row appears in a bootstrap
sample of size n, which is also the expected fraction of distinct rows, against n from 1 to 1000 on a logarithmic
scale, with its limit 1 - 1/e. The program checks the values the text quotes: 1, 0.75, 0.672, 0.651, 0.634 and 0.632
for n = 1, 2, 5, 10, 100 and 1000, and 1 - 1/e = 0.632."""

import math

import numpy as np

from _msel import distinct
from mhb.figlib import WIDE, figure

NS = [1, 2, 5, 10, 100, 1000]
V = [distinct(n) for n in NS]
assert [round(v, 3) for v in V] == [1, 0.75, 0.672, 0.651, 0.634, 0.632]
LIM = 1 - math.exp(-1)
assert round(LIM, 3) == 0.632 and all(a > b > LIM for a, b in zip(V, V[1:]))
G = np.unique(np.round(10 ** np.linspace(0, 3, 400)).astype(int))

ALT = ("The fraction of distinct rows of a bootstrap sample against n from 1 to 1000 on a logarithmic scale. It falls "
       "from 1 at n = 1 to 0.75 at n = 2, 0.651 at n = 10 and 0.634 at n = 100, and approaches the dotted line at "
       "1 - 1/e = 0.632 from above.")


@figure("c5-msel-bootstrap", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def bootstrap(c):
    c.axes(0, 3.1, 0.6, 1.02, xlabel="n", ylabel="", xticks=[0, 1, 2, 3], xticklabels=["1", "10", "100", "1000"],
           yticks=[0.632, 0.7, 0.8, 0.9, 1.0], yticklabels=["0.632", "0.7", "0.8", "0.9", "1"], origin=(0, 0.6),
           zero="", over=0.03)
    c.path([(0, LIM), (3.05, LIM)], color="muted", width=0.6, dash="dotted")
    c.curve([(math.log10(n), distinct(n)) for n in G], color="series1", width=1.0)
    for n, v in zip(NS, V):
        c.point((math.log10(n), v), color="series1", r=1.5)
