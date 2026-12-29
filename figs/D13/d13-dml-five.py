"""D13, Chapter 4, fig:dml-five. The five lattices with five elements: a chain, a square with a new top, a square
with a new bottom, the pentagon N_5 and the diamond M_3. Checked: each order is a lattice, the five are pairwise
not isomorphic, the lines are the cover relations, and b is incomparable to a and c in N_5."""

from itertools import permutations

from mhb.figlib import FULL, figure

# Elements 0 (bottom) to 4 (top); each lattice is given by its cover relations.
LATTICES = [
    ("", [(0, 1), (1, 2), (2, 3), (3, 4)]),
    ("", [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]),
    ("", [(0, 1), (1, 2), (1, 3), (2, 4), (3, 4)]),
    ("N_5", [(0, 1), (1, 2), (2, 4), (0, 3), (3, 4)]),
    ("M_3", [(0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (3, 4)]),
]


def order(covers):
    le = {(x, x) for x in range(5)} | set(covers)
    while True:
        new = {(a, d) for a, b in le for b2, d in le if b == b2} - le
        if not new:
            return le
        le |= new


def bound(le, x, y, up):
    """The join (up) or the meet of x and y, or None if it does not exist."""
    if up:
        cand = [z for z in range(5) if (x, z) in le and (y, z) in le]
        best = [z for z in cand if all((z, w) in le for w in cand)]
    else:
        cand = [z for z in range(5) if (z, x) in le and (z, y) in le]
        best = [z for z in cand if all((w, z) in le for w in cand)]
    return best[0] if len(best) == 1 else None


ORDERS = [order(cv) for _, cv in LATTICES]
for le, (_, cv) in zip(ORDERS, LATTICES):
    assert all(bound(le, x, y, True) is not None and bound(le, x, y, False) is not None
               for x in range(5) for y in range(5))
    cov = {(a, b) for a, b in le if a != b and not any((a, z) in le and (z, b) in le and z not in (a, b)
                                                      for z in range(5))}
    assert cov == set(cv)
for i in range(5):
    for j in range(i):
        assert not any({(p[a], p[b]) for a, b in ORDERS[i]} == ORDERS[j] for p in permutations(range(5)))

# The names of N_5 in the text: 0 < a < c < 1 and b.
N5 = ORDERS[3]
assert (1, 2) in N5 and (1, 3) not in N5 and (3, 1) not in N5 and (2, 3) not in N5 and (3, 2) not in N5

AT = [
    {0: (0, 0), 1: (0, 0.75), 2: (0, 1.5), 3: (0, 2.25), 4: (0, 3.0)},
    {0: (0, 0.3), 1: (-0.7, 1.1), 2: (0.7, 1.1), 3: (0, 1.9), 4: (0, 2.8)},
    {0: (0, 0.2), 1: (0, 1.1), 2: (-0.7, 1.9), 3: (0.7, 1.9), 4: (0, 2.7)},
    {0: (0, 0.3), 1: (-0.7, 1.15), 2: (-0.7, 2.0), 3: (0.8, 1.6), 4: (0, 2.85)},
    {0: (0, 0.5), 1: (-0.8, 1.5), 2: (0, 1.5), 3: (0.8, 1.5), 4: (0, 2.5)},
]
N5_LAB = {0: r"\hat{0}", 1: "a", 2: "c", 3: "b", 4: r"\hat{1}"}

ALT = ("Five Hasse diagrams side by side, each with five dots. First a chain of five dots. Then a square with one extra "
       "dot on top. Then a square standing on one extra dot at the bottom. Then the pentagon N_5: on the left a chain "
       "from the bottom through a and c to the top, on the right one dot b joined to the bottom and the top. Last the "
       "diamond M_3, with three dots in the middle row.")


@figure("d13-dml-five", size=(FULL, 1.9), aspect="equal", alt=ALT)
def draw(c):
    for k, ((name, cv), at) in enumerate(zip(LATTICES, AT)):
        dx = 2.4 * k
        for a, b in cv:
            c.segment((at[a][0] + dx, at[a][1]), (at[b][0] + dx, at[b][1]), width=0.6)
        for x, (px, py) in at.items():
            if k == 3:
                c.point((px + dx, py), label=N5_LAB[x], pos="right" if x == 3 else "left", r=2.0, color="accent",
                        lcolor="ink", size="footnotesize")
            else:
                c.point((px + dx, py), r=2.0, color="accent")
        if name:
            c.label((dx, -0.35), name, pos="below")
