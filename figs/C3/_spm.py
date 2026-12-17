"""C3, helpers of the figure programs of Chapter 8. They follow the Go functions of examples/C3/sparse: the graph of
the 5-point matrix of the k by k grid, elimination on the graph, the elimination tree (Liu's algorithm with path
compression), the column counts of L from the tree, and the reverse Cuthill-McKee, minimum degree and nested
dissection orders, all with the same rules for ties. There is also a spy plot that draws each run of nonzeros of a
row as one rectangle, so that the pictures of large matrices stay small."""

import numpy as np


def pow10(k):
    """The label of the tick at 10^k."""
    if k == 0:
        return "1"
    if k == 1:
        return "10"
    return f"10^{{{k}}}"


def logaxes(c, x0, x1, y0, y1, xlabel="", ylabel="", xticks=None, yticks=None, grid=True, over=0.3):
    """Axes over [x0, x1] x [y0, y1] with log10 of the values as the units of both axes; the ticks are whole
    powers of ten with the labels 10^k (the copy of the helper of figs/C1/_c1.py)."""
    xt = list(xticks) if xticks is not None else list(range(int(x0), int(x1) + 1))
    yt = list(yticks) if yticks is not None else list(range(int(y0), int(y1) + 1))
    c.axes(x0, x1, y0, y1, xlabel=xlabel, ylabel=ylabel, xticks=xt, yticks=yt, xticklabels=[pow10(k) for k in xt],
           yticklabels=[pow10(k) for k in yt], origin=(x0, y0), zero="", grid=grid, over=over)


def grid_neighbours(k, v):
    """The neighbours of vertex v of the k by k grid, numbered row by row from 0: v = k i + j."""
    i, j = divmod(v, k)
    out = []
    for di, dj in ((-1, 0), (0, -1), (0, 1), (1, 0)):
        if 0 <= i + di < k and 0 <= j + dj < k:
            out.append((i + di) * k + j + dj)
    return out


def grid_graph(k):
    return {v: set(grid_neighbours(k, v)) for v in range(k * k)}


def five_point(k):
    """The 5-point matrix as a dense array: 4 on the diagonal and -1 for each pair of neighbours."""
    n = k * k
    A = 4.0 * np.eye(n)
    for v in range(n):
        for w in grid_neighbours(k, v):
            A[v, w] = -1.0
    return A


def nnz_of_graph(adj):
    """The nonzeros of a matrix with this graph: the diagonal and two for each edge."""
    return len(adj) + sum(len(s) for s in adj.values())


def permute(adj, order):
    """The graph in the new numbering: the vertex order[i] gets the number i."""
    pos = {v: i for i, v in enumerate(order)}
    return {pos[v]: {pos[w] for w in s} for v, s in adj.items()}


def eliminate(adj):
    """Eliminate the vertices 0, 1, ..., n - 1 in turn. Returns the set of (i, j), i >= j, of the pattern of L."""
    g = {v: set(s) for v, s in adj.items()}
    ent = set()
    for v in range(len(g)):
        nb = g.pop(v)
        ent.add((v, v))
        for w in nb:
            ent.add((w, v))
            g[w].discard(v)
            g[w] |= nb - {w}
    return ent


def lower(adj):
    """The pattern of the lower triangle of the matrix, the diagonal included."""
    return {(i, i) for i in adj} | {(i, j) for i in adj for j in adj[i] if j < i}


def etree(adj):
    """The elimination tree by Liu's algorithm with path compression: parent[j], or -1 for a root. Row i is taken in
    turn; for each a_ik != 0 with k < i the program climbs from k by the ancestor links to the root of its current
    subtree, makes i the parent of that root if it has none, and points every link on the way to i."""
    n = len(adj)
    parent = [-1] * n
    anc = [-1] * n
    for i in range(n):
        for k in sorted(adj[i]):
            if k >= i:
                continue
            r = k
            while anc[r] != -1 and anc[r] != i:
                nxt = anc[r]
                anc[r] = i
                r = nxt
            if anc[r] == -1:
                anc[r] = i
                parent[r] = i
    return parent


def col_structs(adj):
    """The row indices below the diagonal of each column of L, from the elimination tree: column j has the lower
    part of column j of A joined with the columns of the children of j, each without the child itself."""
    n = len(adj)
    parent = etree(adj)
    children = [[] for _ in range(n)]
    for j, p in enumerate(parent):
        if p >= 0:
            children[p].append(j)
    struct = []
    for j in range(n):
        s = {i for i in adj[j] if i > j}
        for c in children[j]:
            s |= struct[c] - {j}
        struct.append(s)
    return struct


def col_counts(adj):
    """The number of nonzeros of each column of L, the diagonal included."""
    return [len(s) + 1 for s in col_structs(adj)]


def work(counts):
    """The flops of the Cholesky factorization with these column counts: column j with c_j nonzeros costs one
    square root, c_j - 1 divisions and (c_j - 1) c_j / 2 multiply-add pairs for the update, c_j^2 in all."""
    return sum(c * c for c in counts)


def rcm(adj):
    """The reverse Cuthill-McKee order: breadth-first search from a vertex of least degree (the lowest number on
    ties), the new neighbours of each vertex in the order of increasing degree (the lowest number on ties), then
    reversed. Each new component starts again at its vertex of least degree."""
    n = len(adj)
    deg = {v: len(adj[v]) for v in adj}
    seen = set()
    order = []
    while len(order) < n:
        s = min((v for v in adj if v not in seen), key=lambda v: (deg[v], v))
        seen.add(s)
        queue = [s]
        h = 0
        while h < len(queue):
            v = queue[h]
            h += 1
            for w in sorted(adj[v] - seen, key=lambda w: (deg[w], w)):
                seen.add(w)
                queue.append(w)
        order += queue
    return order[::-1]


def min_degree(adj):
    """The minimum degree order on the elimination graph: a vertex of least current degree, the lowest number on
    ties."""
    g = {v: set(s) for v, s in adj.items()}
    order = []
    while g:
        v = min(g, key=lambda u: (len(g[u]), u))
        nb = g.pop(v)
        for w in nb:
            g[w].discard(v)
            g[w] |= nb - {w}
        order.append(v)
    return order


def nested_dissection(k):
    """The nested dissection order of the k by k grid. A rectangle of rows r0 to r1 - 1 and columns c0 to c1 - 1 is
    split by its middle column when it is at least as wide as it is high, and by its middle row otherwise; the two
    parts are numbered first, the separator last. Returns (order, separators); each separator is (depth, vertices,
    rectangle)."""
    order = []
    seps = []

    def rec(r0, r1, c0, c1, d):
        if r1 <= r0 or c1 <= c0:
            return
        if c1 - c0 >= r1 - r0:
            m = c0 + (c1 - c0) // 2
            rec(r0, r1, c0, m, d + 1)
            rec(r0, r1, m + 1, c1, d + 1)
            sep = [i * k + m for i in range(r0, r1)]
        else:
            m = r0 + (r1 - r0) // 2
            rec(r0, m, c0, c1, d + 1)
            rec(m + 1, r1, c0, c1, d + 1)
            sep = [m * k + j for j in range(c0, c1)]
        order.extend(sep)
        seps.append((d, sep, (r0, r1, c0, c1)))

    rec(0, k, 0, k, 0)
    return order, seps


def envelope(adj):
    """The envelope: the pairs (i, j) with f_i <= j < i, where f_i is the first column of row i of the matrix."""
    ent = set()
    for i in adj:
        f = min([i] + [j for j in adj[i] if j < i])
        ent |= {(i, j) for j in range(f, i)}
    return ent


def bandwidth(adj):
    return max([0] + [abs(i - j) for i in adj for j in adj[i]])


def spy(c, ent, n, x0=0.0, y0=0.0, size=1.0, color="ink", mark=None, mcolor="accent", frame=True, block=1):
    """A spy plot of the entries ent (a set of (i, j), row i from the top) of an n by n matrix in the square of side
    size with its lower left corner at (x0, y0). Each run of adjacent entries of a row with the same colour is one
    filled rectangle; the entries in the set mark are drawn in mcolor. With block = b > 1 each b by b block of the
    matrix that holds an entry is drawn as one square, in one colour, to keep large pictures small."""
    if block > 1:
        ent = {(i // block, j // block) for (i, j) in ent}
        n, mark = -(-n // block), None
    h = size / n
    if frame:
        c.path([(x0, y0), (x0 + size, y0), (x0 + size, y0 + size), (x0, y0 + size)], color="muted", width=0.4,
               closed=True)
    rows = {}
    for (i, j) in ent:
        rows.setdefault(i, []).append(j)
    for i, js in rows.items():
        js.sort()
        runs = []
        for j in js:
            m = mark is not None and (i, j) in mark
            if runs and runs[-1][1] == j - 1 and runs[-1][2] == m:
                runs[-1][1] = j
            else:
                runs.append([j, j, m])
        for a, b, m in runs:
            xa, xb = x0 + a * h, x0 + (b + 1) * h
            ya, yb = y0 + size - (i + 1.04) * h, y0 + size - i * h
            c.path([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], color=None, closed=True, fill=mcolor if m else color)


# The small example of Sections 8.3 and 8.4: a cycle of 8 vertices with the chord {1, 5}, numbered from 1 in the
# text and from 0 here, drawn on a circle with vertex 1 at the top and the numbers going clockwise.
OCT_EDGES = [(i, i % 8 + 1) for i in range(1, 9)] + [(1, 5)]


def oct_graph():
    adj = {v: set() for v in range(8)}
    for a, b in OCT_EDGES:
        adj[a - 1].add(b - 1)
        adj[b - 1].add(a - 1)
    return adj


def oct_pos(v):
    """The place of vertex v (counted from 0) on the circle of radius 1."""
    import math
    t = math.pi / 2 - v * math.pi / 4
    return (math.cos(t), math.sin(t))


def matrix_squares(c, n, ent, x0=0.0, y0=0.0, s=1.0, gap=0.1, colors=None, numbers=True, frame=None):
    """Draw an n by n pattern as squares, row 0 at the top. ent maps (i, j) to a colour name; the other squares are
    empty outlines. With numbers=True the rows and columns are numbered from 1 in muted grey. frame is a set of
    (i, j) whose squares get a thick outline."""
    for i in range(n):
        for j in range(n):
            x, y = x0 + j * s, y0 + (n - 1 - i) * s
            sq = [(x, y), (x + s - gap, y), (x + s - gap, y + s - gap), (x, y + s - gap)]
            col = ent.get((i, j))
            if col is None:
                c.path(sq, color="light", width=0.4, closed=True)
            else:
                c.path(sq, color=col, width=0.3, closed=True, fill=col)
            if frame and (i, j) in frame:
                d = 0.12 * s
                c.path([(x - d, y - d), (x + s - gap + d, y - d), (x + s - gap + d, y + s - gap + d),
                        (x - d, y + s - gap + d)], color="ink", width=1.0, closed=True)
    if numbers:
        for t in range(n):
            c.label((x0 - 0.15 * s, y0 + (n - 1 - t) * s + (s - gap) / 2), str(t + 1), pos="left", size="tiny",
                    color="muted", gap=1)
            c.label((x0 + t * s + (s - gap) / 2, y0 + n * s), str(t + 1), pos="above", size="tiny", color="muted",
                    gap=1)


def draw_graph(c, adj, pos, names=None, gone=(), dashed=(), dcolor="accent", hi=(), hcolor="accent", hv=(),
               r=5.5, size="scriptsize"):
    """Draw a graph with its vertices as small circles with their names inside: pos maps a vertex to its place,
    names to its label (the number from 1 by default). The edges in dashed (pairs (v, w) with v < w) are dashed in
    dcolor and the edges in hi are thick in hcolor; the vertices in hv have an outline in hcolor. The vertices in
    gone are drawn light, with no edges."""
    done = set()
    for v in adj:
        for w in adj[v]:
            e = (min(v, w), max(v, w))
            if e in done or v in gone or w in gone:
                continue
            done.add(e)
            if e in dashed:
                c.segment(pos[v], pos[w], color=dcolor, dash="dashed", width=0.8)
            elif e in hi:
                c.segment(pos[v], pos[w], color=hcolor, width=1.6)
            else:
                c.segment(pos[v], pos[w], color="ink", width=0.6)
    for v in adj:
        name = str(v + 1) if names is None else names[v]
        col = "light" if v in gone else (hcolor if v in hv else "ink")
        c.point(pos[v], r=r, color=col, hollow=True)
        c.label(pos[v], name, pos="center", size=size, color="muted" if v in gone else "ink", gap=0)


def tree_layout(parent, dx=1.0, dy=1.0):
    """Places for the vertices of a forest given by parent (-1 at a root): the roots at the top, each child one
    level dy lower, the leaves dx apart from left to right in the order of their numbers, and each inner vertex
    above the middle of its children."""
    n = len(parent)
    children = [[] for _ in range(n)]
    for j, p in enumerate(parent):
        if p >= 0:
            children[p].append(j)
    pos = {}
    nxt = [0.0]

    def place(v, d):
        for c in children[v]:
            place(c, d + 1)
        if children[v]:
            x = sum(pos[c][0] for c in children[v]) / len(children[v])
        else:
            x = nxt[0]
            nxt[0] += dx
        pos[v] = (x, -d * dy)

    for r in range(n):
        if parent[r] < 0:
            place(r, 0)
    return pos
