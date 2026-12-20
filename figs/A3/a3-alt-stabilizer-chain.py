"""A3, Chapter 6, fig:alt-stabilizer-chain. A stabilizer chain of the rotation group of the cube.

The vertices of the cube are numbered 1 to 4 round the bottom face and 5 to 8 above them. The rotations are generated
by the quarter turn a about the vertical axis and the quarter turn b about the axis through the centres of the front
and back faces. The program computes the group by closure (24 elements), the orbit of the base point 1 (all 8
vertices), the stabilizer G_1 (3 elements, the turns about the diagonal through 1), its orbit of the second base
point 2 (the 3 neighbours 2, 4, 5 of vertex 1), and the stabilizer G_12 (only the identity). So |G| = 8 * 3 = 24.
"""

from mhb.figlib import FULL, figure, tint

# vertices 1..4 at the bottom, counterclockwise from the front left; 5..8 above 1..4
POS = {1: (0, 0, 0), 2: (1, 0, 0), 3: (1, 1, 0), 4: (0, 1, 0), 5: (0, 0, 1), 6: (1, 0, 1), 7: (1, 1, 1), 8: (0, 1, 1)}
WHERE = {v: k for k, v in POS.items()}


def as_perm(f):
    return tuple(WHERE[f(POS[i])] for i in range(1, 9))


A = as_perm(lambda p: (1 - p[1], p[0], p[2]))      # quarter turn about the vertical axis
B = as_perm(lambda p: (p[2], p[1], 1 - p[0]))      # quarter turn about the front-back axis


def mul(p, q):                                     # first q, then p
    return tuple(p[q[i] - 1] for i in range(8))


E = tuple(range(1, 9))
GROUP = {E}
frontier = [E]
while frontier:
    x = frontier.pop()
    for s in (A, B):
        y = mul(s, x)
        if y not in GROUP:
            GROUP.add(y)
            frontier.append(y)
assert len(GROUP) == 24
ORB1 = {g[0] for g in GROUP}
G1 = [g for g in GROUP if g[0] == 1]
ORB2 = {g[1] for g in G1}
G12 = [g for g in G1 if g[1] == 2]
assert len(ORB1) == 8 and len(G1) == 3 and ORB2 == {2, 4, 5} and G12 == [E]

ALT = ("Left: a cube with its vertices numbered, 1 to 4 round the bottom and 5 to 8 above them. Vertex 1 is marked "
       "as the first base point, and its three neighbours 2, 4 and 5 are marked as the orbit of the second base "
       "point. Right: a vertical chain of three boxes, G of order 24, G_1 of order 3 and G_12 of order 1, joined by "
       "arrows labelled with the orbit sizes 8 and 3; 24 = 8 times 3.")


def proj(p):
    x, y, z = p
    return (x + 0.45 * y, z + 0.3 * y)


EDGES = [(a, b) for a in POS for b in POS if a < b and sum(abs(POS[a][k] - POS[b][k]) for k in range(3)) == 1]


SIDE = {4: "below right", 8: "above left"}      # off the edges that join the back corners 4 and 8 to 1 and 5


@figure("a3-alt-stabilizer-chain", size=(FULL * 0.85, 2.0), panels=2, share=False, alt=ALT)
def chain(a, b):
    for u, v in EDGES:
        back = 4 in (u, v)                         # the edges at the hidden vertex 4
        a.segment(proj(POS[u]), proj(POS[v]), color="muted" if back else "ink", width=0.7,
                  dash="dashed" if back else "solid")
    for v, p in POS.items():
        colour = "series1" if v == 1 else ("series2" if v in ORB2 else "ink")
        a.point(proj(p), color=colour, r=2.4 if colour != "ink" else 1.6)
        a.label(proj(p), str(v), pos=SIDE.get(v, "below left" if p[0] == 0 else "below right"), size="footnotesize",
                color=colour)
    a.caption = "the base points 1 and 2"
    boxes = [(r"G", 24, "ink"), (r"G_1", 3, "series1"), (r"G_{12}", 1, "series2")]
    for k, (name, order, colour) in enumerate(boxes):
        y = -1.0 * k
        b.rounded_rect(0, y - 0.3, 1.6, y + 0.3, 0.1, color=colour, width=0.8, fill=tint(colour, 0.88))
        b.label((0.8, y), f"{name},\\ |{name}| = {order}", pos="center", size="footnotesize")
    for k, (size, colour) in enumerate([(8, "series1"), (3, "series2")]):
        b.arrow((0.8, -1.0 * k - 0.32), (0.8, -1.0 * k - 0.68), color=colour)
        b.text((0.95, -1.0 * k - 0.5), f"orbit of size {size}", pos="right", size="scriptsize", color=colour)
    b.caption = r"$24 = 8 \cdot 3$"
