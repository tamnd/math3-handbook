"""F6, Chapter 2, fig:fnt-action. The action of S_3 on three points as a functor from B S_3 to Set.

Left: the category B S_3 with its one object * and two of its six morphisms, the transposition s = (1 2) and the
3-cycle t = (1 2 3). Right: the functor sends * to the set {1, 2, 3} and each element to the permutation it is; the
arrows show s (black) and t (accent) as maps of the three points. The program checks that the functor respects
composition, F(g h) = F(g) ∘ F(h), for all 36 pairs, and that the unit goes to the identity map.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

from _f6 import Diagram, Perm

S3 = [Perm(p) for p in permutations((1, 2, 3))]
assert len(S3) == 6


def act(g, x):
    return g[x - 1]


for g in S3:
    for h in S3:
        assert all(act(g * h, x) == act(g, act(h, x)) for x in (1, 2, 3))
assert all(act(Perm.identity(3), x) == x for x in (1, 2, 3))
s, t = Perm((2, 1, 3)), Perm((2, 3, 1))
assert [act(s, x) for x in (1, 2, 3)] == [2, 1, 3] and [act(t, x) for x in (1, 2, 3)] == [2, 3, 1]

ALT = ("Left: one object, a star, with two loops labelled s and t. Right: three dots 1, 2, 3 at the corners of a "
       "triangle. Black arrows swap 1 and 2 and a black loop fixes 3. Accent arrows go 1 to 2, 2 to 3 and 3 to 1.")


@figure("f6-fnt-action", size=(FULL, 1.6), panels=2, alt=ALT)
def action(a, b):
    d = Diagram(a)
    d.obj("*", (0.0, 0.0), r"\ast")
    d.loop("*", "s", angle=150.0, r=0.3, color="ink")
    d.loop("*", "t", angle=30.0, r=0.3, color="accent")
    a.caption = r"$\mathsf{B} S_3$, two of its six morphisms"
    e = Diagram(b)
    e.obj("1", (0.0, 0.0), "1", dot=True)
    e.obj("2", (1.4, 0.0), "2", dot=True)
    e.obj("3", (0.7, 1.1), "3", dot=True)
    e.arr("1", "2", bend=0.18, color="ink")
    e.arr("2", "1", bend=0.18, color="ink")
    e.loop("3", angle=90.0, r=0.16, color="ink")
    e.arr("1", "2", bend=-0.45, color="accent")
    e.arr("2", "3", bend=-0.2, color="accent")
    e.arr("3", "1", bend=-0.2, color="accent")
    b.caption = r"the set $\{1, 2, 3\}$: $s$ black, $t$ accent"
