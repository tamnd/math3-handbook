"""D15, Chapter 11, fig:canp-encoding. The third step of the canonical path of ex:canp-c8 and its encoding.

The program unwinds the cycle C_8 with I = {01, 23, 45, 67} and F = {12, 34, 56, 70} as in ex:canp-c8: from the
smallest vertex 0, delete the first edge e_1 = 01, then slide along the cycle, and add the last edge 70 at the end.
It checks the five steps (down 01, +12 - 23, +34 - 45, +56 - 67, up 70). For the third step t = (M, M') it checks
that M = {12, 45, 67} and M' = {12, 34, 67}, that the step is a slide on a cycle (tau = 1), and that the encoding
eta = I (+) F (+) (M u M') minus e_1 is {23, 56, 70}, a matching. It also checks part 2 of lem:canp-encoding,
|I| + |F| = |M u M'| + |eta| + tau, and that I and F can be read back from t and eta.
"""

import math

from mhb.figlib import FULL, figure, style

N = 8


def e(u, v):
    return (min(u, v), max(u, v))


I = {e(0, 1), e(2, 3), e(4, 5), e(6, 7)}
F = {e(1, 2), e(3, 4), e(5, 6), e(7, 0)}
E1 = e(0, 1)

STATES = [set(I)]
cur = set(I) - {E1}
STATES.append(set(cur))
for j in (1, 3, 5):
    cur = (cur | {e(j, j + 1)}) - {e(j + 1, j + 2)}
    STATES.append(set(cur))
cur = cur | {e(7, 0)}
STATES.append(set(cur))
assert STATES[-1] == F and len(STATES) == 6
M, M2 = STATES[2], STATES[3]
assert M == {e(1, 2), e(4, 5), e(6, 7)} and M2 == {e(1, 2), e(3, 4), e(6, 7)}
TAU = 1
ETA = (I ^ F ^ (M | M2)) - {E1}
assert ETA == {e(2, 3), e(5, 6), e(7, 0)}
vs = [v for x in ETA for v in x]
assert len(vs) == len(set(vs))
assert len(I) + len(F) == len(M | M2) + len(ETA) + TAU
# I (+) F is the whole cycle here; with it, I and F are read back from M u M', eta and e_1.
back = ETA | (M | M2) | {E1}
CYCLE = [e(v, (v + 1) % N) for v in range(N)]
assert back == set(CYCLE) and set(CYCLE[0::2]) == I and set(CYCLE[1::2]) == F

ANGLE = {v: math.pi / 2 - 2 * math.pi * v / N for v in range(N)}
R = 0.8


def pos(ox, v):
    return (ox + R * math.cos(ANGLE[v]), R * math.sin(ANGLE[v]))


TITLES = [r"M", r"M'", r"\eta"]

ALT = ("Three copies of the cycle with eight vertices, numbered 0 to 7 clockwise from the top. In each copy the "
       "edges of one matching are thick and coloured, the other edges are thin and grey, and the name of the "
       "matching stands in the centre. Left, M: the edges 12, 45 and 67. Middle, M': the edges 12, 34 and 67. "
       "Right, eta: the edges 23, 56 and 70.")


@figure("d15-canp-encoding", size=(0.95 * FULL, 2.3), alt=ALT)
def draw(c):
    for k, m in enumerate([M, M2, ETA]):
        ox = 2.9 * k
        for v in range(N):
            w = (v + 1) % N
            inm = e(v, w) in m
            c.segment(pos(ox, v), pos(ox, w), color="accent" if inm else "muted",
                      width=style.CURVE * 1.6 if inm else style.CTRL)
        for v in range(N):
            c.point(pos(ox, v), r=1.9)
            c.label(pos(ox, v), str(v), pos=90 - 45 * v, size="scriptsize", gap=3.5)
        c.label((ox, 0.0), TITLES[k], pos="center", size="footnotesize")
