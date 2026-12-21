"""A8, Chapter 3, fig:chor-sym-alt. The characters of V (x) V, S^2 V and Lambda^2 V for the standard V of S_4.

The program computes chi(g) = (fixed points of g) - 1 and chi(g^2) for each of the 24 permutations, then
chi^2, (chi(g)^2 + chi(g^2)) / 2 and (chi(g)^2 - chi(g^2)) / 2. It checks that they are constant on classes with the
values 9, 1, 1, 0, 1; 6, 2, 2, 0, 0 and 3, -1, -1, 0, 1, that the last two add up to the first, and that the norms
are 4, 3 and 1, so that Lambda^2 V is irreducible.
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure

PERMS = [dict(zip((1, 2, 3, 4), p)) for p in itertools.permutations((1, 2, 3, 4))]


def cycle_type(g):
    seen, out = set(), []
    for i in (1, 2, 3, 4):
        if i not in seen:
            n, j = 0, i
            while j not in seen:
                seen.add(j)
                j = g[j]
                n += 1
            out.append(n)
    return tuple(sorted(out, reverse=True))


TYPES = [(1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,)]
NAMES = ["1", r"(1\ 2)", r"(1\ 2)(3\ 4)", r"(1\ 2\ 3)", r"(1\ 2\ 3\ 4)"]


def chi(g):
    return sum(1 for i in g if g[i] == i) - 1


def square(g):
    return {i: g[g[i]] for i in g}


ROWS = {"tensor": {}, "sym": {}, "alt": {}}
for g in PERMS:
    t = TYPES.index(cycle_type(g))
    a, b = chi(g), chi(square(g))
    for key, v in (("tensor", a * a), ("sym", Fraction(a * a + b, 2)), ("alt", Fraction(a * a - b, 2))):
        assert ROWS[key].setdefault(t, v) == v
VALUES = {k: [int(ROWS[k][t]) for t in range(5)] for k in ROWS}
assert VALUES == {"tensor": [9, 1, 1, 0, 1], "sym": [6, 2, 2, 0, 0], "alt": [3, -1, -1, 0, 1]}
assert all(VALUES["sym"][t] + VALUES["alt"][t] == VALUES["tensor"][t] for t in range(5))
SIZES = [sum(1 for g in PERMS if cycle_type(g) == ty) for ty in TYPES]
assert SIZES == [1, 6, 3, 8, 6]
norms = {k: Fraction(sum(s * v * v for s, v in zip(SIZES, VALUES[k])), 24) for k in VALUES}
assert norms == {"tensor": 4, "sym": 3, "alt": 1}

ALT = ("Grouped bars over the five classes of S 4, three bars per class, in three colors with a key: V tensor V, "
       "S 2 V and Lambda 2 V. The heights are 9, 6, 3 at the identity; 1, 2, minus 1 at a transposition; 1, 2, "
       "minus 1 at a double transposition; 0, 0, 0 at a 3 cycle; 1, 0, 1 at a 4 cycle. Each value is printed at "
       "the end of its bar.")

SERIES = [("tensor", "series1", r"V \otimes V"), ("sym", "series2", r"S^2 V"), ("alt", "series3", r"\Lambda^2 V")]
Y = 0.25  # height of one unit of character value


@figure("a8-chor-sym-alt", size=(FULL, 2.3), alt=ALT)
def sym_alt(c):
    w = 0.32
    c.segment((-0.4, 0), (5 * 1.55 - 0.2, 0), color="ink", width=0.6)
    for t in range(5):
        x0 = 1.55 * t + 0.35
        for j, (key, col, _) in enumerate(SERIES):
            v = VALUES[key][t]
            x = x0 + (j - 1) * (w + 0.05)
            if v:
                c.polygon([(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, Y * v), (x - w / 2, Y * v)],
                          fill=f"{col}!35", color=col, width=0.5)
            c.label((x, Y * v), str(v), pos="above" if v >= 0 else "below", size="scriptsize")
        c.label((x0, -0.75), NAMES[t], pos="center", size="scriptsize")
    for j, (_, col, name) in enumerate(SERIES):
        y = 2.2 - 0.38 * j
        c.polygon([(6.3, y - 0.11), (6.52, y - 0.11), (6.52, y + 0.11), (6.3, y + 0.11)], fill=f"{col}!35",
                  color=col, width=0.5)
        c.label((6.6, y), name, pos="right", size="footnotesize")
