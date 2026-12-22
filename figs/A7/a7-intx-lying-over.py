"""A7, Chapter 5, fig:intx-lying-over. The fibres of Spec Z[sqrt(-5)] over Spec Z, drawn as columns.

The fibre over a prime p is Spec F_p[x]/(x^2 + 5). The program factors x^2 + 5 modulo p for p = 2, 3, 5, 7 and 11:
a double root over 2 and 5, two roots over 3 and 7, none over 11. So every column holds one or two points, and the
points of a column are maximal ideals, none inside another. Over (0) lies the one prime (0).
"""

from mhb.figlib import WIDE, figure, tint

PRIMES = [2, 3, 5, 7, 11]


def roots(p):
    return [r for r in range(p) if (r * r + 5) % p == 0]


ROOTS = {p: roots(p) for p in PRIMES}
assert ROOTS == {2: [1], 3: [1, 2], 5: [0], 7: [3, 4], 11: []}
assert all(len(ROOTS[p]) in (0, 1, 2) for p in PRIMES)   # no column is empty: 0 roots means one inert prime (p)
NAMES = {2: [r"(2, 1 + \sqrt{-5})"], 3: [r"(3, 1 + \sqrt{-5})", r"(3, 1 - \sqrt{-5})"], 5: [r"(\sqrt{-5})"],
         7: [r"(7, 3 + \sqrt{-5})", r"(7, 3 - \sqrt{-5})"], 11: ["(11)"]}
assert all(len(NAMES[p]) == max(1, len(ROOTS[p])) for p in PRIMES)

ALT = ("A horizontal line Spec Z below, and above it the points of Spec Z[sqrt(-5)] in columns, with a small hollow "
       "generic point (0) at the left of each. "
       "Above 2, 5 and 11 one point, the one above 11 large and hollow; above 3 and 7 two points stacked in a column. Each point is labeled with its "
       "prime ideal, and thin vertical lines join each column to its prime of Z.")

COL = "accent"


@figure("a7-intx-lying-over", size=(WIDE * 1.1, 2.1), alt=ALT)
def lying_over(c):
    c.segment((-0.4, 0.0), (6.2, 0.0), color=tint(COL, 0.45), width=2.0)
    c.label((6.2, 0.0), r"\operatorname{Spec}\mathbb{Z}", pos="right", size="footnotesize")
    c.label((6.2, 1.25), r"\operatorname{Spec}\mathbb{Z}[\sqrt{-5}]", pos="right", size="footnotesize")
    c.point((-0.1, 0.0), "(0)", pos="below", color=COL, hollow=True)
    c.point((-0.1, 1.25), "(0)", pos="above", color=COL, hollow=True)
    for i, p in enumerate(PRIMES):
        x = 0.7 + 1.2 * i
        c.point((x, 0.0), str(p), pos="below", color=COL)
        c.segment((x, 0.2), (x, 2.3), color=tint(COL, 0.7), width=0.6)
        ys = [1.25] if len(NAMES[p]) == 1 else [1.9, 0.6]
        for y, name in zip(ys, NAMES[p]):
            c.point((x, y), color=COL, hollow=not ROOTS[p], r=3.0 if not ROOTS[p] else 1.7)
            c.label((x + 0.06, y), name, pos="right", size="scriptsize", halo=True)
