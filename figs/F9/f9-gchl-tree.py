"""F9, Chapter 3, fig:gchl-tree. A part of a tree with a level, a part of a branch, and an antichain on three levels."""

from mhb.figlib import FULL, figure, tint

# Each node: its place (x, level) and its parent.
NODES = {
    "r": (4.5, 0, None),
    "a": (1.9, 1, "r"), "b": (4.6, 1, "r"), "c": (7.2, 1, "r"),
    "aa": (1.1, 2, "a"), "ab": (2.6, 2, "a"), "ba": (4.0, 2, "b"), "bb": (5.3, 2, "b"), "ca": (6.6, 2, "c"),
    "cb": (7.9, 2, "c"),
    "aaa": (0.6, 3, "aa"), "aab": (1.5, 3, "aa"), "aba": (2.6, 3, "ab"), "baa": (3.6, 3, "ba"), "bab": (4.4, 3, "ba"),
    "bba": (5.3, 3, "bb"), "caa": (6.6, 3, "ca"), "cba": (7.5, 3, "cb"), "cbb": (8.4, 3, "cb"),
}
STEP = 0.95
PATH = ["r", "b", "ba", "bab"]
ANTI = ["c", "ab", "bba"]


def below(n):
    out = [n]
    while NODES[out[-1]][2]:
        out.append(NODES[out[-1]][2])
    return out


assert all(NODES[n][1] == NODES[NODES[n][2]][1] + 1 for n in NODES if NODES[n][2])
assert all(q in below(p) for p, q in zip(PATH[1:], PATH))
assert all(u not in below(v) for u in ANTI for v in ANTI if u != v)
assert sorted(NODES[n][1] for n in ANTI) == [1, 2, 3] and not set(ANTI) & set(PATH)

ALT = ("A tree that grows upward from one root on the level T_0, with three nodes on T_1, six on T_2 in a shaded row, and "
       "nine on T_3, and dashed lines that go on upward. A thick path goes from the root through one node of each "
       "level. Three larger white nodes, on the levels 1, 2 and 3, form an antichain.")


def at(n):
    return NODES[n][0], STEP * NODES[n][1]


@figure("f9-gchl-tree", size=(FULL * 0.9, 2.2), alt=ALT)
def tree(c):
    c.polygon([(0.1, 2 * STEP - 0.17), (8.9, 2 * STEP - 0.17), (8.9, 2 * STEP + 0.17), (0.1, 2 * STEP + 0.17)],
              fill=tint("accent", 0.88), color=None, width=0)
    for n, (_, level, parent) in NODES.items():
        if parent:
            thick = n in PATH
            c.segment(at(parent), at(n), color="accent" if thick else "ink", width=2.2 if thick else 0.7)
        if level == 3:
            x, y = at(n)
            thick = n in PATH
            c.segment((x, y), (x, y + 0.5), color="accent" if thick else "muted", width=2.2 if thick else 0.7,
                      dash="dashed")
    for n in NODES:
        c.point(at(n), r=1.8, color="accent" if n in PATH else "ink")
        if n in ANTI:
            c.point(at(n), r=4.2, color="ink", hollow=True)
    for k in range(4):
        c.label((-0.3, STEP * k), "T_%d" % k, pos="center", size="footnotesize")
