"""D14, Chapter 3, fig:spcx-tree. The tree of the seven intervals of fig:spcx-blocks.

The program computes for each interval which earlier interval has the state and which ones have the three blocks, and checks
the children that the example names.
"""

from mhb.figlib import WIDE, figure, tint

START = {1: 0, 2: 0, 3: 1, 4: 2, 5: 2, 6: 1, 7: 0}


def children(i):
    """The children of the interval i: a dictionary from the interval to the blocks that it gives."""
    if i == 1:
        return {}
    out = {i - 1: []}
    for r in range(START[i] - 1, START[i] + 2):
        earlier = [e for e in range(1, i) if abs(START[e] - r) <= 1]
        if earlier:
            out.setdefault(earlier[-1], []).append(r)
    return out


assert children(7) == {6: [0, 1], 2: [-1]} and children(6) == {5: [1, 2], 3: [0]} and children(4) == {3: [1, 2]}
assert children(5) == {4: [1, 2, 3]} and children(3) == {2: [0, 1]} and children(2) == {1: [-1, 0, 1]}


def leaves(i):
    return max(1, sum(leaves(k) for k in children(i)))


def height(i):
    return max((1 + height(k) for k in children(i)), default=0)


assert leaves(7) == 3 and height(7) == 6

ALT = ("A tree from left to right with circles that hold the numbers of intervals. The root 7 has the children 6 and 2. The "
       "upper way goes 7, 6, 5, 4, 3, 2, 1, each time with the state and with blocks: 0, 1; then 1, 2; then 1, 2, 3; then "
       "1, 2; then 0, 1; then -1, 0, 1. From 6 a second edge with the block 0 goes to 3, and from there to 2 and 1. From 7 "
       "a second edge with the block -1 goes to 2, and from there to 1.")


@figure("d14-spcx-tree", size=(WIDE, 2.0), alt=ALT)
def tree(c):
    dx, dy, rad = 1.75, 1.15, 0.26
    spots, edges = [], []

    def draw(i, depth, row):
        here = (dx * depth, -dy * row)
        spots.append((here, i))
        for k, blocks in children(i).items():
            edges.append((here, draw(k, depth + 1, row), k == i - 1, blocks))
            row += leaves(k)
        return here
    draw(7, 0, 0)
    assert sorted(i for _, i in spots) == [1, 1, 1, 2, 2, 2, 3, 3, 4, 5, 6, 7]
    for p, q, state, blocks in edges:
        words = ", ".join(map(str, blocks))
        if p[1] == q[1]:
            c.segment(p, q, width=0.8)
            m = ((p[0] + q[0]) / 2, p[1])
            if state:
                c.text((m[0], m[1] + 0.06), "state", pos="above", size="scriptsize")
            c.label((m[0], m[1] - 0.06), words, pos="below", size="scriptsize")
        else:   # first down, then to the right
            assert not state
            turn = (p[0], q[1])
            c.path([p, turn, q], width=0.8)
            c.label(((turn[0] + q[0]) / 2, q[1] - 0.06), words, pos="below", size="scriptsize")
    for p, i in spots:
        c.circle(p, rad, width=0.7, fill=tint("accent", 0.7) if i == 1 else "white")
        c.label(p, str(i), pos="center", size="footnotesize")
