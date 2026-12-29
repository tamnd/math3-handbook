"""A14, Chapter 4, fig:prd-compactness. Left: three clopen up-sets U_a cover the closed set A and miss the point b;
their union is V_b. Right: B = {b_1, b_2}; the set V_{b_1} contains A and b_2 and misses b_1, the set V_{b_2}
contains A and b_1 and misses b_2, and their intersection U is shaded. Checked by the asserts: each U_a misses b and
the three cover the box of A; each V_{b_i} holds A and misses b_i; U holds A and misses both points."""

from mhb.figlib import figure, tint


def inside(p, r):
    return r[0] <= p[0] <= r[2] and r[1] <= p[1] <= r[3]


A1, B1 = (0, 0.3, 2.1, 1.0), (3.0, 0.65)
UA = [(-0.2, 0.15, 0.9, 1.15), (0.6, 0.0, 1.5, 1.25), (1.2, 0.15, 2.3, 1.15)]
assert not any(inside(B1, u) for u in UA)
assert all(any(u[0] <= x <= u[2] for u in UA) for x in [A1[0] + i * 0.05 for i in range(43)])
A2, P1, P2 = (0, 0.6, 1.2, 1.2), (2.6, 1.65), (2.6, 0.2)
V1, V2 = (-0.3, -0.1, 3.0, 1.35), (-0.3, 0.45, 3.0, 2.0)
U = (max(V1[0], V2[0]), max(V1[1], V2[1]), min(V1[2], V2[2]), min(V1[3], V2[3]))
assert inside(P2, V1) and not inside(P1, V1) and inside(P1, V2) and not inside(P2, V2)
assert all(inside(c, V) for V in (V1, V2) for c in ((A2[0], A2[1]), (A2[2], A2[3])))
assert not inside(P1, U) and not inside(P2, U)

ALT = ("Left: a box A, covered by three overlapping colored boxes, and a point b outside them all; a brace over the "
       "three boxes is labelled V sub b. Right: a box A and two points b 1 above and b 2 below. A dashed outline V "
       "sub b 1 holds A and b 2, another dashed outline V sub b 2 holds A and b 1, and their overlap U is colored; "
       "it holds A and neither point.")


@figure("a14-prd-compactness", size=(4.6, 1.9), panels=2, cols=2, alt=ALT)
def compactness(c1, c2):
    for u in UA:
        c1.rounded_rect(*u, 0.1, color="accent", width=0.5, fill=tint("accent", 0.85))
    for u in UA:
        c1.rounded_rect(*u, 0.1, color="accent", width=0.5)
    c1.rounded_rect(*A1, 0.1, color="ink", width=0.7)
    c1.label((1.05, 0.65), "A", pos="center", size="small")
    c1.point(B1, "b", pos="right", r=1.8)
    c1.brace((-0.2, 1.35), (2.3, 1.35), r"V_b", size="scriptsize")
    c2.rounded_rect(*U, 0.1, color="accent", width=0.5, fill=tint("accent", 0.85))
    c2.rounded_rect(*V1, 0.1, color="muted", width=0.5, dash="dashed")
    c2.rounded_rect(*V2, 0.1, color="muted", width=0.5, dash="dashed")
    c2.rounded_rect(*A2, 0.1, color="ink", width=0.7)
    c2.label((0.6, 0.9), "A", pos="center", size="small")
    c2.point(P1, "b_1", pos="left", r=1.8)
    c2.point(P2, "b_2", pos="left", r=1.8)
    c2.label((3.0, 0.0), r"V_{b_1}", pos="right", size="scriptsize", color="muted")
    c2.label((3.0, 1.9), r"V_{b_2}", pos="right", size="scriptsize", color="muted")
    c2.label((3.0, 0.9), "U", pos="right", size="scriptsize", color="accent")
