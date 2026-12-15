"""D11, Chapter 12, fig:cgt-opening. The game in which a move takes one or two stones and the player who takes the last
stone wins, from a heap of 4.

Left: the game tree from 4. Each node is a heap size; the children are the heaps after one move. A node is marked P
when every child is marked N (a leaf 0 has no child, so it is P), and N when some child is P. Right: the same game as
a row of positions 0 to 7 with an arrow for each move; the P-positions are 0, 3 and 6, the multiples of 3. The method:
the program builds the tree, labels it by backward induction, and checks the labels against n mod 3.
"""

from functools import lru_cache

from mhb.figlib import FULL, figure, tint

MOVES = (1, 2)


@lru_cache(None)
def is_p(n: int) -> bool:
    return all(not is_p(n - k) for k in MOVES if k <= n)


assert [is_p(n) for n in range(12)] == [n % 3 == 0 for n in range(12)]


def tree(n):
    return (n, [tree(n - k) for k in MOVES if k <= n])


def leaves(t):
    return 1 if not t[1] else sum(leaves(c) for c in t[1])


T = tree(4)
assert leaves(T) == 5


def layout(t, depth=0, out=None, edges=None, nxt=None):
    """Places for the nodes: leaves at successive x, a parent above the middle of its children."""
    if out is None:
        out, edges, nxt = [], [], [0]
    if not t[1]:
        x = nxt[0]
        nxt[0] += 1
    else:
        xs = [layout(c, depth + 1, out, edges, nxt) for c in t[1]]
        x = sum(p[0] for p in xs) / len(xs)
        for p in xs:
            edges.append(((x, -depth), p))
    out.append(((x, -depth), t[0]))
    return (x, -depth) if depth else (out, edges)


NODES, EDGES = layout(T)
assert len(NODES) == 1 + 2 + 4 + 4 + 1

ALT = ("Left: a tree with root 4. Its children are 3 and 2; the children of 3 are 2 and 1, and so on down to leaves 0. "
       "Each node carries P or N: the nodes 0 and 3 carry P, the others N. Right: the numbers 0 to 7 in a row with "
       "arrows from each number to the numbers one and two less; 0, 3 and 6 are shaded and marked P.")


@figure("d11-cgt-opening", size=(FULL, 2.6), panels=2, alt=ALT, ratios=(1.0, 1.25), share=False)
def opening(left, right):
    sx, sy = 0.62, 0.62
    for (p, q) in EDGES:
        left.segment((p[0] * sx, p[1] * sy), (q[0] * sx, q[1] * sy), color="muted", width=0.6)
    for (p, n) in NODES:
        x, y = p[0] * sx, p[1] * sy
        f = tint("accent", 0.6) if is_p(n) else "white"
        left.circle((x, y), 0.17, color="ink", width=0.6, fill=f)
        left.label((x, y), str(n), pos="center", size="scriptsize")
        left.label((x + 0.17, y), r"\mathrm{P}" if is_p(n) else r"\mathrm{N}", pos="right", size="tiny",
                   color="accent" if is_p(n) else "muted")
    s = 0.72
    for n in range(8):
        x = n * s
        f = tint("accent", 0.6) if is_p(n) else "white"
        right.circle((x, 0), 0.2, color="ink", width=0.6, fill=f)
        right.label((x, 0), str(n), pos="center", size="scriptsize")
        right.label((x, -0.2), r"\mathrm{P}" if is_p(n) else r"\mathrm{N}", pos="below", size="tiny",
                    color="accent" if is_p(n) else "muted")
        if n >= 1:
            right.path([(x - 0.21, 0.04), (x - s + 0.21, 0.04)], arrow="->", color="muted", width=0.5)
        if n >= 2:
            right.path([(x - 0.08, 0.2), (x - s, 0.55), (x - 2 * s + 0.08, 0.2)], arrow="->", smooth=True,
                       color="muted", width=0.5)
