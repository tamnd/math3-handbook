"""T1, Chapter 9, fig:dio-berggren-tree. The first three levels of the tree of primitive Pythagorean triples.

The three maps of Berggren's tree send (a, b, c) to
  A: (a - 2b + 2c, 2a - b + 2c, 2a - 2b + 3c),
  B: (a + 2b + 2c, 2a + b + 2c, 2a + 2b + 3c),
  C: (-a + 2b + 2c, -2a + b + 2c, -2a + 2b + 3c).
The program applies them to (3, 4, 5) and to its children, and checks that the 13 triples are primitive and
distinct.
"""

import math

from mhb.figlib import FULL, figure


def kids(t):
    a, b, c = t
    return [(a - 2 * b + 2 * c, 2 * a - b + 2 * c, 2 * a - 2 * b + 3 * c),
            (a + 2 * b + 2 * c, 2 * a + b + 2 * c, 2 * a + 2 * b + 3 * c),
            (-a + 2 * b + 2 * c, -2 * a + b + 2 * c, -2 * a + 2 * b + 3 * c)]


ROOT = (3, 4, 5)
L1 = kids(ROOT)
L2 = [k for t in L1 for k in kids(t)]
ALLT = [ROOT] + L1 + L2
assert L1 == [(5, 12, 13), (21, 20, 29), (15, 8, 17)]
assert all(a * a + b * b == c * c and math.gcd(a, b) == 1 for a, b, c in ALLT) and len(set(ALLT)) == 13

ALT = ("A tree with three levels. The root is (3, 4, 5). Its three children, by the maps A, B and C, are "
       "(5, 12, 13), (21, 20, 29) and (15, 8, 17). The nine grandchildren are " +
       ", ".join(f"({a}, {b}, {c})" for a, b, c in L2) + ".")


def name(t):
    return f"({t[0]}, {t[1]}, {t[2]})"


@figure("t1-dio-berggren-tree", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.6, 8.6, -0.35, 2.35)
    x1 = [1, 4, 7]
    x2 = [i for i in range(9)]
    c.text((4, 2.1), name(ROOT), size="scriptsize")
    for i, t in enumerate(L1):
        c.segment((4, 1.95), (x1[i], 1.2), color="muted", width=0.5)
        c.text(((4 + x1[i]) / 2, 1.6), "ABC"[i], pos="left" if i == 0 else "right" if i == 2 else "right",
               size="scriptsize", color="accent")
        c.text((x1[i], 1.05), name(t), size="scriptsize")
        for j in range(3):
            k = 3 * i + j
            c.segment((x1[i], 0.9), (x2[k], 0.25), color="muted", width=0.5)
            c.text((x2[k], 0.08), name(L2[k]), size="tiny")
