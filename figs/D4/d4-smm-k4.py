"""D4, Chapter 3, fig:smm-k4. The probability that G(n, p) has a K_4, against c = p n^(2/3).

The method: for n = 50, 100 and 200 and for c = 0.5, 0.75, ..., 3, the program draws 200 graphs G(n, p) with
p = c n^(-2/3) from Python's random.Random(5), and plots the fraction that contain a K_4. The dashed curve is
1 - exp(-c^6 / 24), the limit that Chapter 4 states and Chapter 9 proves. The program checks that the fractions rise
from at most 0.05 at c = 0.5 to at least 0.95 at c = 3 for each n, and that each fraction is at most the first
moment bound C(n, 4) p^6 plus 0.05.
"""

import math
import random

from mhb.figlib import WIDE, figure

rng = random.Random(5)
CS = [0.5 + 0.25 * i for i in range(11)]
SAMPLES = 200


def gnp(n, p):
    adj = [0] * n
    for u in range(n):
        for v in range(u + 1, n):
            if rng.random() < p:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
    return adj


def has_k4(adj):
    for u in range(len(adj)):
        a = adj[u] >> (u + 1) << (u + 1)
        while a:
            v = (a & -a).bit_length() - 1
            a &= a - 1
            c = adj[u] & adj[v] >> (v + 1) << (v + 1)
            while c:
                w = (c & -c).bit_length() - 1
                c &= c - 1
                if c & adj[w]:
                    return True
    return False


CURVES = {}
for n in (50, 100, 200):
    pts = []
    for c in CS:
        p = c * n ** (-2 / 3)
        f = sum(has_k4(gnp(n, p)) for _ in range(SAMPLES)) / SAMPLES
        assert f <= math.comb(n, 4) * p ** 6 + 0.05
        pts.append((c, f))
    assert pts[0][1] <= 0.05 and pts[-1][1] >= 0.95
    CURVES[n] = pts
LIMIT = [(c, 1 - math.exp(-c ** 6 / 24)) for c in [0.5 + 2.5 * i / 100 for i in range(101)]]

ALT = ("A plot against c from 0.5 to 3 of the fraction of 200 random graphs G(n, p), p = c n^(-2/3), that contain "
       "a K_4, for n = 50, 100 and 200. The three rows of dots rise from 0 near c = 1 to 1 near c = 2.5, and they lie "
       "close together and close to a dashed curve 1 - exp(-c^6/24). A key at the top left names the three rows.")


@figure("d4-smm-k4", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def k4(cv):
    cv.axes(0, 3.1, 0, 1, xlabel="c", ylabel="", xticks=[1, 2, 3], yticks=[0.5, 1])
    cv.curve(LIMIT, color="muted", dash="dashed")
    for (n, pts), col, mark in zip(CURVES.items(), ("series1", "series2", "series3"), (False, True, False)):
        cv.polyline(pts, color=col, width=0.6)
        for q in pts:
            cv.point(q, color=col, hollow=mark, r=1.8)
        key = (0.3, 0.95 - 0.12 * (n // 100))
        cv.point(key, color=col, hollow=mark, r=1.8)
        cv.label(key, "n = %d" % n, pos="right", size="footnotesize", color=col)
