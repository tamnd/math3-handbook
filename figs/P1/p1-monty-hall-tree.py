"""P1, Chapter 2, fig:cp-monty-hall-tree. The three doors as a tree, when you pick door 1.

The first level is the door of the car, each with probability 1/3. The second level is the door that the host
opens: a door other than yours and other than the car, at random when he has a choice. The leaves with "opens 3" are
in the accent colour. The program builds the four leaves, checks that they add up to 1, and checks that the car is
behind door 2 with probability 2/3 given that the host opens door 3.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure, style, tint

PICK = 1
LEAVES = []
for car in (1, 2, 3):
    opens = [d for d in (1, 2, 3) if d != PICK and d != car]
    for d in opens:
        LEAVES.append((car, d, Fr(1, 3) * Fr(1, len(opens))))
assert sum(p for _, _, p in LEAVES) == 1
p3 = sum(p for _, d, p in LEAVES if d == 3)
assert sum(p for car, d, p in LEAVES if d == 3 and car == 2) / p3 == Fr(2, 3)

ALT = ("A tree from left to right. From the root three branches, each one third: car behind door 1, 2 or 3. From car "
       "1 two branches, each one half: the host opens door 2, leaf one sixth, or door 3, leaf one sixth. From car 2 "
       "one branch with probability 1: opens 3, leaf one third. From car 3 one branch: opens 2, leaf one third. The "
       "two leaves with opens 3 are highlighted.")


def node(c, p, text, accent=False, w=1.25):
    h = 0.42
    c.rounded_rect(p[0] - w / 2, p[1] - h / 2, p[0] + w / 2, p[1] + h / 2, 0.08,
                   color="accent" if accent else "ink", width=style.CURVE if accent else style.VECTOR,
                   fill=tint("accent", 0.85) if accent else "white")
    c.text(p, text, size="footnotesize")


def frac(p):
    return rf"\tfrac{{{p.numerator}}}{{{p.denominator}}}"


@figure("p1-monty-hall-tree", size=(4.8, 2.4), alt=ALT)
def tree(c):
    root = (0, 0)
    cars = {1: (2.2, 1.35), 2: (2.2, 0), 3: (2.2, -1.35)}
    c.point(root)
    for car, q in cars.items():
        c.segment(root, (q[0] - 0.63, q[1]))
        c.label(((root[0] + q[0] - 0.63) / 2, q[1] / 2), r"\tfrac13", pos="above" if car == 1 else "below" if car == 3 else "above",
                size="footnotesize")
        node(c, q, f"car {car}")
    ys = [1.85, 0.85, 0.0, -1.35]
    for (car, d, p), y in zip(LEAVES, ys):
        q = cars[car]
        leaf = (4.9, y)
        c.segment((q[0] + 0.63, q[1]), (leaf[0] - 0.63, leaf[1]))
        n = sum(1 for cc, _, _ in LEAVES if cc == car)
        c.label(((q[0] + leaf[0]) / 2, (q[1] + leaf[1]) / 2), r"\tfrac12" if n == 2 else "1",
                pos="above" if y >= q[1] else "below", size="footnotesize")
        node(c, leaf, f"opens {d}", accent=(d == 3))
        c.label((leaf[0] + 0.7, leaf[1]), frac(p), pos="right", size="footnotesize",
                color="accent" if d == 3 else "ink")
