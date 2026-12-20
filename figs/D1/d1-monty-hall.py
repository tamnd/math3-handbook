"""D1, Chapter 15, fig:monty-hall. The Monty Hall game when you first choose door 1.

The tree splits by the place of the car, then by the door that the host opens. The method: the program builds the
four leaves with their probabilities from the rules of the host (a door with a goat that you did not choose, at random
if there are two), checks that they add up to 1, that switching wins with the probability 2/3, and that given an open
door 3 the car is behind door 2 with the probability 2/3.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure, style

LEAVES = []
for car in (1, 2, 3):
    opens = [d for d in (2, 3) if d != car]
    for d in opens:
        LEAVES.append((car, d, F(1, 3) / len(opens)))
assert sum(p for _, _, p in LEAVES) == 1
assert sum(p for car, _, p in LEAVES if car != 1) == F(2, 3)
assert sum(p for car, d, p in LEAVES if d == 3 and car == 2) / sum(p for _, d, p in LEAVES if d == 3) == F(2, 3)

ROOT = (0.0, 0.0)
MID = {1: (1.8, 1.0), 2: (1.8, -0.25), 3: (1.8, -1.15)}
END_Y = {(1, 2): 1.45, (1, 3): 0.6, (2, 3): -0.25, (3, 2): -1.15}

ALT = ("A tree that grows to the right. From the root, three edges with 1/3 go to 'car behind 1', 'car behind 2' and "
       "'car behind 3'. From car behind 1, edges with 1/2 go to 'host opens 2' and 'host opens 3', each a leaf of "
       "probability 1/6 where staying wins. From car behind 2, an edge with 1 goes to 'host opens 3'; from car behind "
       "3, an edge with 1 goes to 'host opens 2'. These two leaves have probability 1/3 each, and switching wins there.")


def frac(x):
    return "1" if x == 1 else rf"\tfrac{{{x.numerator}}}{{{x.denominator}}}"


@figure("d1-monty-hall", size=(WIDE, 2.2), alt=ALT)
def monty(c):
    c.point(ROOT, r=1.8)
    for car, m in MID.items():
        c.segment(ROOT, m, width=style.VECTOR)
        c.label(((ROOT[0] + m[0]) / 2, (ROOT[1] + m[1]) / 2), frac(F(1, 3)), pos="above", size="footnotesize")
        c.point(m, r=1.8)
        # a branch that comes steeply down to m would cross a centred name, so that name goes to the right
        c.text((m[0], m[1]), f"car {car}", pos="above right" if m[1] < ROOT[1] - 0.5 else "above",
               size="footnotesize", gap=3.5)
    for car, d, p in LEAVES:
        m = MID[car]
        e = (3.6, END_Y[(car, d)])
        win = car != 1
        c.segment(m, e, width=style.CURVE if win else style.VECTOR, color="accent" if win else "ink")
        if e[1] != m[1]:
            c.label(((m[0] + e[0]) / 2, (m[1] + e[1]) / 2), frac(F(1, len([x for x in LEAVES if x[0] == car]))),
                    pos="above" if e[1] > m[1] else "below", size="footnotesize")
        else:
            c.label(((m[0] + e[0]) / 2, m[1]), "1", pos="above", size="footnotesize")
        c.point(e, r=1.8, color="accent" if win else "ink")
        c.text((e[0] + 0.1, e[1]), f"opens {d}", pos="right", size="footnotesize")
        c.label((e[0] + 1.15, e[1]), frac(p), pos="right", size="footnotesize")
        c.text((e[0] + 1.6, e[1]), "switch wins" if win else "stay wins", pos="right", size="footnotesize",
               color="accent" if win else "muted")
    c.text((1.8, 1.75), "car behind", pos="center", size="footnotesize", color="muted")
    c.text((3.6, 1.75), "host", pos="center", size="footnotesize", color="muted")
