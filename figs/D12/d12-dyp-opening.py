"""D12, Chapter 8, fig:dyp-opening. The call tree of fib(6) against the graph of its seven subproblems.

The program builds the call tree of the naive recursion F(k) = F(k - 1) + F(k - 2) with F(0) = 0 and F(1) = 1, and
checks that it has 2 F(7) - 1 = 25 nodes, of which F(6) = 8 compute F(1) and 5 compute F(2). On the left it draws
the tree, with the nodes that compute F(2) in the accent colour. On the right it draws the subproblem graph: the
seven nodes 0 to 6, with an arc from k to k - 1 and to k - 2.
"""

from mhb.figlib import FULL, figure, style, tint


def tree(k):
    return (k, [] if k < 2 else [tree(k - 1), tree(k - 2)])


ROOT = tree(6)


def nodes(t):
    return [t] + [u for ch in t[1] for u in nodes(ch)]


ALL = nodes(ROOT)
assert len(ALL) == 25 and sum(1 for k, _ in ALL if k == 1) == 8 and sum(1 for k, _ in ALL if k == 2) == 5

ALT = ("Two panels. Left: the call tree of fib(6), with 25 nodes labelled by the argument, 6 at the root, then 5 and "
       "4, and so on down to the leaves 1 and 0; the five nodes labelled 2 are in the accent colour. Right: seven "
       "nodes labelled 6 down to 0 in a column, with arcs from each of the nodes 6 to 2 to the two nodes below it.")

LEAVES = []


def place(t, depth, out):
    k, ch = t
    if not ch:
        x = len(LEAVES) * 0.42
        LEAVES.append(t)
    else:
        xs = [place(c, depth + 1, out) for c in ch]
        x = sum(xs) / len(xs)
    out.append((t, x, -depth * 0.62))
    return x


@figure("d12-dyp-opening", size=(FULL, 2.6), panels=2, ratios=(3.2, 1.0), share=True, alt=ALT)
def opening(a, b):
    pos = []
    place(ROOT, 0, pos)
    at = {id(t): (x, y) for t, x, y in pos}
    for t, x, y in pos:
        for ch in t[1]:
            c = at[id(ch)]
            a.segment((x, y), c, color="muted", width=style.CTRL)
    for t, x, y in pos:
        hot = t[0] == 2
        a.circle((x, y), 0.16, color="accent" if hot else "ink", width=style.CTRL,
                 fill=tint("accent", 0.75) if hot else "white")
        a.label((x, y), str(t[0]), pos="center", size="scriptsize")
    a.text((pos[-1][1], 0.35), "25 calls", pos="above", size="footnotesize")
    ys = {k: -(6 - k) * 0.62 for k in range(7)}
    for k in range(2, 7):
        b.arrow((0, ys[k] - 0.17), (0, ys[k - 1] + 0.17), color="ink", width=style.CTRL)
        b.path([(0.15, ys[k] - 0.1), (0.55, (ys[k] + ys[k - 2]) / 2), (0.15, ys[k - 2] + 0.12)], color="muted",
               width=style.CTRL, arrow="->", smooth=True)
    for k in range(7):
        hot = k == 2
        b.circle((0, ys[k]), 0.16, color="accent" if hot else "ink", width=style.CTRL,
                 fill=tint("accent", 0.75) if hot else "white")
        b.label((0, ys[k]), str(k), pos="center", size="scriptsize")
    b.text((0, 0.35), "7 subproblems", pos="above", size="footnotesize")
