"""P1, Chapter 9, fig:gf-branching-tree. A family tree of a branching process with the offspring law (1/4, 1/4, 1/2).

Generation n is the column x = n. The tree is fixed by hand: each man has 0, 1 or 2 sons, the values of the law. The
program checks the generation sizes 1, 2, 3, 3, 4, 6 and colours each edge by whether its line reaches generation 5.
"""

from mhb.figlib import FULL, figure, style

# CHILDREN[n][i] is the number of sons of man i of generation n, in order from top to bottom.
CHILDREN = [[2], [2, 1], [0, 2, 1], [2, 0, 2], [2, 2, 0, 2]]
SIZES = [1]
for gen in CHILDREN:
    assert len(gen) == SIZES[-1] and all(c in (0, 1, 2) for c in gen)
    SIZES.append(sum(gen))
assert SIZES == [1, 2, 3, 3, 4, 6]

# parent[n][j] is the index in generation n - 1 of the father of man j of generation n.
PARENT = [[]]
for gen in CHILDREN:
    PARENT.append([i for i, c in enumerate(gen) for _ in range(c)])

# alive[n][i]: the line of man i of generation n reaches generation 5.
ALIVE = [[True] * SIZES[5]]
for n in range(4, -1, -1):
    ALIVE.insert(0, [any(ALIVE[0][j] for j, p in enumerate(PARENT[n + 1]) if p == i) for i in range(SIZES[n])])
assert ALIVE[2] == [False, True, True] and ALIVE[3] == [True, False, True] and ALIVE[4] == [True, True, False, True]

# Heights: the men of generation 5 and the men with no sons are leaves, spaced evenly; a father sits at the mean
# of his sons.
Y = [[0.0] * s for s in SIZES]
leaf = 0


def place(n, i):
    global leaf
    sons = [j for j, p in enumerate(PARENT[n + 1]) if p == i] if n < 5 else []
    if not sons:
        Y[n][i] = -leaf
        leaf += 1
        return
    for j in sons:
        place(n + 1, j)
    Y[n][i] = sum(Y[n + 1][j] for j in sons) / len(sons)


place(0, 0)
assert leaf == 9  # 6 men of generation 5 and 3 men with no sons

ALT = ("A tree that grows from one dot on the left to six dots on the right over five generations. Three branches "
       "stop early and are grey; the other branches reach the right edge in the accent colour. Under each column "
       "is the size of the generation: 1, 2, 3, 3, 4, 6.")


@figure("p1-branching-tree", size=(FULL, 2.0), aspect="auto", alt=ALT)
def tree(c):
    for n in range(1, 6):
        for j, p in enumerate(PARENT[n]):
            on = ALIVE[n][j]
            c.segment((n - 1, Y[n - 1][p]), (n, Y[n][j]), color="accent" if on else "light",
                      width=style.CURVE if on else style.VECTOR)
    for n in range(6):
        for i in range(SIZES[n]):
            c.point((n, Y[n][i]), color="accent" if ALIVE[n][i] else "muted", r=1.6)
        c.label((n, -9.0), rf"Z_{n} = {SIZES[n]}", pos="center", size="scriptsize")
