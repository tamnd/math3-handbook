"""A14, Chapter 6, fig:alc-n5-congruences. The five congruences of N5 with their classes in color, and the lattice
Con N5 in the last panel. Checked: a search over all 52 partitions of the five elements finds exactly five that the
join and the meet respect, they are the partitions drawn, and in Con N5 alpha lies below beta and gamma, the meet of
beta and gamma is alpha, and their join is the top."""

import math
from itertools import product

from mhb.figlib import figure

N5 = {"0": [], "a": ["0"], "b": ["a"], "c": ["0"], "1": ["b", "c"]}
AT = {"0": (0, 0), "a": (-0.75, 0.67), "b": (-0.75, 1.33), "c": (0.75, 1), "1": (0, 2)}


def order(covers):
    le = {(x, x) for x in covers} | {(y, x) for x in covers for y in covers[x]}
    while True:
        new = le | {(x, z) for (x, y) in le for (y2, z) in le if y == y2}
        if new == le:
            return le
        le = new


LE = order(N5)


def join(x, y):
    ups = [z for z in N5 if (x, z) in LE and (y, z) in LE]
    (j,) = [z for z in ups if all((z, w) in LE for w in ups)]
    return j


def meet(x, y):
    downs = [z for z in N5 if (z, x) in LE and (z, y) in LE]
    (m,) = [z for z in downs if all((w, z) in LE for w in downs)]
    return m


def partitions(xs):
    if not xs:
        yield []
        return
    first, rest = xs[0], xs[1:]
    for p in partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def canon(p):
    return frozenset(frozenset(b) for b in p)


def rel(p):
    return {(x, y) for b in p for x in b for y in b}


def congruence(p):
    r = rel(p)
    return all((join(x, z), join(y, z)) in r and (meet(x, z), meet(y, z)) in r for (x, y) in r for z in N5)


PARTS = [canon(p) for p in partitions(list(N5))]
assert len(PARTS) == 52
CON = {p for p in PARTS if congruence(p)}
NAMED = {
    r"\Delta": canon([["0"], ["a"], ["b"], ["c"], ["1"]]),
    r"\alpha": canon([["a", "b"], ["0"], ["c"], ["1"]]),
    r"\beta": canon([["0", "a", "b"], ["c", "1"]]),
    r"\gamma": canon([["0", "c"], ["a", "b", "1"]]),
    r"\nabla": canon([list(N5)]),
}
assert CON == set(NAMED.values())
R = {k: rel(p) for k, p in NAMED.items()}
assert R[r"\alpha"] < R[r"\beta"] and R[r"\alpha"] < R[r"\gamma"] and R[r"\beta"] & R[r"\gamma"] == R[r"\alpha"]
assert not R[r"\beta"] <= R[r"\gamma"] and not R[r"\gamma"] <= R[r"\beta"]
assert all(any(R[k] < R[u] for u in R) or k == r"\nabla" for k in R)

CON_AT = {r"\Delta": (0, 0), r"\alpha": (0, 0.67), r"\beta": (-0.75, 1.33), r"\gamma": (0.75, 1.33),
          r"\nabla": (0, 2)}
CON_COVERS = [(r"\Delta", r"\alpha"), (r"\alpha", r"\beta"), (r"\alpha", r"\gamma"), (r"\beta", r"\nabla"),
              (r"\gamma", r"\nabla")]


def hull(pts):
    """The convex hull of the points, counterclockwise (monotone chain)."""
    pts = sorted(set(pts))

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lo, hi = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0:
            hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]


def blob(block, r=0.22):
    pts = [(round(AT[x][0] + r * math.cos(t * math.pi / 12), 4), round(AT[x][1] + r * math.sin(t * math.pi / 12), 4))
           for x in block for t in range(24)]
    return hull(pts)


ALT = ("Six small pictures. Each of the first five shows the pentagon N5, with 0 at the bottom, a and b on the left, "
       "c on the right and 1 at the top. The classes with more than one element are colored regions. Delta has no "
       "region. Alpha has one region around a and b. Beta has the regions {0, a, b} and {c, 1}. Gamma has the "
       "regions {0, c} and {a, b, 1}. Nabla has one region around all five elements. The sixth picture shows "
       "Con N5: Delta at the bottom, alpha above it, beta and gamma side by side above alpha, and nabla at the top.")


@figure("a14-alc-n5-congruences", size=(4.6, 3.3), panels=6, cols=3, alt=ALT)
def n5_congruences(*cs):
    for c, (name, p) in zip(cs, NAMED.items()):
        blocks = sorted((b for b in p if len(b) > 1), key=lambda b: min(AT[x][1] for x in b))
        for i, b in enumerate(blocks):
            c.region(blob(b), color=f"series{i + 1}")
        for x in N5:
            for y in N5[x]:
                c.segment(AT[y], AT[x], color="ink", width=0.5)
        for x, q in AT.items():
            c.point(q, label=x, pos="left" if q[0] < 0 else "right", r=1.6, size="scriptsize")
        c.label((0, -0.45), name, pos="below")
    c = cs[5]
    for u, v in CON_COVERS:
        c.segment(CON_AT[u], CON_AT[v], color="ink", width=0.5)
    for name, q in CON_AT.items():
        c.point(q, label=name, pos="left" if q[0] <= 0 else "right", r=1.6, size="scriptsize")
    c.label((0, -0.45), r"\operatorname{Con} N_5", pos="below")
