"""C7, Chapter 10, fig:lpro-opening. Seven districts, seven sites, the parts of stations and a real plan.

The program checks that the parts and the offers of the districts are feasible with the same sum 19/6, and that no
three sites are a plan."""

import math
from fractions import Fraction as Q
from itertools import combinations

from mhb.figlib import FULL, figure, tint

NEAR = {1: "abc", 2: "ad", 3: "bd", 4: "cd", 5: "ef", 6: "fg", 7: "eg"}
PART = {1: Q(2, 3), 2: Q(1, 3), 3: Q(1, 3), 4: Q(1, 3), 5: Q(1, 2), 6: Q(1, 2), 7: Q(1, 2)}
OFFER = {"a": Q(1, 3), "b": Q(1, 3), "c": Q(1, 3), "d": Q(2, 3), "e": Q(1, 2), "f": Q(1, 2), "g": Q(1, 2)}
PLAN = (1, 2, 5, 6)
plan = lambda S: set("".join(NEAR[i] for i in S)) == set(OFFER)
assert all(sum(PART[i] for i in NEAR if p in NEAR[i]) == 1 for p in OFFER)
assert all(sum(OFFER[p] for p in NEAR[i]) == 1 for i in NEAR)
assert sum(PART.values()) == sum(OFFER.values()) == Q(19, 6)
assert plan(PLAN) and not any(plan(S) for S in combinations(NEAR, 3))

SITE = {1: (1.6, 4.5), 2: (0, 1.5), 3: (1.6, 1.5), 4: (3.2, 1.5), 5: (5.0, 3.0), 6: (6.4, 0.6), 7: (7.8, 3.0)}
HOME = {"a": (0, 3), "b": (1.6, 3), "c": (3.2, 3), "d": (1.6, 0), "e": (6.4, 4.2), "f": (5.0, 1.4), "g": (7.8, 1.4)}
SIDE = {"a": "left", "b": "right", "c": "right", "d": "below", "e": "above", "f": "left", "g": "right"}
R = 0.46

ALT = ("Two copies of a plan with seven sites, drawn as circles with the numbers 1 to 7, and seven districts, drawn as "
       "dots a to g. Lines join the site 1 with a, b, c, the site 2 with a, d, the site 3 with b, d, the site 4 with c, "
       "d, the site 5 with e, f, the site 6 with f, g, and the site 7 with e, g. (a) Two thirds of the circle 1 are "
       "filled, one third of the circles 2, 3 and 4, and one half of the circles 5, 6 and 7. (b) The circles 1, 2, 5 "
       "and 6 are filled completely, and the others are empty.")


def draw(c, part):
    for i, near in NEAR.items():
        for p in near:
            c.segment(SITE[i], HOME[p], color="muted", width=0.7)
    for i, (x, y) in SITE.items():
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        t = float(part(i))
        if t == 1:
            c.circle((x, y), R, color="ink", width=0.8, fill=tint("accent", 0.6))
        elif t:
            turn = [math.radians(90 - 360 * t * k / 60) for k in range(61)]
            c.path([(x, y)] + [(x + R * math.cos(a), y + R * math.sin(a)) for a in turn], color=None, closed=True,
                   fill=tint("accent", 0.6))
            c.circle((x, y), R, color="ink", width=0.8)
        c.label((x, y), str(i), pos="center")
    for p, q in HOME.items():
        c.point(q, rf"\mathrm{{{p}}}", pos=SIDE[p], r=2.0)


@figure("c7-lpro-opening", size=(FULL, 2.0), panels=2, alt=ALT)
def opening(a, b):
    draw(a, PART.get)
    a.caption = "parts with the sum 19/6"
    draw(b, lambda i: i in PLAN)
    b.caption = "four stations"
