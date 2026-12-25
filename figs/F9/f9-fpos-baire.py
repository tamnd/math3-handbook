"""F9, Chapter 4, fig:fpos-baire. A dense set of nodes and the open set of the branches through them."""

from itertools import product

from mhb.figlib import FULL, figure, tint

H = 5
NODES = ["".join(s) for n in range(H + 1) for s in product("01", repeat=n)]
FIRST = [s for s in NODES if "01" in s and "01" not in s[:-1]]
assert all(any("01" in s + t for t in ("", "01")) for s in NODES)
assert sum(2 ** (H - len(s)) for s in FIRST) == 2 ** H - (H + 1)      # H + 1 nodes of level H avoid the block 01

W, DY = 10.0, 0.62


def pos(s):
    return (W * (sum(int(b) * 2.0 ** (-k - 1) for k, b in enumerate(s)) + 2.0 ** (-len(s) - 1)), -DY * len(s))


ALT = ("The binary tree with five levels below the root. The nodes that contain 0 and then 1 are coloured. Below the tree is "
       "a line for the branches. Under each first coloured node there is a coloured interval of the line, as wide as the "
       "part of the tree below the node. Small gaps stay between some of the intervals and at both ends.")


@figure("f9-fpos-baire", size=(FULL * 0.95, 2.3), alt=ALT)
def baire(c):
    for s in NODES[1:]:
        on = "01" in s[:-1]
        c.segment(pos(s[:-1]), pos(s), color="accent" if on else "muted", width=0.8 if on else 0.6)
    y = -DY * H - 0.75
    for s in NODES:
        c.point(pos(s), r=(2.2 if s in FIRST else 1.4 if "01" in s else 1.2), color="accent" if "01" in s else "ink")
    c.segment((0, y), (W, y), color="muted", width=0.6)
    for s in FIRST:
        x, half = pos(s)[0], W * 2.0 ** (-len(s) - 1)
        c.polygon([(x - half, y - 0.12), (x + half, y - 0.12), (x + half, y + 0.12), (x - half, y + 0.12)], color="accent",
                  width=0.6, fill=tint("accent", 0.7))
    for s in ("01", "001", "101"):
        c.label((pos(s)[0], y - 0.12), "N_{" + s + "}", pos="below", size="scriptsize", gap=3)
    for s in ("0", "1", "01"):
        c.label(pos(s), s, pos="left" if s != "1" else "right", size="scriptsize", gap=5)
    c.label((W, y), "2^\\omega", pos="right", size="footnotesize", gap=5)
