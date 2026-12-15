"""S15, Chapter 4, fig:sp-cube.

a = 2, b = 1, in an oblique view (x right, y up, z into the page). (a) The cube of edge a + b with the three cutting
planes x = a, y = a, z = a marked on its visible faces. (b) The 8 boxes pulled apart by a gap G in each direction:
the box with parts (i, j, k) has the edges a or b in each direction. The cube a^3 is darker; the visible faces of
the other boxes carry their volumes.
"""
from mhb.figlib import WIDE, figure, style

A, B = 2.0, 1.0
DX, DY = 0.5, 0.38
G = 0.75
EDGES = (A, B)
boxes = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
vol = {t: EDGES[t[0]] * EDGES[t[1]] * EDGES[t[2]] for t in boxes}
assert sum(vol.values()) == (A + B) ** 3
assert sorted(sum(t) for t in boxes) == [0, 1, 1, 1, 2, 2, 2, 3]
NAME = {0: "a^3", 1: "a^2b", 2: "ab^2", 3: "b^3"}


def o(x, y, z):
    return (x + DX * z, y + DY * z)


def box(c, x0, y0, z0, x1, y1, z1, k):
    """Draw the three visible faces (front, top, right) of a box."""
    c.region([o(x0, y0, z0), o(x1, y0, z0), o(x1, y1, z0), o(x0, y1, z0)], color="accent", k=k, edge="ink")
    c.region([o(x0, y1, z0), o(x1, y1, z0), o(x1, y1, z1), o(x0, y1, z1)], color="accent", k=k - 0.1, edge="ink")
    c.region([o(x1, y0, z0), o(x1, y0, z1), o(x1, y1, z1), o(x1, y1, z0)], color="accent", k=k - 0.05, edge="ink")


def corner(i, j, k):
    return (i * A, j * A, k * A)


@figure("s15-sp-cube", size=(WIDE, 2.1), panels=2, ratios=(1, 1.35), share=True, alt="Left: a cube of edge a plus b with lines on its three visible faces that cut each edge into a and b. Right: the same cube pulled apart into eight boxes with gaps between them; the cube a cubed is darker, and the visible boxes carry the labels a squared b, a b squared and b cubed.")
def cube(p, q):
    S = A + B
    box(p, 0, 0, 0, S, S, S, 0.92)
    for t in (A,):
        p.segment(o(t, 0, 0), o(t, S, 0), width=style.CTRL)
        p.segment(o(0, t, 0), o(S, t, 0), width=style.CTRL)
        p.segment(o(0, S, t), o(S, S, t), width=style.CTRL)
        p.segment(o(t, S, 0), o(t, S, S), width=style.CTRL)
        p.segment(o(S, 0, t), o(S, S, t), width=style.CTRL)
        p.segment(o(S, t, 0), o(S, t, S), width=style.CTRL)
    p.brace((A, -0.1), (0, -0.1), "a", size="footnotesize")
    p.brace((S, -0.1), (A, -0.1), "b", size="footnotesize")
    p.brace((-0.1, 0), (-0.1, A), "a", size="footnotesize")
    p.brace((-0.1, A), (-0.1, S), "b", size="footnotesize")
    p.caption = r"$(a + b)^3$"
    # back boxes first: larger k, then lower j, then smaller i
    for i, j, k in sorted(boxes, key=lambda t: (-t[2], t[1], t[0])):
        x0, y0, z0 = i * (A + G), j * (A + G), k * (A + G)
        dx, dy, dz = EDGES[i], EDGES[j], EDGES[k]
        box(q, x0, y0, z0, x0 + dx, y0 + dy, z0 + dz, 0.7 if (i, j, k) == (0, 0, 0) else 0.95)
        lab = NAME[i + j + k]
        if k == 0:
            q.label(o(x0 + dx / 2, y0 + dy / 2, z0), lab, pos="center", size="scriptsize")
        elif j == 1:
            q.label(o(x0 + dx / 2, y0 + dy, z0 + dz / 2), lab, pos="center", size="scriptsize")
        elif i == 1:
            q.label(o(x0 + dx, y0 + dy / 2, z0 + dz / 2), lab, pos="center", size="scriptsize")
    q.caption = "8 boxes"
