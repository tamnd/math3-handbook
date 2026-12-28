"""F8, Chapter 12, fig:stbl-independence. Transitivity as two rectangles, and a rectangle of fields.

The tuples of the right picture are a = (s, t) and b = (u, v, w) with five independent elements. The program counts the
transcendence degree of each field as the number of its independent generators and prints the differences at the edges.
"""

from mhb.figlib import FULL, figure, tint

GEN = {"k": set(), "k(a)": set("st"), "k(b)": set("uvw"), "k(a,b)": set("stuvw")}
EDGE = {e: len(GEN[e[1]] - GEN[e[0]]) for e in (("k", "k(a)"), ("k", "k(b)"), ("k(a)", "k(a,b)"), ("k(b)", "k(a,b)"))}
assert EDGE["k", "k(a)"] == EDGE["k(b)", "k(a,b)"] == 2
assert EDGE["k", "k(b)"] == EDGE["k(a)", "k(a,b)"] == 3
assert len(GEN["k(a,b)"]) == 5

ALT = ("On the left a rectangle made of two smaller rectangles. The lower corners are M, N and N with B, the "
       "upper corners are the same sets with a. On the right a rectangle with the corners k, k(a), k(b) and "
       "k(a,b). Its two vertical edges carry the number 2 and its two horizontal edges the number 3.")


@figure("f8-stbl-independence", size=(FULL * 0.95, 1.95), alt=ALT)
def independence(c):
    xs, ys = (0.0, 3.0, 6.0), (0.0, 2.0)
    for i, n in enumerate((r"a \mathrel{\perp\!\!\!\perp}_M N", r"a \mathrel{\perp\!\!\!\perp}_N B")):
        c.polygon([(xs[i], 0), (xs[i + 1], 0), (xs[i + 1], 2), (xs[i], 2)], fill=tint("accent", 0.85 - 0.12 * i),
                  color="light", width=0.3)
        c.label((xs[i] + 1.5, 1.0), n, pos="center", size="small")
    for y in ys:
        c.segment((xs[0], y), (xs[2], y), color="ink", width=0.9)
    for x in xs:
        c.segment((x, 0), (x, 2), color="ink", width=0.9)
        for y in ys:
            c.point((x, y), r=2.2)
    for x, lo, up in zip(xs, ("M", "N", r"N \cup B"), (r"M a", r"N a", r"N \cup B \cup a"), strict=True):
        c.label((x, -0.42), lo, pos="center", size="small")
        c.label((x, 2.42), up, pos="center", size="small")
    ox = 9.0
    P = {"k": (ox, 0), "k(b)": (ox + 3, 0), "k(a)": (ox, 2), "k(a,b)": (ox + 3, 2)}
    for (p, q), d in EDGE.items():
        c.segment(P[p], P[q], color="ink", width=0.9)
        m = ((P[p][0] + P[q][0]) / 2, (P[p][1] + P[q][1]) / 2)
        off = (0.3, 0) if P[p][0] == P[q][0] else (0, 0.32)
        if P[p][0] == P[q][0] == ox:
            off = (-0.3, 0)
        c.label((m[0] + off[0], m[1] + off[1]), str(d), pos="center", size="small", color="accent")
    for k, (x, y) in P.items():
        c.point((x, y), r=2.2)
        c.label((x, y + (0.42 if y else -0.42)), k, pos="center", size="small")
