"""F9, Chapter 10, fig:msbl-inaccessible. The ultrafilter chooses a branch in the tree of zeros and ones."""

from mhb.figlib import FULL, figure

T = [1, 0, 1, 1]                                  # the first values of t
DEPTH = len(T)
WIDTH, STEP = 8.0, 0.75


def at(bits):                                     # the place of the node with these decisions
    x, w = 0.0, WIDTH / 4
    for b in bits:
        x += w if b else -w
        w /= 2
    return x, -STEP * len(bits)


def nodes(n):
    return [[k >> i & 1 for i in reversed(range(n))] for k in range(2 ** n)]


assert len({at(b) for n in range(DEPTH + 1) for b in nodes(n)}) == 2 ** (DEPTH + 1) - 1

ALT = ("A binary tree with the root at the top and four levels below it. At each node one edge goes to the left and one to "
       "the right, and the first two edges have the marks 0 and 1. A thick path from the root goes to the right, to the "
       "left, to the right and to the right. Dots continue it to the name t. Dotted lines below the last level show that "
       "the tree goes on to the level lambda.")


@figure("f9-msbl-inaccessible", size=(FULL * 0.75, 2.6), alt=ALT)
def tree(c):
    for n in range(DEPTH):
        for b in nodes(n):
            for e in (0, 1):
                on = b == T[:n] and e == T[n]
                c.segment(at(b), at(b + [e]), color="accent" if on else "muted", width=2.0 if on else 0.6)
    for n in range(DEPTH + 1):
        for b in nodes(n):
            on = b == T[:n]
            c.point(at(b), color="accent" if on else "muted", r=2.0 if on else 1.1)
    (x, y), (u, v) = at([0]), at([1])
    c.label((x / 2, y / 2), "0", pos="above left", size="footnotesize", gap=3)
    c.label((u / 2, v / 2), "1", pos="above right", size="footnotesize", gap=3)
    x, y = at(T)
    c.segment((x, y), (x + 0.1, y - 0.65), color="accent", width=1.2, dash="dotted")
    c.label((x + 0.1, y - 0.65), "t", pos="below", size="footnotesize", color="accent", gap=3)
    for k in (-3, -1, 1):
        c.label((k, y - 0.45), r"\vdots", pos="center", size="footnotesize", color="muted")
    for n in range(4):
        c.label((-WIDTH / 2 - 0.3, -STEP * n), str(n), pos="left", size="scriptsize", color="muted")
    c.label((-WIDTH / 2 - 0.3, y - 0.65), r"\lambda", pos="left", size="footnotesize", color="muted")
