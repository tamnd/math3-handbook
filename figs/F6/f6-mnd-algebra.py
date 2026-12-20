"""F6, Chapter 8, fig:mnd-algebra. The two laws of an algebra for the list monad, traced for the group Z/3Z with the sum as the structure map.

The structure map a sends a list of elements of Z/3Z to their sum. Left: the unit law a ∘ η = 1, on the element 2,
which η sends to the list [2]. Right: the associative law a ∘ μ = a ∘ T(a), on the list of lists [[1, 2], [], [2, 2]].
Along T(a) the members sum to [0, 0, 1], and along μ the flat list [1, 2, 2, 2] sums to 7 = 1 in Z/3Z, so both paths
give 1. The program checks the unit law on the 3 elements and the associative law on the 65641 lists of lists with at
most 3 members of length at most 3.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram


def a(w):
    return sum(w) % 3


def flat(L):
    return [x for w in L for x in w]


assert all(a([x]) == x for x in range(3))
words = [list(t) for n in range(4) for t in product(range(3), repeat=n)]
assert len(words) == 40
count = 0
for n in range(4):
    for L in product(words, repeat=n):
        count += 1
        assert a(flat(L)) == a([a(w) for w in L])
assert count == 1 + 40 + 1600 + 64000 == 65641
L = [[1, 2], [], [2, 2]]
assert [a(w) for w in L] == [0, 0, 1] and a([0, 0, 1]) == 1
assert flat(L) == [1, 2, 2, 2] and sum(flat(L)) == 7 and a(flat(L)) == 1

ALT = ("Left: a triangle from 2 to [2] along eta and from [2] back to 2 along a, with the identity from 2 to 2. Right: a "
       "square from [[1, 2], [], [2, 2]] to 1, through [0, 0, 1] along T(a) and a, and through [1, 2, 2, 2] along mu and "
       "a.")


@figure("f6-mnd-algebra", size=(FULL, 1.9), panels=2, ratios=(1.0, 1.7), alt=ALT)
def algebra(p, q):
    d = Diagram(p, size="footnotesize", label_size="scriptsize")
    d.obj("x", (0.0, 1.6), r"2")
    d.obj("Tx", (1.6, 1.6), r"[2]")
    d.obj("y", (1.6, 0.0), r"2", color="accent")
    d.arr("x", "Tx", r"\eta")
    d.arr("Tx", "y", r"a")
    d.arr("x", "y", r"1", side="right")
    p.caption = r"$a \circ \eta = 1$"
    e = Diagram(q, size="footnotesize", label_size="scriptsize")
    e.obj("L", (0.0, 1.6), r"[[1,2],[\,],[2,2]]")
    e.obj("R", (3.4, 1.6), r"[0,0,1]")
    e.obj("D", (0.0, 0.0), r"[1,2,2,2]")
    e.obj("Z", (3.4, 0.0), r"1", color="accent")
    e.arr("L", "R", r"T(a)")
    e.arr("L", "D", r"\mu", side="right")
    e.arr("R", "Z", r"a")
    e.arr("D", "Z", r"a", side="right")
    q.caption = r"$a \circ \mu = a \circ T(a)$"
