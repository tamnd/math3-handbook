"""F3, Chapter 2, fig:zrel-transitive. Left: the natural 3 = {0, 1, 2}, a transitive set: each membership arrow
starts and ends inside the box. Right: the set y = {1, {1}} with 1 = {0}, which is not transitive: the arrow from 0
to 1 starts outside the box, since 0 is in 1 but not in y.

The program builds both sets as frozensets, computes all the arrows u -> v with u in v for the elements v of the
set, and checks which arrows start outside the set.
"""

from mhb.figlib import FULL, figure, tint

Z = frozenset()
ONE = frozenset({Z})
TWO = frozenset({Z, ONE})
THREE = frozenset({Z, ONE, TWO})
Y = frozenset({ONE, frozenset({ONE})})


def arrows(x):
    return [(u, v) for v in x for u in v]


def outside(x):
    return [(u, v) for (u, v) in arrows(x) if u not in x]


assert len(arrows(THREE)) == 3 and outside(THREE) == []
assert outside(Y) == [(Z, ONE)]

ALT = ("Two panels. Left: a box labelled 3 holds three dots 0, 1 and 2 in a row, with arrows from 0 to 1, from 0 to "
       "2 and from 1 to 2, one arrow for each membership; all arrows stay inside the box. Right: a box labelled y "
       "holds two dots, 1 and the set {1}, with an arrow from 1 to {1}. A dot 0 lies outside the box, in the accent "
       "colour, with an accent arrow into the dot 1: the element 0 of 1 is missing from y.")


@figure("f3-zrel-transitive", size=(FULL * 0.9, 1.5), panels=2, alt=ALT)
def transitive(l, r):
    p = {0: (0.0, 0.0), 1: (1.1, 0.0), 2: (2.2, 0.0)}
    l.rounded_rect(-0.45, -0.6, 2.65, 0.75, 0.25, color="ink", width=0.6, fill=tint("accent", 0.92))
    l.label((-0.45, 0.75), "3", pos="above left")
    l.arrow((0.12, 0.0), (0.98, 0.0), width=0.6)
    l.arrow((1.22, 0.0), (2.08, 0.0), width=0.6)
    l.path([(0.08, 0.1), (1.1, 0.5), (2.12, 0.1)], smooth=True, arrow="->", width=0.6)
    for n, q in p.items():
        l.point(q, str(n), pos="below")
    l.caption = "transitive"
    a, b, z = (0.9, 0.0), (2.1, 0.0), (-0.6, 0.0)
    r.rounded_rect(0.4, -0.6, 2.65, 0.75, 0.25, color="ink", width=0.6, fill=tint("accent", 0.92))
    r.label((0.4, 0.75), "y", pos="above left")
    r.arrow((1.02, 0.0), (1.98, 0.0), width=0.6)
    r.arrow((-0.48, 0.0), (0.78, 0.0), width=0.6, color="accent")
    r.point(a, "1", pos="below")
    r.point(b, r"\{1\}", pos="below")
    r.point(z, "0", pos="below", color="accent")
    r.caption = "not transitive"
