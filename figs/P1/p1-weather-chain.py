"""P1, Chapter 12, fig:weather-chain. The weather chain of ex:markov-weather and one path of it.

Panel (a): the states sunny, cloudy and rainy with the rows (0.7, 0.2, 0.1), (0.3, 0.4, 0.3) and (0.2, 0.3, 0.5) of P
on the arrows. Panel (b): 60 days of the chain from a sunny day 0, drawn with numpy's default generator and the seed
2026 by the rule of alg:markov-simulate: on a day in state i, draw U uniform on [0, 1) and go to the first state j
with U < P(i, 0) + ... + P(i, j). The program checks the counts the caption quotes: 28 sunny, 21 cloudy and 12 rainy
days among the 61 days 0 to 60, against 61 times the stationary law (21, 13, 12)/46, which is 27.8, 17.2 and 15.9.
"""

import numpy as np

from c12kit import chain

from mhb.figlib import FULL, figure, style

P = np.array([[0.7, 0.2, 0.1], [0.3, 0.4, 0.3], [0.2, 0.3, 0.5]])
PI = np.array([21, 13, 12]) / 46
assert np.allclose(PI @ P, PI)
DAYS = 60
RNG = np.random.default_rng(2026)
PATH = [0]
for _ in range(DAYS):
    u = RNG.random()
    PATH.append(int(np.searchsorted(np.cumsum(P[PATH[-1]]), u, side="right")))
COUNT = np.bincount(PATH, minlength=3)
assert list(COUNT) == [28, 21, 12], COUNT
NAMES = ["sunny", "cloudy", "rainy"]
ALT = ("Two panels. (a) Three circles, sunny, cloudy and rainy, joined by pairs of arrows with probabilities, and a "
       "loop at each circle. (b) A step line over 60 days that jumps between three levels named sunny, cloudy and "
       "rainy, and stays longest on the sunny level.")


@figure("p1-weather-chain", size=(FULL, 2.3), panels=2, share=False, aspect="auto", ratios=(1.2, 1.3), alt=ALT)
def weather(a, b):
    a.aspect = "equal"
    chain(a, P, [(0.0, 2.1), (-1.9, 0.0), (1.9, 0.0)], NAMES, [90, 180, 0], rad=0.52, k=0.22)
    a.caption = "the chain"
    lev = {0: 2, 1: 1, 2: 0}
    b.axes(0, DAYS, -0.5, 2.6, xlabel="n", ylabel="", xticks=[0, 20, 40, 60], yticks=[], origin=(0, -0.5),
           zero="", over=0.0)
    for s, y in lev.items():
        b.segment((0, y), (DAYS, y), color="light", width=style.GRID)
        b.text((-0.8, y), NAMES[s], pos="left", size="footnotesize")
    pts = []
    for n, s in enumerate(PATH):
        pts += [(n, lev[s]), (n + 1, lev[s])] if n < DAYS else [(n, lev[s])]
    b.path(pts, color="accent", width=style.VECTOR)
    b.caption = "60 days from a sunny day"
