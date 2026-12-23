"""N20, Chapter 4, fig:rcfb-dense. Sixty segments of a dense set of finite length, and a small square enlarged.

The centers are the first 60 rational points of the open unit square, listed by the denominator and then mixed. The segment j has
the length 0.55 * 0.93^j. The program computes the length in the small square and checks that one segment has most of it.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

N = 60
POINTS = []
q = 2
while len(POINTS) < N:
    for a in range(1, q):
        for b in range(1, q):
            if math.gcd(math.gcd(a, b), q) == 1 and len(POINTS) < N:
                POINTS.append((a / q, b / q))
    q += 1
assert len(set(POINTS)) == N
CENTERS = [POINTS[(7 * j) % N] for j in range(N)]
assert len(set(CENTERS)) == N
SEG = []
for j, (x, y) in enumerate(CENTERS):
    t, h = 0.6 + 2.399963 * j, 0.275 * 0.93 ** j
    SEG.append(((x - h * math.cos(t), y - h * math.sin(t)), (x + h * math.cos(t), y + h * math.sin(t))))


def clip(s, w):
    """The part of the segment s in the square w = (x, y, half side), or None."""
    p, d = np.array(s[0]), np.array(s[1]) - np.array(s[0])
    lo, hi = 0.0, 1.0
    for i in (0, 1):
        a, b = w[i] - w[2] - p[i], w[i] + w[2] - p[i]
        if abs(d[i]) < 1e-12:
            if a > 0 or b < 0:
                return None
            continue
        u, v = sorted((a / d[i], b / d[i]))
        lo, hi = max(lo, u), min(hi, v)
    return (tuple(p + lo * d), tuple(p + hi * d)) if hi > lo else None


def share(w):
    got = [(math.dist(*c), j) for j, s in enumerate(SEG) if (c := clip(s, w))]
    return (max(got)[0] / sum(g for g, _ in got), len(got), max(got)[1]) if got else (0, 0, 0)


HALF = 0.07
BEST = None
for j in range(12):
    a, b = np.array(SEG[j][0]), np.array(SEG[j][1])
    for t in np.linspace(0.3, 0.7, 21):
        x, y = a + t * (b - a)
        s = share((x, y, HALF))
        if 0.12 < min(x, y) and max(x, y) < 0.88 and s[1] == 4 and (BEST is None or s[0] > BEST[0]):
            BEST = (s[0], (x, y, HALF), s[2])
SHARE, W, MAIN = BEST
assert SHARE > 0.6
ALT = ("Two panels. (a) A square with 60 segments of many lengths and directions. They cross each other everywhere, and a small "
       "square is marked. (b) The small square enlarged. One long segment goes through it, and three short pieces lie "
       "near it.")


@figure("n20-rcfb-dense", size=(FULL * 0.9, 2.45), panels=2, share=False, alt=ALT)
def draw(one, two):
    one.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.5, closed=True)
    for j, s in enumerate(SEG):
        if c := clip(s, (0.5, 0.5, 0.5)):
            one.segment(*c, color="accent" if j == MAIN else "ink", width=1.3 if j == MAIN else 0.55)
    x, y, h = W
    box = [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)]
    one.path(box, color="accent", width=1.0, closed=True, fill=tint("accent", 0.85), layer=1)
    two.path(box, color="accent", width=1.0, closed=True)
    for j, s in enumerate(SEG):
        if c := clip(s, W):
            two.segment(*c, color="accent" if j == MAIN else "ink", width=1.6 if j == MAIN else 0.8)
