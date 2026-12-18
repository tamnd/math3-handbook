"""F6, Chapter 3, fig:eqv-skeleton. A skeleton of the finite sets.

On the left, some finite sets grouped by their number of elements. On the right, the skeleton with one set
{0, ..., n - 1} for each n ≤ 3, and arrows labelled with the number of maps, n^m from m to n. The program builds all
maps between the sets {0, ..., n - 1} for n ≤ 4, checks that there are n^m from m to n and 499 in all, and checks
that two of these sets are isomorphic only when they are equal: a bijection exists only between sets of one size.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

K = 4
maps = {(m, n): list(product(range(n), repeat=m)) for m in range(K + 1) for n in range(K + 1)}
assert all(len(maps[m, n]) == n ** m for m, n in maps)
assert sum(len(v) for v in maps.values()) == 499
for m, n in maps:
    bij = [f for f in maps[m, n] if len(set(f)) == m and set(f) == set(range(n))]
    assert (len(bij) > 0) == (m == n)

ALT = ("On the left, boxes of sets: the empty set; the sets with one element a and 0; the sets with two elements; "
       "the sets with three elements. On the right, a row of the objects 0, 1, 2, 3. The arrows to the right are "
       "labelled 1, 2, 9, the arrows to the left from 2 and 3 are labelled 1 and 8, and the loops 1, 1, 4, 27.")


@figure("f6-eqv-skeleton", size=(FULL, 2.0), panels=2, ratios=(1, 1.25), alt=ALT)
def skeleton(a, b):
    groups = [["\\varnothing"], ["\\{a\\}", "\\{0\\}"], ["\\{a, b\\}", "\\{0, 1\\}"], ["\\{x, y, z\\}", "\\{0, 1, 2\\}"]]
    d = Diagram(a)
    for n, items in enumerate(groups):
        y = 3.0 - n
        a.rounded_rect(-0.2, y - 0.3, 3.4, y + 0.3, 0.12, color="muted")
        for i, tex in enumerate(items):
            d.obj(f"s{n}{i}", (0.6 + 1.4 * i, y), tex)
    a.caption = "finite sets by size"
    e = Diagram(b)
    for n in range(4):
        e.obj(str(n), (1.3 * n, 0.0), str(n))
    for n in range(4):
        e.loop(str(n), str(n ** n), angle=90)
    for m in range(3):
        e.arr(str(m), str(m + 1), str((m + 1) ** m), bend=0.25)
        if m > 0:                               # there is no map from a nonempty set to the empty set
            e.arr(str(m + 1), str(m), str(m ** (m + 1)), bend=0.25)
    b.caption = r"the skeleton, $n^m$ maps from $m$ to $n$"
