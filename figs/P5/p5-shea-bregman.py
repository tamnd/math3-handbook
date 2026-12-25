"""P5, Chapter 3, fig:shea-bregman. Five persons and five seats, and the free seats of person 3 in six orders.

Person i may use the seats i - 1, i and i + 1. The program checks the drawn matching, finds the rows that own the seats of
person 3, and computes the number of free seats of person 3 in the six orders of these rows.
"""

import itertools

from mhb.figlib import FULL, figure, tint

SEATS = {i: [j for j in range(1, 6) if abs(i - j) <= 1] for i in range(1, 6)}
SIGMA = {1: 2, 2: 1, 3: 3, 4: 5, 5: 4}
assert sorted(SIGMA.values()) == [1, 2, 3, 4, 5] and all(SIGMA[i] in SEATS[i] for i in SEATS)
assert sum(all(s[i - 1] in SEATS[i] for i in SEATS) for s in itertools.permutations(range(1, 6))) == 8
OWNERS = [i for i in SIGMA if SIGMA[i] in SEATS[3]]
assert OWNERS == [1, 3, 5]
ORDERS = sorted(itertools.permutations(OWNERS), key=lambda t: t.index(3))
FREE = [sum(t.index(k) >= t.index(3) for k in OWNERS) for t in ORDERS]
assert FREE == [3, 3, 2, 2, 1, 1]

ALT = ("Left: five persons above and five seats below, with a line from each person to the seats that the person may "
       "use. Thick lines show one matching: 1 to 2, 2 to 1, 3 to 3, 4 to 5, 5 to 4. Right: the six orders of the "
       "persons 1, 3 and 5, one in each line, with the number of free seats of person 3: it is 3 if person 3 comes first, 2 if "
       "second, and 1 if last. Each number occurs twice.")


@figure("p5-shea-bregman", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def bregman(a, b):
    for i in SEATS:
        for j in SEATS[i]:
            if SIGMA[i] != j:
                a.segment((i, 1), (j, 0), color="muted", width=0.6)
    for i, j in SIGMA.items():
        a.segment((i, 1), (j, 0), color="accent", width=2)
    for i in SEATS:
        a.point((i, 1), str(i), pos="above", r=2.4)
        a.point((i, 0), str(i), pos="below", r=2.4)
    for r, (order, free) in enumerate(zip(ORDERS, FREE)):
        y = 5 - r
        for k, i in enumerate(order):
            b.polygon([(k, y), (k + 0.9, y), (k + 0.9, y + 0.78), (k, y + 0.78)],
                      fill=tint("accent", 0.55) if i == 3 else "white", color="ink", width=0.6)
            b.label((k + 0.45, y + 0.39), str(i), pos="center", size="footnotesize")
        b.label((3.15, y + 0.39), f"N_3 = {free}", pos="right", size="footnotesize")
    a.caption = "persons and seats"
    b.caption = "the turns of the rows 1, 3, 5"
