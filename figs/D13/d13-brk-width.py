"""D13, Chapter 5, fig:brk-width. The lattice of down-sets of the zigzag Z (a < b, c < b, c < d) inside the grid
{0, 1, 2} x {0, 1, 2}: the down-set D goes to the point (|D & {a, b}|, |D & {c, d}|), for the chain partition
{a, b}, {c, d}. Checked: the eight down-sets go to eight different points, D is a subset of E exactly when the point
of D is below and to the left of the point of E, and the only grid point that is missed is (2, 0)."""

from itertools import combinations

from mhb.figlib import figure

ELEMS = "abcd"
BELOW = {"a": "", "b": "ac", "c": "", "d": "c"}


def is_down(s):
    return all(y in s for x in s for y in BELOW[x])


DOWN = [frozenset(s) for k in range(5) for s in combinations(ELEMS, k) if is_down(s)]


def g(d):
    return (len(d & {"a", "b"}), len(d & {"c", "d"}))


assert len({g(d) for d in DOWN}) == 8
assert all((d <= e) == (g(d)[0] <= g(e)[0] and g(d)[1] <= g(e)[1]) for d in DOWN for e in DOWN)
MISSED = [(i, j) for i in range(3) for j in range(3) if (i, j) not in {g(d) for d in DOWN}]
assert MISSED == [(2, 0)]

S = 1.1


def at(i, j):
    return (S * i, S * j)


def name(d):
    if not d:
        return r"\varnothing"
    return r"\{" + ", ".join(sorted(d)) + r"\}"


ALT = ("A square grid of three by three points. The horizontal axis counts the elements of a down-set among a and b, "
       "the vertical axis counts those among c and d. Eight points are filled and labelled with down-sets: the empty "
       "set at (0, 0), {a} at (1, 0), {c} at (0, 1), {a, c} at (1, 1), {c, d} at (0, 2), {a, c, d} at (1, 2), "
       "{a, b, c} at (2, 1) and {a, b, c, d} at (2, 2). The point (2, 0) is an open circle.")


@figure("d13-brk-width", size=(3.2, 2.6), aspect="equal", alt=ALT)
def draw(c):
    for k in range(3):
        c.segment(at(0, k), at(2, k), width=0.5, color="light")
        c.segment(at(k, 0), at(k, 2), width=0.5, color="light")
    for k in range(3):
        c.label((S * k, -0.12), str(k), pos="below", size="scriptsize")
        c.label((-0.12, S * k), str(k), pos="left", size="scriptsize")
    c.label((S, -0.5), r"\lvert D \cap \{a, b\} \rvert", pos="below", size="scriptsize")
    c.label((-0.45, S), r"\lvert D \cap \{c, d\} \rvert", pos="left", size="scriptsize")
    for i, j in MISSED:
        c.point(at(i, j), hollow=True, r=2.0)
    for d in DOWN:
        c.point(at(*g(d)), label=name(d), pos="above right", r=2.0, size="scriptsize", halo=True)
