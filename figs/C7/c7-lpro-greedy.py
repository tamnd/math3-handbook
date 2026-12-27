"""C7, Chapter 10, fig:lpro-greedy. The greedy algorithm on five single sets and one large set.

The program runs the greedy algorithm with exact fractions and checks the order 5, 4, 3, 2, 1, the costs for each new
element, the sum 137 and that the large set alone costs 61."""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure, tint

SETS = [({i}, 60 // i) for i in range(1, 6)] + [({1, 2, 3, 4, 5}, 61)]
new, steps = {1, 2, 3, 4, 5}, []
while new:
    rate = [(Q(c, len(S & new)), i) for i, (S, c) in enumerate(SETS) if S & new]
    best = min(rate)
    assert [r for r, _ in rate].count(best[0]) == 1
    steps.append((set(new), best[1] + 1, best[0], next(r for r, i in rate if i == 5)))
    new -= SETS[best[1]][0]
assert [s[1] for s in steps] == [5, 4, 3, 2, 1] and sum(s[2] for s in steps) == 137
assert [f"{float(s[3]):.2f}" for s in steps] == ["12.20", "15.25", "20.33", "30.50", "61.00"]

ALT = ("Five rows, one for each step, with the elements 1 to 5 as circles. The columns on the right give the cost of the "
       "best single set and the cost of the large set for each new element. Step 1: all five elements are new, 12 "
       "against 12.20, and the element 5 is taken. Step 2: four are new, 15 against 15.25, and 4 is taken. Step 3: 20 "
       "against 20.33, and 3 is taken. Step 4: 30 against 30.50, and 2 is taken. Step 5: 60 against 61.00, and 1 is "
       "taken. Covered elements are small gray dots, and the element taken in a step is filled.")


@figure("c7-lpro-greedy", size=(FULL, 2.3), alt=ALT)
def greedy(c):
    c.text((0, 0.95), "step", pos="center", size="footnotesize")
    c.text((3, 0.95), "elements", pos="center", size="footnotesize")
    c.text((7.4, 0.95), "best single set", pos="center", size="footnotesize")
    c.text((10.6, 0.95), "large set, for each new one", pos="center", size="footnotesize")
    for n, (left, took, single, large) in enumerate(steps):
        y = -0.95 * n
        c.label((0, y), str(n + 1), pos="center")
        for e in range(1, 6):
            if e in left:
                c.circle((e, y), 0.34, color="ink", width=0.8, fill=tint("accent", 0.45) if e == took else "white")
                c.label((e, y), str(e), pos="center")
            else:
                c.point((e, y), r=1.4, color="muted")
        c.label((7.4, y), str(single), pos="center", color="accent")
        c.label((10.6, y), rf"61/{len(left)} = {float(large):.2f}" if len(left) > 1 else "61", pos="center")
