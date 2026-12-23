"""G17, Chapter 5, fig:gend-opening.

The Cayley graphs of Z, Z^2 and F_2 without the ball of radius 1. The removed vertices are hollow, and the edges at them
are dashed. The program counts the parts that reach the border of the drawing: 2, 1 and 12.
"""

from mhb.figlib import FULL, figure

N, DEPTH, SHRINK = 5, 5, 0.46
STEP = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}
INVERSE = {"a": "A", "A": "a", "b": "B", "B": "b"}


def line():
    pos = {k: (float(k), 0.0) for k in range(-N, N + 1)}
    return pos, {k: abs(k) for k in pos}, [(k, k + 1) for k in range(-N, N)]


def lattice():
    pos = {(p, q): (float(p), float(q)) for p in range(-N, N + 1) for q in range(-N, N + 1)}
    edges = [(v, (v[0] + i, v[1] + 1 - i)) for v in pos for i in (0, 1) if (v[0] + i, v[1] + 1 - i) in pos]
    return pos, {v: abs(v[0]) + abs(v[1]) for v in pos}, edges


def tree():
    # the reduced words of length at most DEPTH, with steps that get shorter
    pos, edges, level, step = {"": (0.0, 0.0)}, [], [""], 1.0
    for _ in range(DEPTH):
        new = []
        for w in level:
            for s, (x, y) in STEP.items():
                if not w or s != INVERSE[w[-1]]:
                    pos[w + s] = (pos[w][0] + step * x, pos[w][1] + step * y)
                    edges.append((w, w + s))
                    new.append(w + s)
        level, step = new, step * SHRINK
    size = max(x for x, _ in pos.values()) / N
    return {w: (x / size, y / size) for w, (x, y) in pos.items()}, {w: len(w) for w in pos}, edges


def parts(length, edges, border):
    """The number of the components without the ball of radius 1 that reach the border."""
    near = {v: [] for v in length}
    for v, w in edges:
        near[v].append(w)
        near[w].append(v)
    seen, count = set(), 0
    for v in length:
        if length[v] > 1 and v not in seen:
            seen.add(v)
            todo = [v]
            for u in todo:
                for w in near[u]:
                    if length[w] > 1 and w not in seen:
                        seen.add(w)
                        todo.append(w)
            count += any(border(u) for u in todo)
    return count


LINE, LATTICE, TREE = line(), lattice(), tree()
assert parts(*LINE[1:], lambda k: abs(k) == N) == 2
assert parts(*LATTICE[1:], lambda v: max(abs(v[0]), abs(v[1])) == N) == 1
assert parts(*TREE[1:], lambda w: len(w) == DEPTH) == 12
ALT = ("Three graphs whose middle points are hollow. On the left a line of points loses three points, and a piece on each "
       "side remains. In the middle a square grid loses five points and stays in one piece. On the right a tree with "
       "four edges at each point loses its five middle points, and twelve branches remain.")


@figure("g17-gend-opening", size=(FULL, 1.95), panels=3, share=True, alt=ALT)
def opening(a, b, c):
    for canvas, (pos, length, edges), r in ((a, LINE, 1.6), (b, LATTICE, 1.3), (c, TREE, 1.0)):
        canvas.view(-N - 0.6, N + 0.6, -N - 0.6, N + 0.6)
        for v, w in edges:
            if min(length[v], length[w]) > 1:
                canvas.path([pos[v], pos[w]], color="accent", width=1.0 if canvas is not c or length[w] < 4 else 0.7)
            else:
                canvas.path([pos[v], pos[w]], color="muted", width=0.5, dash="dashed")
        for v, p in pos.items():
            if length[v] <= 1:
                canvas.point(p, color="ink", hollow=True, r=1.9)
            elif canvas is not c or length[v] < 4:
                canvas.point(p, color="accent", r=r)
    a.caption, b.caption, c.caption = r"$\mathbb{Z}$", r"$\mathbb{Z}^2$", "$F_2$"
