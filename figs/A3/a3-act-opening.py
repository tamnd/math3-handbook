"""A3, Chapter 4, fig:act-opening. The rotations of a cube acting on its six faces.

The program builds the 24 rotations of the cube as permutations of the faces +x, -x, +y, -y, +z, -z from a quarter
turn about the z-axis and a quarter turn about the x-axis. It checks that the orbit of the top face +z is all six
faces, that exactly four rotations fix the top face, and that 6 · 4 = 24.
"""

from mhb.figlib import FULL, figure, tint

QZ = (2, 3, 1, 0, 4, 5)   # +x -> +y -> -x -> -y -> +x, top and bottom fixed
QX = (0, 1, 4, 5, 3, 2)   # +y -> +z -> -y -> -z -> +y


def mul(p, q):
    return tuple(p[q[i]] for i in range(6))


G = {tuple(range(6))}
todo = [tuple(range(6))]
while todo:
    x = todo.pop()
    for s in (QZ, QX):
        y = mul(s, x)
        if y not in G:
            G.add(y)
            todo.append(y)
assert len(G) == 24
TOP = 4
ORBIT = {g[TOP] for g in G}
STAB = [g for g in G if g[TOP] == TOP]
assert ORBIT == set(range(6)) and len(STAB) == 4 and len(ORBIT) * len(STAB) == len(G)


def P(x, y, z):
    return (x + 0.42 * y, z + 0.34 * y)


ALT = ("Left: a cube with its top face shaded and a vertical axis through the centres of the top and the bottom "
       "faces, with a curved arrow round it: the four rotations about this axis fix the top face. Right: the six "
       "faces of the cube laid out flat as a cross, all shaded: the rotations carry the top face to each of them. "
       "Below: 6 times 4 is 24.")


@figure("a3-act-opening", size=(FULL, 2.5), panels=2, alt=ALT)
def opening(a, b):
    V = {(x, y, z): P(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)}
    a.polygon([V[0, 0, 1], V[1, 0, 1], V[1, 1, 1], V[0, 1, 1]], fill=tint("series1", 0.3), color="ink", width=0.8)
    a.polygon([V[0, 0, 0], V[1, 0, 0], V[1, 0, 1], V[0, 0, 1]], fill=tint("series1", 0.88), color="ink", width=0.8)
    a.polygon([V[1, 0, 0], V[1, 1, 0], V[1, 1, 1], V[1, 0, 1]], fill=tint("series1", 0.78), color="ink", width=0.8)
    for q in ((1, 1, 0), (0, 0, 0), (0, 1, 1)):
        a.segment(V[0, 1, 0], V[q], color="muted", width=0.5, dash="dashed")
    lo, hi = P(0.5, 0.5, -0.35), P(0.5, 0.5, 1.55)
    a.segment(lo, P(0.5, 0.5, 1.0), color="series1", width=0.7, dash="dashed")
    a.segment(P(0.5, 0.5, 1.0), hi, color="series1", width=0.9)
    c = P(0.5, 0.5, 1.32)
    a.arc(c, 0.28, 200, 520, color="series1", width=0.9, arrow="->")
    a.text((c[0] + 0.36, c[1] + 0.05), "4 turns", pos="right", size="scriptsize", color="series1")
    a.text(P(0.0, 0.0, 1.0), "top face", pos="left", size="scriptsize", color="series1")
    a.caption = r"the stabilizer of the top face: 4 rotations"
    cells = {"top": (1, 1), "front": (1, 0), "back": (1, 2), "left": (0, 1), "right": (2, 1), "bottom": (3, 1)}
    for name, (i, j) in cells.items():
        k = 0.3 if name == "top" else 0.75
        b.polygon([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], fill=tint("series1", k), color="ink", width=0.8)
        b.text((i + 0.5, j + 0.5), name, pos="center", size="scriptsize")
    b.text((2.0, -0.45), r"$6 \cdot 4 = 24$ rotations", pos="center", size="footnotesize")
    b.caption = r"the orbit of the top face: all 6 faces"
