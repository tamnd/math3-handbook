"""C7, Chapter 5, fig:wmat-hungarian. The phase of person 4 in the Hungarian method.

The program carries out the phase, and checks the tight pairs, the prices and the pair that becomes tight next in each
panel."""

from mhb.figlib import FULL, figure, tint

COST = [[3, 1, 4, 2], [3, 3, 1, 4], [7, 2, 3, 1], [7, 1, 5, 3]]
R = range(4)
U, V, HAS = [1, 1, 1, 1], [0, 0, 0, 0], {1: 0, 2: 1, 3: 2}  # job: person
P, J, STAGES = [3], [1], []
P.append(HAS[1])


def tight(u, v):
    return {(i, j) for i in R for j in R if u[i] + v[j] == COST[i][j]}


while True:
    eps, i, j = min((COST[i][j] - U[i] - V[j], i, j) for i in P for j in R if j not in J)
    STAGES.append((U[:], V[:], P[:], J[:], (i, j), eps))
    for a in P:
        U[a] += eps
    for b in J:
        V[b] -= eps
    if j not in HAS:
        break
    J.append(j)
    P.append(HAS[j])
assert [s[4:] for s in STAGES] == [((0, 3), 1), ((0, 0), 1)]
assert STAGES[0][:2] == ([1, 1, 1, 1], [0, 0, 0, 0]) and STAGES[1][:2] == ([2, 1, 1, 2], [0, -1, 0, 0])
assert (U, V) == ([3, 1, 2, 3], [0, -2, 0, -1])
OLD, NEW = {(0, 1), (1, 2), (2, 3)}, {(0, 0), (1, 2), (2, 3), (3, 1)}
assert NEW <= tight(U, V) and OLD <= tight(*STAGES[0][:2]) and OLD <= tight(*STAGES[1][:2])

ALT = ("Three bipartite graphs with the persons 1 to 4 on the left and the jobs a to d on the right, with prices. First panel: all "
       "persons have the price 1 and all jobs 0. The pairs 1b, 2c and 3d are thick, 4b is thin, and 1d is dashed. The persons 1, 4 "
       "and the job b are filled. Second panel: the persons have the prices 2, 1, 1, 2 and the jobs 0, minus 1, 0, 0. The pairs "
       "1b, 2c, 3d are thick, 4b and 1d are thin, and 1a is dashed. The persons 1, 3, 4 and the jobs b, d are filled. Third panel: "
       "the persons have 3, 1, 2, 3 and the jobs 0, minus 2, 0, minus 1. The pairs 1a, 2c, 3d and 4b are thick, and 1b and 1d are "
       "thin.")


def draw(c, u, v, match, tree_p=(), tree_j=(), nxt=None):
    left = [(0, 3 - i) for i in R]
    right = [(2.2, 3 - i) for i in R]
    for i, j in sorted(tight(u, v)):
        if (i, j) in match:
            c.segment(left[i], right[j], color="accent", width=2.0)
        else:
            c.segment(left[i], right[j], width=0.6)
    if nxt:
        c.segment(left[nxt[0]], right[nxt[1]], width=0.9, dash="dashed")
    for at, names, tree, price, side in ((left, "1234", tree_p, u, -1), (right, "abcd", tree_j, v, 1)):
        for k in R:
            c.circle(at[k], 0.25, fill=tint("accent", 0.65) if k in tree else "white", width=0.6)
            c.label(at[k], names[k], pos="center", size="footnotesize")
            c.label((at[k][0] + 0.62 * side, at[k][1]), str(price[k]), pos="center", size="footnotesize", color="accent")


@figure("c7-wmat-hungarian", size=(FULL, 2.0), panels=3, alt=ALT)
def phase(a, b, c):
    for panel, (u, v, p, j, nxt, _) in zip((a, b), STAGES):
        draw(panel, u, v, OLD, p, j, nxt)
    draw(c, U, V, NEW)
    a.caption = "job b is taken"
    b.caption = "job d is taken"
    c.caption = "after the change"
