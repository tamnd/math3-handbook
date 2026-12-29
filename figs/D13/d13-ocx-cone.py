"""D13, Chapter 7, fig:ocx-cone. Left: the cone with apex a over the path 1, 2, 3. Right: the join of the two points
1, 2 with the two points 3, 4. Checked: the faces of each complex are computed from its facets; the path has reduced
Euler characteristic -1 + 3 - 2 = 0 and its cone -1 + 4 - 5 + 2 = 0; two points have 1, and the join has
-1 + 4 - 4 = -1 = -(1 * 1); the join is the cycle 1, 3, 2, 4 with four segments."""

from itertools import combinations

from mhb.figlib import figure


def closure(facets):
    return {frozenset(s) for f in facets for k in range(len(f) + 1) for s in combinations(sorted(f), k)}


def euler(faces):
    return sum((-1) ** (len(f) - 1) for f in faces)


PATH = closure([{1, 2}, {2, 3}])
CONE = PATH | {f | {"a"} for f in PATH}
assert euler(PATH) == 0 and euler(CONE) == 0 and len(CONE) == 1 + 4 + 5 + 2
assert len([f for f in CONE if len(f) == 3]) == 2
A, B = closure([{1}, {2}]), closure([{3}, {4}])
JOIN = {f | g for f in A for g in B}
assert euler(A) == euler(B) == 1 and euler(JOIN) == -1 == -euler(A) * euler(B)
SEGS = sorted(tuple(sorted(f)) for f in JOIN if len(f) == 2)
assert SEGS == [(1, 3), (1, 4), (2, 3), (2, 4)]

L = {1: (-1.0, 0.0), 2: (0.0, 0.0), 3: (1.0, 0.0), "a": (0.0, 1.25)}
R = {1: (2.35, 0.62), 2: (3.95, 0.62), 3: (3.15, 1.42), 4: (3.15, -0.18)}

ALT = ("Two pictures. Left: three points 1, 2, 3 on a horizontal line, joined by two segments, and a point a above "
       "the middle. Segments join a to 1, 2 and 3, and the two triangles a12 and a23 are shaded. Right: four points "
       "at the corners of a diamond: 1 on the left, 2 on the right, 3 at the top and 4 at the bottom. Four segments "
       "join 1 and 2 to 3 and 4, so they form a cycle.")


@figure("d13-ocx-cone", size=(4.5, 1.9), aspect="equal", alt=ALT)
def draw(c):
    for f in CONE:
        if len(f) == 3:
            c.region([L[v] for v in sorted(f, key=str)], color="accent")
    for f in CONE:
        if len(f) == 2:
            p, q = sorted(f, key=str)
            c.segment(L[p], L[q], width=0.8, color="ink")
    for v, pos in ((1, "below"), (2, "below"), (3, "below"), ("a", "above")):
        c.point(L[v], label=str(v), pos=pos, r=1.8, color="ink", lcolor="ink", size="scriptsize")
    for p, q in SEGS:
        c.segment(R[p], R[q], width=0.8, color="ink")
    for v, pos in ((1, "left"), (2, "right"), (3, "above"), (4, "below")):
        c.point(R[v], label=str(v), pos=pos, r=1.8, color="ink", lcolor="ink", size="scriptsize")
