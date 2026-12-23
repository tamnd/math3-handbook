"""G17, Chapter 1, fig:wmet-lamplighter.

The element ({-2, 3}, 1) of the lamplighter group, with the two short walks from 0 that visit both lit lamps and end
at 1. The program finds the shortest walk by a search and compares it with the formula.
"""

from collections import deque

import math

from mhb.figlib import FULL, figure

LIT, END, LO, HI = (-2, 3), 1, -4, 5


def shortest_walk():
    start = (0, frozenset())
    dist, q = {start: 0}, deque([start])
    while q:
        p, seen = q.popleft()
        if p == END and len(seen) == len(LIT):
            return dist[(p, seen)]
        for r in (p - 1, p + 1):
            if LO <= r <= HI:
                s = (r, seen | ({r} & set(LIT)))
                if s not in dist:
                    dist[s] = dist[(p, seen)] + 1
                    q.append(s)


WALKS = [[0, -2, 3, 1], [0, 3, -2, 1]]
STEPS = [sum(abs(v - u) for u, v in zip(w, w[1:])) for w in WALKS]
assert STEPS == [9, 11] and shortest_walk() == 9
assert len(LIT) + 5 + min(4, 6) == len(LIT) + 9

ALT = ("A row of lamps over the numbers from -4 to 5. The lamps at -2 and 3 are lit, with rays, the others are open "
       "circles. A small man stands under the lamp at 1. Below, two walks start at 0 and end at 1. The first goes "
       "left to -2, then right to 3, then back, in 9 steps. The second goes right to 3, then left to -2, then right, in "
       "11 steps.")


def walk(c, w, top, color, width):
    gap = 0.34
    for k, (u, v) in enumerate(zip(w, w[1:])):
        y = top - k * gap
        c.path([(u, y), (v, y)], color=color, width=width, arrow="->" if k == len(w) - 2 else "")
        if k < len(w) - 2:
            c.path([(v, y), (v, y - gap)], color=color, width=width)
    c.point((w[0], top), r=2.2, color=color)


@figure("g17-wmet-lamplighter", size=(FULL, 2.7), alt=ALT)
def lamplighter(c):
    c.path([(LO - 0.6, 0), (HI + 0.6, 0)], color="muted", width=0.6)
    lamp = 1.25
    for k in range(LO, HI + 1):
        c.path([(k, -0.07), (k, 0.07)], color="muted", width=0.6)
        c.label((k, 0), str(k), pos="below", size="footnotesize", gap=4.0)
        lit = k in LIT
        if lit:
            for j in range(8):
                u = (math.cos(j * math.pi / 4), math.sin(j * math.pi / 4))
                c.path([(k + 0.26 * u[0], lamp + 0.26 * u[1]), (k + 0.4 * u[0], lamp + 0.4 * u[1])],
                       color="accent", width=1.0)
        c.point((k, lamp), r=5.0, color="accent" if lit else "muted", hollow=not lit)
    x = END
    c.circle((x, 0.72), 0.11, n=36, color="ink", width=1.0)
    c.path([(x, 0.61), (x, 0.28)], width=1.0)
    c.path([(x - 0.16, 0.03), (x, 0.28), (x + 0.16, 0.03)], width=1.0)
    c.path([(x - 0.18, 0.42), (x, 0.52), (x + 0.18, 0.42)], width=1.0)
    walk(c, WALKS[0], -0.85, "accent", 1.5)
    walk(c, WALKS[1], -2.05, "muted", 1.0)
    c.text((HI + 0.6, -0.85 - 0.34), "9 steps", pos="left", size="footnotesize")
    c.text((HI + 0.6, -2.05 - 0.34), "11 steps", pos="left", size="footnotesize")
