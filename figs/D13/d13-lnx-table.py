"""D13, Chapter 2, fig:lnx-table. The down-sets of the product of chains with 2 and 3 elements (a_1 < a_2 < a_3,
b_1 < b_2 < b_3, and a_i < b_i), each with its number of linear extensions. The down-set with i elements of the chain
a and j elements of the chain b is the point (i, j), with i >= j. Checked: the ten down-sets are all the down-sets of
the poset, the counts follow the rule of alg:lnx-count, and the top count is 5, the Catalan number C_3."""

from itertools import combinations

from mhb.figlib import figure

ELEMS = [("a", 1), ("a", 2), ("a", 3), ("b", 1), ("b", 2), ("b", 3)]


def less(x, y):
    """The strict order: same letter and smaller index, or a_i below b_j with i <= j."""
    if x == y:
        return False
    if x[0] == y[0]:
        return x[1] < y[1]
    return x[0] == "a" and x[1] <= y[1]


def is_down(s):
    return all(y in s for x in s for y in ELEMS if less(y, x))


DOWN = [set(s) for k in range(7) for s in combinations(ELEMS, k) if is_down(set(s))]
POINTS = sorted((sum(1 for x in s if x[0] == "a"), sum(1 for x in s if x[0] == "b")) for s in DOWN)
assert POINTS == sorted((i, j) for i in range(4) for j in range(4) if i >= j) and len(POINTS) == 10


def e(s):
    """The number of linear extensions of the down-set s, by the rule over its maximal elements."""
    if not s:
        return 1
    return sum(e(s - {x}) for x in s if not any(less(x, y) for y in s))


COUNT = {}
for s in DOWN:
    COUNT[(sum(1 for x in s if x[0] == "a"), sum(1 for x in s if x[0] == "b"))] = e(frozenset(s))
assert COUNT == {(0, 0): 1, (1, 0): 1, (2, 0): 1, (3, 0): 1, (1, 1): 1, (2, 1): 2, (3, 1): 3, (2, 2): 2,
                 (3, 2): 5, (3, 3): 5}
for (i, j), v in COUNT.items():
    if (i, j) != (0, 0):
        assert v == COUNT.get((i - 1, j), 0) * (i - 1 >= j) + COUNT.get((i, j - 1), 0) * (j >= 1)


def at(i, j):
    return (i - j, i + j)


ALT = ("Ten circles in a diamond-like shape, each with a number, joined by lines that go up to the right (add the next "
       "element of the chain a) or up to the left (add the next element of the chain b). From the bottom: 1 for the "
       "empty set; 1 for a_1; 1 for a_1 a_2 and 1 for a_1 b_1; then 1, 2 for a_1 a_2 a_3 and a_1 a_2 b_1; then 3 and 2; "
       "then 5; and 5 at the top for the whole poset. Each number is the sum of the numbers of the circles just below "
       "it.")


@figure("d13-lnx-table", size=(2.6, 2.6), aspect="equal", alt=ALT)
def table(c):
    for (i, j) in COUNT:
        for (di, dj) in ((1, 0), (0, 1)):
            q = (i + di, j + dj)
            if q in COUNT:
                c.segment(at(i, j), at(*q), color="series1" if di else "series2", width=0.8)
    for (i, j), v in COUNT.items():
        x, y = at(i, j)
        c.circle((x, y), 0.32, color="ink", width=0.5, fill="white")
        c.text((x, y), str(v), size="footnotesize")
    c.text((2.6, 1.0), "add a", size="scriptsize", color="series1")
    c.text((-0.9, 3.0), "add b", size="scriptsize", color="series2")
