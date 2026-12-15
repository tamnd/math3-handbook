"""D2, Chapter 2, fig:lgv-lozenge-paths. The lozenge tiling of fig:lgv-lozenges with its two chains of tiles.

The rhombi of two kinds, the tops and the faces that look along +y, are the rhombi with a side parallel to e1. Each of
them has two such sides, so they form chains from the top side of length a to the bottom side of length a. Chain k
lies in the slab k - 1 <= x <= k and follows the profile of row k of the plane partition. The method: the program
builds the chains from the tiles alone, by starting at a side of length a and passing from a side parallel to e1 to
the opposite side of the same rhombus, checks that the a chains use all the rhombi of the two kinds and no rhombus
twice, and checks that chain k has b tops and c side faces.
"""

from mhb.figlib import FULL, figure, style

A, B, C = 2, 3, 2
PI = [[2, 2, 1], [2, 1, 0]]
R3 = 3 ** 0.5 / 2
E1, E2, E3 = (R3, -0.5), (-R3, -0.5), (0.0, 1.0)


def proj(x, y, z):
    return (x * E1[0] + y * E2[0] + z * E3[0], x * E1[1] + y * E2[1] + z * E3[1])


def faces(pi):
    """The visible unit faces of the stack in the corner of the box, as (kind, corner, u, v) in space: "z" for the
    tops, "x" for the faces that look along +x, "y" for those that look along +y."""
    a, b = len(pi), len(pi[0])
    out = []
    for i in range(a):
        for j in range(b):
            out.append(("z", (i, j, pi[i][j]), (1, 0, 0), (0, 1, 0)))
    for j in range(b):
        for z in range(1, C + 1):
            x0 = sum(pi[i][j] >= z for i in range(a))
            out.append(("x", (x0, j, z - 1), (0, 1, 0), (0, 0, 1)))
    for i in range(a):
        for z in range(1, C + 1):
            y0 = sum(pi[i][j] >= z for j in range(b))
            out.append(("y", (i, y0, z - 1), (1, 0, 0), (0, 0, 1)))
    return out


def corners(f):
    _, p, u, v = f
    q = [p, tuple(p[k] + u[k] for k in range(3)), tuple(p[k] + u[k] + v[k] for k in range(3)),
         tuple(p[k] + v[k] for k in range(3))]
    return [proj(*t) for t in q]


def triangles(f):
    """The two unit triangles of a rhombus, by their centres; the short diagonal joins p and p + u + v."""
    p, pu, puv, pv = corners(f)
    return [(round((s[0] + t[0] + w[0]) / 3, 4), round((s[1] + t[1] + w[1]) / 3, 4))
            for s, t, w in ((p, pu, puv), (p, puv, pv))]


FACES = faces(PI)
assert all(PI[i][j] >= PI[i][j + 1] for i in range(A) for j in range(B - 1))
assert all(PI[i][j] >= PI[i + 1][j] for i in range(A - 1) for j in range(B))
assert len(FACES) == A * B + B * C + C * A
TRI = [t for f in FACES for t in triangles(f)]
assert len(set(TRI)) == len(TRI) == 2 * (A * B + B * C + C * A)
HEX = [proj(A, 0, 0), proj(A, B, 0), proj(0, B, 0), proj(0, B, C), proj(0, 0, C), proj(A, 0, C)]


def e1_edges(f):
    kind, p, u, v = f
    if kind == "x":
        return None
    w = v if u == (1, 0, 0) else u
    return p, tuple(p[k] + w[k] for k in range(3))


def chain(k):
    """Start at the e1-edge from (k - 1, 0, C) to (k, 0, C) and walk across the tiles; an e1-edge is named by the
    space point of its end with the smaller x, which is unique up to the identification of the plane."""
    def key(p):
        return proj(*p)
    edge = (k - 1, 0, C)
    seen, out = set(), [edge]
    while True:
        nxt = None
        for idx, f in enumerate(FACES):
            ends = e1_edges(f)
            if ends is None or idx in seen:
                continue
            a0, a1 = ends
            if [round(t, 6) for t in key(a0)] == [round(t, 6) for t in key(edge)]:
                nxt, other = idx, a1
            elif [round(t, 6) for t in key(a1)] == [round(t, 6) for t in key(edge)]:
                nxt, other = idx, a0
            if nxt is not None:
                break
        if nxt is None:
            return out, seen
        seen.add(nxt)
        edge = other
        out.append(edge)


CHAINS = [chain(k) for k in range(1, A + 1)]
USED = [s for _, s in CHAINS]
assert not USED[0] & USED[1]
assert len(USED[0] | USED[1]) == sum(f[0] != "x" for f in FACES) == A * B + A * C
for k, (pts, used) in enumerate(CHAINS):
    assert sum(FACES[i][0] == "z" for i in used) == B and sum(FACES[i][0] == "y" for i in used) == C
    assert proj(*pts[-1]) == proj(k, B, 0) or max(abs(s - t) for s, t in zip(proj(*pts[-1]), proj(k, B, 0))) < 1e-9

ALT = ("The hexagon tiled by rhombi as in the previous figure, drawn in pale colours. Two coloured paths cross it "
       "from the upper right side to the lower left side. Each path goes through the middle of a chain of rhombi "
       "whose sides include a side parallel to the upper right side of the hexagon.")


@figure("d2-lgv-lozenge-paths", size=(FULL, 1.8), alt=ALT)
def lozenge_paths(c):
    for f in FACES:
        c.region(corners(f), color="light", k=0.4, edge="muted", width=style.CTRL)
    c.polygon(HEX, color="ink", width=style.VECTOR)
    for k, (pts, _) in enumerate(CHAINS):
        mids = [proj(p[0] + 0.5, p[1], p[2]) for p in pts]
        col = f"series{k + 1}"
        c.polyline(mids, color=col, width=style.CURVE)
        c.point(mids[0], color=col, r=2.0)
        c.point(mids[-1], color=col, r=2.0)
