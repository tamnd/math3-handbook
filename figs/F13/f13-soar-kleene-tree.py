"""F13, Chapter 10, fig:soar-kleene-tree. The tree of the eight programs up to level 7, with its dead ends.
"""

from mhb.figlib import FULL, figure

HALTS = {0: (3, 1), 2: (2, 0), 3: (7, 0), 5: (5, 4)}   # program: (steps, output); the programs 1, 4, 6, 7 never halt
TOP = 7


def node(s):
    """The test of the text: a program that has halted within len(s) steps with output 0 or 1 fixes its digit."""
    return all(not (e < len(s) and t <= len(s) and o in (0, 1)) or s[e] == str(1 - o) for e, (t, o) in HALTS.items())


LEVEL = [[s for s in (f"{k:0{n}b}" if n else "" for k in range(2 ** n)) if node(s)] for n in range(TOP + 1)]
assert [len(v) for v in LEVEL] == [1, 2, 4, 2, 4, 8, 16, 16]
ALIVE = {s[:n] for s in LEVEL[TOP] for n in range(TOP + 1)}
assert [s for s in LEVEL[5] if s in ALIVE] == ["00110", "00111", "01110", "01111"]
assert [sum(s not in ALIVE for s in v) for v in LEVEL] == [0, 1, 2, 0, 2, 4, 8, 0]
FIXED = {n: [e for e, (t, o) in sorted(HALTS.items()) if o in (0, 1) and max(t, e + 1) == n] for n in range(TOP + 1)}
assert {n: v for n, v in FIXED.items() if v} == {3: [0, 2], 7: [3]}

# The nodes without children in the picture, from left to right, get equal places. Any other node stands over the middle of its children.
KIDS = {s: [t for t in (s + "0", s + "1") if n < TOP and t in LEVEL[n + 1]] for n, v in enumerate(LEVEL) for s in v}
LEAVES = sorted((s for s in KIDS if not KIDS[s]), key=lambda s: s.ljust(TOP, "0"))
PLACE = {s: float(i) for i, s in enumerate(LEAVES)}
for v in reversed(LEVEL):
    for s in v:
        if KIDS[s]:
            PLACE[s] = sum(PLACE[t] for t in KIDS[s]) / len(KIDS[s])
assert all(PLACE[a] < PLACE[b] for v in LEVEL for a, b in zip(v, v[1:]))

HI = 3.5
ALT = ("A tree that grows upward, with the levels 0 to 7 at the left and the number of nodes of each level at the right: 1, 2, 4, 2, 4, 8, 16, 16. "
       "Dark nodes have nodes above them on level 7, and white nodes with gray lines are dead ends. One node of level 1 and two nodes of level 2 are dead ends. "
       "From level 3 on the tree has two equal halves. In each half the left branch goes up to level 6 and stops there, and the right branch reaches level 7. "
       "A note at level 3 says that the programs 0 and 2 have halted, and a note at level 7 says that program 3 has halted.")


@figure("f13-soar-kleene-tree", size=(FULL, HI), alt=ALT)
def kleene_tree(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, x1, y0, dy = 1.0, 10.1, 0.35, 1.05

    def at(s):
        return x0 + (x1 - x0) * PLACE[s] / (len(LEAVES) - 1), y0 + dy * len(s)

    c.text((0.35, H - 0.15), "level", size="footnotesize", color="muted")
    c.text((x1 + 0.7, H - 0.15), "nodes", size="footnotesize", color="muted")
    for n, v in enumerate(LEVEL):
        y = y0 + dy * n
        c.segment((x0 - 0.25, y), (x1 + 0.25, y), color="light", width=0.4)
        c.label((0.35, y), str(n), pos="center", size="footnotesize", color="muted")
        c.label((x1 + 0.7, y), str(len(v)), pos="center", size="footnotesize")
        if FIXED[n]:
            e = FIXED[n]
            words = ("programs " if len(e) > 1 else "program ") + " and ".join(map(str, e))
            c.text((x1 + 1.15, y + 0.17), words, pos="right", size="footnotesize", color="accent", gap=0)
            c.text((x1 + 1.15, y - 0.2), "halted" if len(e) > 1 else "halted", pos="right", size="footnotesize", color="accent", gap=0)
    for live in (False, True):
        for s in KIDS:
            for t in KIDS[s]:
                if (t in ALIVE) == live:
                    c.segment(at(s), at(t), color="accent" if live else "muted", width=1.1 if live else 0.6)
    for s in KIDS:
        c.point(at(s), color="accent" if s in ALIVE else "muted", hollow=s not in ALIVE, r=1.7)
