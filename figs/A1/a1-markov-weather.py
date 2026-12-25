"""A1, Chapter 9, fig:markov-weather. The weather chain of ex:mk-weather as a graph with probabilities.

P = [[0.7, 0.3, 0.3], [0.2, 0.6, 0.2], [0.1, 0.1, 0.5]] on the states sunny, cloudy, rainy. The arrow from state j
to state i carries p_ij, and the loop at j carries p_jj. The method: the program draws one arrow for each entry of
P, reads its label from P, and asserts that the columns of P add up to 1, so that the labels on the arrows leaving
each state add up to 1.
"""

import math

import numpy as np

from c9kit import bend

from mhb.figlib import figure, style

P = np.array([[0.7, 0.3, 0.3], [0.2, 0.6, 0.2], [0.1, 0.1, 0.5]])
assert np.allclose(P.sum(axis=0), 1) and (P >= 0).all()
NAMES = ["sunny", "cloudy", "rainy"]
POS = [np.array([0.0, 1.7]), np.array([-1.5, 0.0]), np.array([1.5, 0.0])]
RAD = 0.42
LOOP = [90, 180, 0]
ALT = ("Three circles labelled sunny, cloudy and rainy, joined by pairs of curved arrows in both directions, each "
       "with a probability: sunny to cloudy 0.2, sunny to rainy 0.1, cloudy to sunny 0.3, cloudy to rainy 0.1, rainy "
       "to sunny 0.3, rainy to cloudy 0.2. The loops have 0.7 at sunny, 0.6 at cloudy and 0.5 at rainy.")


@figure("a1-markov-weather", size=(3.4, 2.7), alt=ALT)
def markov_weather(c):
    for j, p in enumerate(POS):
        c.circle(tuple(p), RAD, color="ink", width=style.VECTOR)
        c.text(tuple(p), NAMES[j], pos="center", size="footnotesize")
    for j in range(3):
        for i in range(3):
            if i == j:
                continue
            pts, mid = bend(POS[j], POS[i], RAD + 0.03, RAD + 0.05, k=0.18)
            c.path(pts, color="muted", width=style.VECTOR, arrow="->")
            c.label(mid, f"{P[i, j]:.1f}", pos="center", size="footnotesize", halo=True)
    for j, a in enumerate(LOOP):
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        ctr = POS[j] + (RAD + 0.17) * u
        c.arc(tuple(ctr), 0.22, a - 140, a + 140, color="muted", width=style.VECTOR, arrow="->")
        c.label(tuple(POS[j] + (RAD + 0.36) * u), f"{P[j, j]:.1f}", pos=a, size="footnotesize")
