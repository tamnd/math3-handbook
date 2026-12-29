"""D13, Chapter 1, fig:dlw-swap. Left: the numbers 1 to 10 under divisibility with the maximum antichains
A = {5, 6, 7, 8, 9} and B = {4, 6, 7, 9, 10} marked. Right: the four maximum antichains in the order of
@sec:dlw-maximum. Checked: the four maximum antichains found by search, A and B are incomparable, Max(A u B) is the
greatest and Min(A u B) the least of the four, and the order on the four is the square drawn."""

from itertools import combinations

from mhb.figlib import figure

N = 10
LESS = {(x, y) for x in range(1, N + 1) for y in range(1, N + 1) if x != y and y % x == 0}
COVER = {(x, y) for x, y in LESS if not any((x, z) in LESS and (z, y) in LESS for z in range(1, N + 1))}
LE = LESS | {(x, x) for x in range(1, N + 1)}


def anti(s):
    return not any((x, y) in LESS or (y, x) in LESS for x, y in combinations(s, 2))


W = max(k for k in range(1, N + 1) if any(anti(s) for s in combinations(range(1, N + 1), k)))
MAXIMUM = [frozenset(s) for s in combinations(range(1, N + 1), W) if anti(s)]
assert W == 5 and sorted(map(sorted, MAXIMUM)) == [[4, 5, 6, 7, 9], [4, 6, 7, 9, 10], [5, 6, 7, 8, 9],
                                                    [6, 7, 8, 9, 10]]


def prec(a, b):
    return all(any((x, y) in LE for y in b) for x in a)


A, B = frozenset({5, 6, 7, 8, 9}), frozenset({4, 6, 7, 9, 10})
U = A | B
JOIN = frozenset(x for x in U if not any((x, y) in LESS for y in U))
MEET = frozenset(x for x in U if not any((y, x) in LESS for y in U))
assert JOIN == {6, 7, 8, 9, 10} and MEET == {4, 5, 6, 7, 9}
assert not prec(A, B) and not prec(B, A)
assert all(prec(M, JOIN) and prec(MEET, M) for M in MAXIMUM)
assert len(A & B) + len(U) == len(JOIN) + len(MEET)

AT = {8: (0.0, 3.0), 6: (1.0, 3.0), 9: (2.0, 3.0), 10: (3.0, 3.0), 7: (4.6, 3.0),
      4: (0.0, 2.0), 3: (1.2, 2.0), 5: (3.0, 2.0), 2: (0.6, 1.0), 1: (1.6, 0.0)}
assert all(AT[x][1] < AT[y][1] for x, y in COVER)

NODE = {JOIN: (1.5, 3.0), A: (0.0, 1.5), B: (3.0, 1.5), MEET: (1.5, 0.0)}
assert set(NODE) == set(MAXIMUM)
HASSE = [(MEET, A), (MEET, B), (A, JOIN), (B, JOIN)]
assert all(prec(p, q) for p, q in HASSE)


def tex(s):
    return r"\{" + ", ".join(map(str, sorted(s))) + r"\}"


ALT = ("Two panels. Left: the numbers 1 to 10 as a Hasse diagram, with 1 at the bottom, 2 above it, then 4, 3 and 5, "
       "and the top row 8, 6, 9, 10, 7. Round rings in one color mark A, the numbers 5, 6, 7, 8 and 9. Square frames "
       "in a second color mark B, the numbers 4, 6, 7, 9 and 10, so 6, 7 and 9 have both marks. Right: four sets "
       "in a square standing on a corner. At the top is 6, 7, 8, 9, 10, the join of A and B. At the left is A and "
       "at the right is B. At the bottom is 4, 5, 6, 7, 9, the meet. Lines join the bottom to A and B, and A and B "
       "to the top.")


@figure("d13-dlw-swap", size=(5.3, 2.5), panels=2, aspect="equal", alt=ALT)
def swap(left, right):
    for x, y in sorted(COVER):
        left.segment(AT[x], AT[y], color="muted", width=0.6)
    for x in A:
        left.circle(AT[x], 0.2, color="series1", width=1.0)
    for x in B:
        px, py = AT[x]
        left.rounded_rect(px - 0.3, py - 0.3, px + 0.3, py + 0.3, 0.04, color="series2", width=1.0)
    for x, p in AT.items():
        left.point(p, label=str(x), pos="right" if x == 3 else "below" if AT[x][1] < 3 else "above", r=1.8,
                   gap=4.0 if x == 3 else 7.0)
    for p, q in HASSE:
        right.segment(NODE[p], NODE[q], color="ink", width=0.6)
    name = {JOIN: r"A \vee B", A: "A", B: "B", MEET: r"A \wedge B"}
    for s, p in NODE.items():
        right.point(p, r=2.2)
        if s in (JOIN, MEET):
            right.label(p, name[s] + " = " + tex(s), pos="above" if s == JOIN else "below", size="scriptsize")
        else:
            side = "left" if s == A else "right"
            right.label(p, name[s], pos=side, size="footnotesize")
            right.label(p, tex(s), pos="below " + side, size="scriptsize", gap=6.0)
