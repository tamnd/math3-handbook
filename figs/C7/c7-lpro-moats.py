"""C7, Chapter 10, fig:lpro-moats. The moats of the pairs A, G and C, F on the map at three times.

The program runs the algorithm with exact fractions. It checks the events CF at 5/2, AC and FG at 7/2, the widths of
the four moats, the dual value 12 and the cost 17, and that 17 is the optimum among all sets of roads."""

from fractions import Fraction as Q
from itertools import combinations

from mhb.figlib import FULL, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
PAIRS = ["AG", "CF"]


def parts(roads):
    comp = {v: {v} for v in TOWN}
    for r in roads:
        both = comp[r[0]] | comp[r[1]]
        for v in both:
            comp[v] = both
    return comp


def active(S):
    return any((p[0] in S) != (p[1] in S) for p in PAIRS)


now, bought, width, events, states = Q(0), [], {}, [], []
paid = {(r, v): Q(0) for r in ROAD for v in r}


def grow(comp, t):
    for S in {frozenset(s) for s in comp.values()}:
        if active(S):
            width[S] = width.get(S, Q(0)) + t
    for r in ROAD:
        for v in r:
            if comp[r[0]] is not comp[r[1]] and active(comp[v]):
                paid[r, v] += t


stops = [Q(3, 2)]
while any(active(S) for S in parts(bought).values()):
    comp = parts(bought)
    wait = {r: (c - paid[r, r[0]] - paid[r, r[1]]) / (active(comp[r[0]]) + active(comp[r[1]])) for r, c in ROAD.items()
            if comp[r[0]] is not comp[r[1]] and active(comp[r[0]]) + active(comp[r[1]])}
    r = min(wait, key=wait.get)
    if stops and now + wait[r] > stops[0]:
        t = stops.pop() - now
        grow(comp, t)
        now += t
        states.append((now, dict(paid), {v for v in TOWN if active(comp[v])}))
        continue
    grow(comp, wait[r])
    now += wait[r]
    bought.append(r)
    events.append((r, now))
    comp = parts(bought)
    if r in ("CF", "FG"):
        states.append((now, dict(paid), {v for v in TOWN if active(comp[v])}))
assert events == [("CF", Q(5, 2)), ("AC", Q(7, 2)), ("FG", Q(7, 2))]
assert {"".join(S): w for S, w in width.items() if w} == {"A": Q(7, 2), "C": Q(5, 2), "F": Q(5, 2), "G": Q(7, 2)}
assert sum(width.values()) == 12 and sum(ROAD[r] for r in bought) == 17
joined = lambda R: not any(active(S) for S in parts(R).values())
assert min(sum(ROAD[r] for r in R) for n in range(13) for R in combinations(ROAD, n) if joined(R)) == 17
assert [s[2] for s in states] == [set("ACFG"), set("AG"), set()] and [s[0] for s in states] == [Q(3, 2), Q(5, 2), Q(7, 2)]

ALT = ("The map of the eight towns three times. (a) Time 3/2: the towns A, C, F, G are filled, and from each of them a "
       "thick colored piece of the length 3/2 goes along each road that starts there. (b) Time 5/2: the pieces have the "
       "length 5/2, the road CF is colored completely, and only A and G are filled. (c) Time 7/2: the pieces from A and "
       "G have the length 7/2, those from C and F still 5/2, the roads AC, CF and FG are colored completely, and no "
       "town is filled.")
POS = {"A": "below", "B": "right", "C": "below", "D": "right", "E": "above", "F": "right", "G": "above", "H": "above"}


@figure("c7-lpro-moats", size=(FULL, 1.75), panels=3, alt=ALT)
def moats(*cs):
    for c, (time, money, on), name in zip(cs, states, ("3/2", "5/2", "7/2")):
        for r, cost in ROAD.items():
            p, q = TOWN[r[0]], TOWN[r[1]]
            c.segment(p, q, color="muted", width=0.6)
            for u, v in ((p, q), (q, p)):
                f = float(money[r, r[0] if u == p else r[1]] / cost)
                if f:
                    c.segment(u, (u[0] + f * (v[0] - u[0]), u[1] + f * (v[1] - u[1])), color="accent", width=2.2)
        for v, p in TOWN.items():
            c.point(p, v, pos=POS[v], hollow=v not in on, r=2.4)
        c.caption = f"time {name}"
