"""F8, Chapter 9, fig:frai-extension. The extension axiom for k = 3 and l = 2.

The program builds the picture as a graph: the set U with three vertices, the set V with two, and the vertex z. It
checks that z is joined to each vertex of U, to no vertex of V, and that z is outside U and V.
"""

from mhb.figlib import FULL, figure

U, V, Z = ["u1", "u2", "u3"], ["v1", "v2"], "z"
EDGES = [(Z, u) for u in U]
assert Z not in U + V and not set(U) & set(V)
assert all((Z, u) in EDGES for u in U) and not any(Z in e and v in e for e in EDGES for v in V)

ALT = ("Three filled vertices in a box marked U on the left and two hollow vertices in a box marked V on the right. "
       "A square vertex z above them is joined by edges to the three vertices of U and to no vertex of V.")


@figure("f8-frai-extension", size=(FULL * 0.7, 2.0), alt=ALT)
def extension(c):
    at = {"u1": (0, 0), "u2": (1, 0), "u3": (2, 0), "v1": (3.6, 0), "v2": (4.6, 0)}
    z = (2.3, 1.9)
    c.rounded_rect(-0.45, -0.45, 2.45, 0.45, 0.2, color="muted", width=0.5)
    c.rounded_rect(3.15, -0.45, 5.05, 0.45, 0.2, color="muted", width=0.5)
    c.label((1, -0.45), "U", pos="below", gap=3)
    c.label((4.1, -0.45), "V", pos="below", gap=3)
    for u in U:
        c.segment(z, at[u], color="accent", width=0.9)
    for u in U:
        c.point(at[u], r=2.6, color="accent")
    for v in V:
        c.point(at[v], r=2.6, color="ink", hollow=True)
    s = 0.09
    c.polygon([(z[0] - s, z[1] - s), (z[0] + s, z[1] - s), (z[0] + s, z[1] + s), (z[0] - s, z[1] + s)],
              color="accent", fill="accent")
    c.label(z, "z", pos="above", gap=5)
