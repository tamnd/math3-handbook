"""D13, Chapter 3, fig:odm-flats. Ten flats as points (rent, area); a flat is better than another when it is cheaper
and larger. The lines are the covers of the order "better". Checked: the covers, the height 3 and the width 5, and that
the order is the intersection of the ranking by rent and the ranking by area."""

from itertools import combinations

from mhb.figlib import figure

NAMES = "ABCDEFGHIJ"
RENT = [410, 450, 520, 560, 610, 680, 720, 790, 850, 930]
AREA = [37, 28, 52, 33, 46, 70, 41, 63, 76, 58]
N = len(NAMES)


def better(i, j):
    return RENT[i] < RENT[j] and AREA[i] > AREA[j]


COVERS = [(j, i) for i in range(N) for j in range(N)
          if better(i, j) and not any(better(i, k) and better(k, j) for k in range(N))]
assert sorted((NAMES[a], NAMES[b]) for a, b in COVERS) == [
    ("B", "A"), ("D", "A"), ("D", "C"), ("E", "C"), ("G", "E"), ("G", "F"), ("H", "F"), ("J", "H"), ("J", "I")]


def longest(rel):
    for r in range(N, 0, -1):
        if any(all(rel(a, b) for a, b in combinations(s, 2)) for s in combinations(range(N), r)):
            return r
    return 0


assert longest(lambda a, b: better(a, b) or better(b, a)) == 3
assert longest(lambda a, b: not better(a, b) and not better(b, a)) == 5
BY_RENT = sorted(range(N), key=lambda i: -RENT[i])
BY_AREA = sorted(range(N), key=lambda i: AREA[i])
assert all((BY_RENT.index(a) < BY_RENT.index(b) and BY_AREA.index(a) < BY_AREA.index(b)) == better(b, a)
           for a in range(N) for b in range(N) if a != b)


def P(i):
    return ((RENT[i] - 400) / 100, (AREA[i] - 20) / 10)


ALT = ("Axes with the rent from 400 to 950 euros to the right and the area from 20 to 80 square metres up. Ten dots "
       "with the letters A to J: A at (410, 37), B at (450, 28), C at (520, 52), D at (560, 33), E at (610, 46), "
       "F at (680, 70), G at (720, 41), H at (790, 63), I at (850, 76) and J at (930, 58). Nine lines, each from a "
       "flat up and to the left to a better flat: B to A, D to A, D to C, E to C, G to E, G to F, H to F, J to H "
       "and J to I.")


@figure("d13-odm-flats", size=(3.6, 2.9), aspect="equal", alt=ALT)
def flats(c):
    c.axes(0, 5.6, 0, 6.0, xlabel=r"\text{rent}", ylabel=r"\text{area}", xticks=[0, 2, 4],
           xticklabels=["400", "600", "800"], yticks=[1, 3, 5], yticklabels=["30", "50", "70"])
    for a, b in COVERS:
        c.segment(P(a), P(b), color="accent", width=0.9)
    for i in range(N):
        c.point(P(i), label=r"\mathrm{" + NAMES[i] + "}", pos="above right", r=2.2)
