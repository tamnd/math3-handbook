"""P1, Chapter 1, fig:ps-coin-tree. The tree of infinitely many coin tosses, cut at depth 4.

Each node branches into H (left) and T (right). A path from the root that never stops is one outcome, an infinite
sequence of H and T. The path T, T, H, T is in the accent; the 16 nodes at depth 4 each carry probability 2^-4,
and the program checks that the weights at each depth add up to 1.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

DEPTH = 4
PATH = "TTHT"
assert all(sum(Fraction(1, 2 ** n) for _ in range(2 ** n)) == 1 for n in range(DEPTH + 1))

ALT = ("A binary tree drawn from the top. The root branches into H and T, and each node branches again, down to 16 "
       "nodes at depth 4. Short dotted lines under each of them show that the tree goes on forever. The path T, T, "
       "H, T is drawn in the accent and ends at a node marked with probability 1 over 16.")

W, H = 4.8, 0.48


def xpos(word):
    """The x of the node reached by a word of H and T."""
    x, w = 0.0, W
    for ch in word:
        w /= 2
        x += -w / 2 if ch == "H" else w / 2
    return x


@figure("p1-coin-tree-infinite", size=(FULL, 2.5), alt=ALT)
def tree(c):
    words = [""]
    for d in range(DEPTH):
        nxt = []
        for wd in words:
            for ch in "HT":
                child = wd + ch
                on = PATH.startswith(child)
                p, q = (xpos(wd), -d * H), (xpos(child), -(d + 1) * H)
                c.segment(p, q, color="accent" if on else "ink", width=1.2 if on else 0.5)
                if d < 2:
                    mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
                    side = ("above " if d == 0 else "") + ("left" if ch == "H" else "right")
                    c.label(mid, ch, pos=side, size="scriptsize", gap=2.5, halo=True)
                nxt.append(child)
        words = nxt
    for d in range(DEPTH + 1):
        for wd in [w[:d] for w in words][:: 2 ** (DEPTH - d)]:
            on = PATH.startswith(wd)
            c.point((xpos(wd), -d * H), r=1.6 if on else 1.2, color="accent" if on else "ink")
    for wd in words:
        x = xpos(wd)
        c.segment((x, -DEPTH * H - 0.05), (x, -DEPTH * H - 0.3), color="muted", width=0.4, dash="dotted")
    c.label((xpos(PATH), -DEPTH * H - 0.3), r"\tfrac{1}{16}", pos="below", color="accent", size="footnotesize")
    for d in range(1, DEPTH + 1):
        c.label((W / 2 + 0.15, -d * H), rf"\text{{toss }} {d}", pos="right", size="footnotesize", color="muted")
