"""A7, Chapter 8, fig:acmp-metric. The distance on Z for the ideal (5), as a tree with integers as leaves.

The floors are Z, the classes modulo 5, the classes modulo 25, and the leaves. The distance of two leaves is
2^(-n), n the largest exponent with 5^n | a - b. The program checks that n is the floor where their paths meet.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, tint

LEAVES = [0, 25, 50, 5, 30, 55, 2, 27, 52, 7, 32, 57]


def order(d):
    n = 0
    while d % 5 ** (n + 1) == 0:
        n += 1
    return n


def meet(a, b):
    """The lowest floor where the paths of the leaves a and b meet: 0 for Z, 1 modulo 5, 2 modulo 25."""
    return max(n for n in range(3) if a % 5 ** n == b % 5 ** n)


assert all(order(a - b) == meet(a, b) for a, b in combinations(LEAVES, 2))   # no two of them agree modulo 125
assert {order(a - b) for a, b in combinations(LEAVES, 2)} == {0, 1, 2}

ALT = ("A tree with four floors. At the top is Z, below it the classes 0 and 2 modulo 5, then the classes 0, 5, 2 and 7 "
       "modulo 25, and then twelve integers: 0, 25, 50, then 5, 30, 55, then 2, 27, 52, then 7, 32, 57. On the right are the "
       "distances 1, 1/2 and 1/4 of two leaves whose paths meet on the first, second and third floor.")
COL = "accent"
STEP, H = 0.33, 0.62


@figure("a7-acmp-metric", size=(FULL * 0.95, 2.4), alt=ALT)
def metric(c):
    xs = {a: i * STEP + (i // 3) * 0.12 for i, a in enumerate(LEAVES)}
    mean = lambda group: sum(xs[a] for a in group) / len(group)
    floors = [{0: mean(LEAVES)}]
    for q in (5, 25):
        floors.append({r: mean([a for a in LEAVES if a % q == r]) for r in dict.fromkeys(a % q for a in LEAVES)})
    floors.append(xs)
    for n in range(3):
        for a, x in floors[n + 1].items():
            up = floors[n][a % 5 ** n]
            c.segment((up, -n * H), (x, -(n + 1) * H), color=tint(COL, 0.35), width=0.8)
    c.point((floors[0][0], 0), r"\mathbb{Z}", pos="above", color=COL, size="footnotesize", r=2.2)
    mid = floors[0][0]
    for n in (1, 2):
        for r, x in floors[n].items():
            c.point((x, -n * H), str(r), pos="above left" if x < floors[n - 1][r % 5 ** (n - 1)] else "above right",
                    color=COL, size="footnotesize", r=2.2)
    for a, x in xs.items():
        c.point((x, -3 * H), str(a), pos="below", color=COL, size="footnotesize", r=1.7)
    right, left = max(xs.values()) + 0.55, -0.75
    for n, (words, d) in enumerate([("", "1"), ("mod 5", r"\tfrac12"), ("mod 25", r"\tfrac14")]):
        if words:
            c.text((left, -n * H), words, pos="center", size="footnotesize", color="muted")
        c.label((right, -n * H), f"d = {d}", pos="center", size="footnotesize")
