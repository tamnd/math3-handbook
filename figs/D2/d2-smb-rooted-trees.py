"""D2, Chapter 7, fig:smb-rooted-trees. The 9 unlabelled rooted trees with 5 vertices.

The method: the program builds the rooted trees as canonical nested tuples (a tree is the sorted tuple of its
subtrees), from the multisets of smaller trees, and checks the counts h_1, ..., h_5 = 1, 1, 2, 4, 9. It draws each
tree with the root at the top and colours each subtree of the root by its number of vertices: series1 for 1, series2
for 2, series3 for 3 and series4 for 4.
"""

from mhb.figlib import FULL, figure, style


def size(t):
    return 1 + sum(size(s) for s in t)


TREES = {1: [()]}


def forests(n):
    """The multisets of trees with n vertices in all, as sorted tuples."""
    if n == 0:
        return [()]
    out = set()
    for m in range(1, n + 1):
        for t in TREES[m]:
            for rest in forests(n - m):
                out.add(tuple(sorted((t,) + rest)))
    return sorted(out)


for n in range(2, 6):
    TREES[n] = sorted(set(forests(n - 1)))
assert [len(TREES[n]) for n in range(1, 6)] == [1, 1, 2, 4, 9]

ORDER = sorted(TREES[5], key=lambda t: (len(t), [-size(s) for s in t]))
COL = {1: "series1", 2: "series2", 3: "series3", 4: "series4"}

ALT = ("Nine small trees with the root at the top, each with five vertices. In the first four the root has one "
       "child, under which hangs one of the four trees with four vertices. Then come the root with two subtrees of "
       "two vertices, the two trees with subtrees of three and one vertices, the root with subtrees of two, one and "
       "one vertices, and the star with four leaves. Each subtree of the root is coloured by its number of "
       "vertices.")


def layout(t, pos, edges, d, nxt):
    """Place the tree t with depth d; leaves get consecutive x. Return the x of the root of t."""
    if not t:
        x = nxt[0]
        nxt[0] += 1.0
        pos.append((x, -d))
        return len(pos) - 1
    kids = [layout(s, pos, edges, d + 1, nxt) for s in sorted(t, key=lambda s: -size(s))]
    xs = [pos[k][0] for k in kids]
    pos.append(((min(xs) + max(xs)) / 2, -d))
    v = len(pos) - 1
    edges += [(v, k) for k in kids]
    return v


@figure("d2-smb-rooted-trees", size=(FULL, 1.3), alt=ALT)
def rooted(c):
    x0 = 0.0
    for t in ORDER:
        subs = sorted(t, key=lambda s: -size(s))
        nxt = [0.0]
        root_kids = []
        allpos = []
        for s in subs:
            pos, edges = [], []
            v = layout(s, pos, edges, 1, nxt)
            root_kids.append((pos[v], size(s)))
            allpos.append((pos, edges, size(s)))
        rx = (root_kids[0][0][0] + root_kids[-1][0][0]) / 2
        u = 0.55
        R = (x0 + rx * u, 0.0)
        for (p, sz) in root_kids:
            c.segment(R, (x0 + p[0] * u, p[1] * u), color=COL[sz], width=style.CURVE)
        for pos, edges, sz in allpos:
            for a, b in edges:
                c.segment((x0 + pos[a][0] * u, pos[a][1] * u), (x0 + pos[b][0] * u, pos[b][1] * u), color=COL[sz],
                          width=style.CURVE)
            for p in pos:
                c.point((x0 + p[0] * u, p[1] * u), color=COL[sz], r=1.8)
        c.point(R, color="ink", r=2.2)
        x0 += nxt[0] * u + 0.6
