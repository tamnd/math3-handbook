"""D13, Chapter 9, fig:glt-permutation. The lattice of flats of the uniform matroid U_{3,4} on {1, 2, 3, 4}, which is
the bond lattice of the 4-cycle, and a permutation pi with x v pi(x) = E for every flat x. Checked below: the flats
are the sets with at most two elements and E, the join is the closure of the union, pi is a bijection, each x has
x v pi(x) = E, and the elements of rank at most 1 go to elements of rank at least 2."""

from itertools import combinations

from mhb.figlib import figure

E = frozenset("1234")


def cl(A):
    return frozenset(A) if len(A) <= 2 else E


def rank(A):
    return min(len(A), 3)


FLATS = [frozenset()] + [frozenset(c) for k in (1, 2) for c in combinations("1234", k)] + [E]
assert all(cl(F) == F for F in FLATS) and len(FLATS) == 12

PI = {"": "E", "1": "23", "2": "34", "3": "14", "4": "12", "12": "3", "13": "24", "14": "2", "23": "4",
      "24": "13", "34": "1", "E": ""}


def flat(s):
    return E if s == "E" else frozenset(s)


assert sorted(PI.values()) == sorted(PI.keys())
for x, y in PI.items():
    assert cl(flat(x) | flat(y)) == E
    if rank(flat(x)) <= 1:
        assert rank(flat(y)) >= 2

NAMES = ["", "1", "2", "3", "4", "12", "13", "14", "23", "24", "34", "E"]
assert [flat(s) for s in NAMES] == FLATS


def tex(s):
    return r"\emptyset" if s == "" else s


def xpos(i):
    gap = 0 if i == 0 else (1 if i <= 4 else (2 if i <= 10 else 3))
    return 0.38 * i + 0.22 * gap


ALT = ("Two rows that list the twelve flats of the uniform matroid of rank 3 on 1, 2, 3, 4 by rank: the empty set; "
       "the points 1, 2, 3, 4; the pairs 12, 13, 14, 23, 24, 34; and E. A segment joins each flat in the top row to its "
       "partner in the bottom row: the empty set to E, 1 to 23, 2 to 34, 3 to 14, 4 to 12, 12 to 3, 13 to 24, 14 to 2, "
       "23 to 4, 24 to 13, 34 to 1, and E to the empty set.")


@figure("d13-glt-permutation", size=(5.3, 1.5), aspect="equal", alt=ALT)
def permutation(c):
    top, bottom = 1.1, 0.0
    for i, s in enumerate(NAMES):
        j = NAMES.index(PI[s])
        low = rank(flat(s)) <= 1
        c.segment((xpos(i), top), (xpos(j), bottom), color="accent" if low else "muted", width=1.1 if low else 0.6)
    for i, s in enumerate(NAMES):
        c.point((xpos(i), top), label=tex(s), pos="above", r=1.2)
        c.point((xpos(i), bottom), label=tex(s), pos="below", r=1.2)
