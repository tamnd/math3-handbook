"""D4, Chapter 4, fig:gnp-exploration. The exploration of a component and its random walk.

Panel (a) is a fixed small graph on 12 vertices after four steps of the exploration from vertex 0, which takes the
active vertex that became active first. The program runs the steps and checks that 4 vertices are explored, 4 are
active and 4 are neutral. The method of panel (b): the program draws one graph of G(400, 2/400) by geometric skips,
from a generator with the seed 2026, and explores it from vertex 0. When no vertex is active it restarts at the least
neutral vertex. It plots the number A_t of active vertices after t steps. The program checks that the longest
excursion has as many steps as the largest component, 296, that beta(2) * 400 rounds to 319, and that all other
excursions have fewer than 20 steps. Here the first excursion has one step and the second is the long one.
"""

import math
import random
from collections import deque

from mhb.figlib import FULL, figure, style

# Panel (a): a fixed graph, drawn on a grid.
POS = {0: (0, 1), 1: (1, 2), 2: (1, 0.2), 3: (2, 1.2), 4: (2.2, 2.4), 5: (2.3, -0.2), 6: (3.2, 1.8), 7: (3.1, 0.4),
       8: (4.2, 2.3), 9: (4.3, 1.0), 10: (4.1, -0.3), 11: (5.2, 1.4)}
EDGES = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 3), (2, 5), (3, 6), (3, 7), (4, 6), (5, 7), (6, 8), (7, 9), (9, 11),
         (8, 11), (7, 10)]
ADJ = {v: [] for v in POS}
for u, v in EDGES:
    ADJ[u].append(v)
    ADJ[v].append(u)


def explore(steps):
    state = {v: "neutral" for v in POS}
    state[0] = "active"
    queue, revealed = deque([0]), set()
    for _ in range(steps):
        u = queue.popleft()
        for w in sorted(ADJ[u]):
            if state[w] == "neutral":
                state[w] = "active"
                queue.append(w)
                revealed.add((min(u, w), max(u, w)))
        state[u] = "explored"
    return state, revealed


STATE, REVEALED = explore(4)
COUNT = {s: sum(1 for v in POS if STATE[v] == s) for s in ("explored", "active", "neutral")}
assert COUNT == {"explored": 4, "active": 4, "neutral": 4}, COUNT

# Panel (b): the walk of G(400, 2/400).
N, C = 400, 2.0


def sample(rng):
    p, edges = C / N, []
    lq = math.log(1 - p)
    v, w = 1, -1
    while v < N:
        w += 1 + int(math.log(1 - rng.random()) / lq)
        while w >= v and v < N:
            w -= v
            v += 1
        if v < N:
            edges.append((w, v))
    return edges


adj = {v: [] for v in range(N)}
for u, v in sample(random.Random(2026)):
    adj[u].append(v)
    adj[v].append(u)
state, walk, lengths, t = ["neutral"] * N, [(0, 0)], [], 0
for s in range(N):
    if state[s] != "neutral":
        continue
    state[s], queue, start = "active", deque([s]), t
    walk.append((t, 1))
    while queue:
        u = queue.popleft()
        for w in adj[u]:
            if state[w] == "neutral":
                state[w] = "active"
                queue.append(w)
        state[u] = "explored"
        t += 1
        walk.append((t, len(queue)))
    lengths.append(t - start)
LONG = max(lengths)


def beta(c):
    b = 1.0
    while True:
        nxt = 1 - math.exp(-c * b)
        if b - nxt < 1e-13:
            return nxt
        b = nxt


assert t == N and LONG == 296 and round(beta(C) * N) == 319, (LONG, beta(C) * N)
assert sorted(lengths)[-2] < 20
TOP = max(a for _, a in walk)

assert TOP == 65 and lengths[0] == 1 and lengths[1] == LONG

ALT = ("(a) A graph of 12 vertices. Four explored vertices on the left are filled, four active vertices are hollow, "
       "and four neutral vertices on the right are small dots. The edges found so far are solid, the others dotted. "
       "(b) A plot of the number of active vertices against the step t from 0 to 400. Vertex 0 has no edge, so the "
       "first excursion has one step. Then one long excursion of 296 steps rises to 65 and falls back to 0, and "
       "many short excursions follow near 0.")


@figure("d4-gnp-exploration", size=(FULL, 2.2), panels=2, share=False, aspect="auto", ratios=(1, 1.5), alt=ALT)
def exploration(a, b):
    for u, v in EDGES:
        found = (u, v) in REVEALED
        a.segment(POS[u], POS[v], color="ink" if found else "muted", dash="solid" if found else "dotted",
                  width=style.VECTOR if found else style.CTRL)
    for v, xy in POS.items():
        if STATE[v] == "explored":
            a.point(xy, r=2.4, color="series1")
        elif STATE[v] == "active":
            a.point(xy, r=2.4, color="series1", hollow=True)
        else:
            a.point(xy, r=1.3, color="muted")
    a.caption = r"explored, active and neutral"
    b.axes(0, N, 0, TOP + 2, xlabel="t", ylabel="A_t", xticks=[100, 200, 300, 400], yticks=None)
    b.curve(walk, color="series1", width=style.VECTOR)
    b.caption = r"$G(400, 2/400)$"
