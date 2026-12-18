"""A5, Chapter 9, fig:quin-generate. A 5-cycle and a transposition generate S_5.

Left: the points 1..5 on a pentagon; sigma = (1 2 3 4 5) turns it and tau = (1 2) swaps two neighbours. Right: the
conjugates sigma^j tau sigma^-j = (1+j 2+j) for j = 0..3, the four adjacent transpositions. The program checks the
conjugates and that sigma and tau generate a group of order 120, as do the four adjacent transpositions.
"""

import math

from mhb.figlib import FULL, figure

N = 5


def mul(p, q):  # p after q, permutations of 1..5 as dicts
    return {i: p[q[i]] for i in range(1, N + 1)}


def inv(p):
    return {v: k for k, v in p.items()}


def cyc(*c):
    p = {i: i for i in range(1, N + 1)}
    for i, x in enumerate(c):
        p[x] = c[(i + 1) % len(c)]
    return p


def key(p):
    return tuple(p[i] for i in range(1, N + 1))


def order(gens):
    e = cyc()
    seen = {key(e)}
    todo = [e]
    while todo:
        x = todo.pop()
        for g in gens:
            y = mul(g, x)
            if key(y) not in seen:
                seen.add(key(y))
                todo.append(y)
    return len(seen)


SIGMA, TAU = cyc(1, 2, 3, 4, 5), cyc(1, 2)
CONJ = []
s = cyc()
for j in range(4):
    CONJ.append(mul(mul(s, TAU), inv(s)))
    s = mul(SIGMA, s)
assert [key(c) for c in CONJ] == [key(cyc(1 + j, 2 + j)) for j in range(4)]
assert order([SIGMA, TAU]) == 120 and order(CONJ) == 120

P = {k: (math.cos(math.pi / 2 - 2 * math.pi * (k - 1) / 5), math.sin(math.pi / 2 - 2 * math.pi * (k - 1) / 5))
     for k in range(1, 6)}
ALT = ("Two pentagons with corners numbered 1 to 5 clockwise from the top. Left: a curved arrow inside shows the "
       "turn sigma = 1 2 3 4 5, and a double arrow along the edge from 1 to 2 shows tau = 1 2. Right: double arrows "
       "along the four edges 1 2, 2 3, 3 4 and 4 5, labelled j = 0, 1, 2, 3; the edge from 5 to 1 has none.")


def pentagon(c):
    c.polygon([P[k] for k in range(1, 6)] + [P[1]], color="muted", width=0.5)
    for k, p in P.items():
        c.point(p, str(k), pos=(math.degrees(math.atan2(p[1], p[0]))), color="accent", r=2.3, lcolor="ink",
                size="footnotesize")


def edge(c, i, j, text):
    (x0, y0), (x1, y1) = P[i], P[j]
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    sh = 0.2
    a = (x0 + sh * (x1 - x0) - 0.12 * mx, y0 + sh * (y1 - y0) - 0.12 * my)
    b = (x1 + sh * (x0 - x1) - 0.12 * mx, y1 + sh * (y0 - y1) - 0.12 * my)
    c.arrow(a, b, color="ink", both=True, width=0.6)
    c.label((mx * 0.62, my * 0.62), text, pos="center", size="scriptsize")


@figure("a5-quin-generate", size=(FULL, 2.3), panels=2, alt=ALT)
def generate(a, b):
    pentagon(a)
    arc = [(0.38 * math.cos(u), 0.38 * math.sin(u)) for u in [math.pi * (0.9 - 1.4 * i / 40) for i in range(41)]]
    a.path(arc, color="ink", width=0.6, arrow="->")
    a.label((0, -0.05), r"\sigma", pos="center", size="footnotesize")
    edge(a, 1, 2, r"\tau")
    a.caption = r"$\sigma = (1\ 2\ 3\ 4\ 5)$, $\tau = (1\ 2)$"

    pentagon(b)
    for j in range(4):
        edge(b, 1 + j, 2 + j, "j = " + str(j))
    b.caption = r"$\sigma^j \tau \sigma^{-j} = (1{+}j\ \ 2{+}j)$"
