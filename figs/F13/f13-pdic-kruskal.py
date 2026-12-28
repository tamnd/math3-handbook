"""F13, Chapter 11, fig:pdic-kruskal. The rooted trees with at most four nodes, and the embeddings between them.
"""

from functools import cache

from mhb.figlib import FULL, figure

# A tree is the sorted tuple of the trees at its children.


def trees(n):
    def forests(m, big):
        if m == 0:
            return {()}
        return {tuple(sorted((t,) + r)) for k in range(1, min(m, big) + 1) for t in trees(k) for r in forests(m - k, k)}
    return sorted(forests(n - 1, n - 1))


def nodes(t):
    return 1 + sum(map(nodes, t))


@cache
def embeds(s, t):
    return any(embeds(s, d) for d in t) or fits(s, t)


def fits(cs, ds):
    """Different children in ds for all of cs."""
    return not cs or any(embeds(cs[0], d) and fits(cs[1:], ds[:i] + ds[i + 1:]) for i, d in enumerate(ds))


A = ()
B, STAR2 = (A,), (A, A)
PATH3 = (B,)
PATH4, STAR3 = (PATH3,), (A, A, A)
LATE, MIXED = (STAR2,), tuple(sorted((B, A)))
ROWS = [[A], [B], [PATH3, STAR2], [PATH4, LATE, MIXED, STAR3]]
assert [sorted(r) for r in ROWS] == [trees(n) for n in (1, 2, 3, 4)]
ALL = [t for r in ROWS for t in r]
LINES = [(s, t) for r, up in zip(ROWS, ROWS[1:]) for s in r for t in up if embeds(s, t)]
assert len(LINES) == 9
assert set(LINES) == {(A, B), (B, PATH3), (B, STAR2), (PATH3, PATH4), (PATH3, LATE), (PATH3, MIXED), (STAR2, LATE), (STAR2, MIXED), (STAR2, STAR3)}


def below(s, t, seen=()):
    return s == t or any(below(b, t) for a, b in LINES if a == s)


# The lines tell all: s embeds in t exactly if a way of lines leads up from s to t.
assert all(embeds(s, t) == below(s, t) for s in ALL for t in ALL)

HI = 3.1
ALT = ("Four rows of small rooted trees, by their number of nodes from 1 at the bottom to 4 at the top; each root is the lowest node of its tree. Row 1: one node. Row 2: the path with two nodes. Row 3: the path with three nodes at the left and the star with two leaves at the right. "
       "Row 4, from left to right: the path with four nodes, a root with one child that has two leaves, a root with a leaf and a branch of two nodes, and the star with three leaves. Lines go up from the one node to the path with two nodes, and from there to both trees of row 3. "
       "The path with three nodes has lines to the first three trees of row 4, and the star with two leaves has lines to the last three.")


@figure("f13-pdic-kruskal", size=(FULL, HI), alt=ALT)
def kruskal(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    sx, sy = 0.42, 0.42
    mid = w / 2 + 0.3
    xs = [[mid], [mid], [mid - 2.4, mid + 2.4], [mid - 5.0, mid - 1.7, mid + 1.7, mid + 5.0]]
    ys = [0.35, 1.45, 3.35, 6.0]

    def width(t):
        return max(1, sum(map(width, t)))

    def height(t):
        return 1 + max(map(height, t)) if t else 0

    def draw(t, x, y):
        left = x - sx * width(t)
        for d in sorted(t, key=height):
            m = left + sx * width(d)
            c.segment((x, y), (m, y + sy), color="ink", width=0.9)
            draw(d, m, y + sy)
            left += 2 * sx * width(d)
        c.point((x, y), color="ink", r=1.8)

    at = {}
    for r, xr, y in zip(ROWS, xs, ys):
        for t, x in zip(r, xr):
            at[t] = (x, y, y + sy * height(t))
    for s, t in LINES:
        (x, _, top), (u, bottom, _) = at[s], at[t]
        c.segment((x, top + 0.14), (u, bottom - 0.16), color="accent", width=0.9)
    for r in ROWS:
        for t in r:
            draw(t, at[t][0], at[t][1])
    for n, y in enumerate(ys, 1):
        c.label((0.25, y + 0.1), str(n), pos="center", size="small", color="muted")
    c.text((0.05, ys[3] + 0.6), "nodes", pos="right", size="footnotesize", color="muted", gap=0)
