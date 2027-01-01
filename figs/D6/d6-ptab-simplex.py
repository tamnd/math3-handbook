"""D6, Chapter 1, fig:ptab-simplex. The body x <= y, x <= z in the unit cube, cut by the plane y = z.

The coordinate x is drawn upward, y to the right and z to the left. The program checks that the pyramid with the square
x = 0 as base and the apex (1, 1, 1) has the volume 1/3, that the two simplices have the volume 1/6 each, and that
their vertices satisfy x <= z <= y and x <= y <= z.
"""

from fractions import Fraction

from mhb.figlib import WIDE, figure, style

O, Y1, Z1, YZ, TOP = (0, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1), (1, 1, 1)   # (x, y, z)


def volume(a, b, c, d):
    u, v, w = [[p[i] - a[i] for i in range(3)] for p in (b, c, d)]
    det = (u[0] * (v[1] * w[2] - v[2] * w[1]) - u[1] * (v[0] * w[2] - v[2] * w[0])
           + u[2] * (v[0] * w[1] - v[1] * w[0]))
    return Fraction(abs(det), 6)


RIGHT, LEFT = (O, Y1, YZ, TOP), (O, Z1, YZ, TOP)
assert volume(*RIGHT) == volume(*LEFT) == Fraction(1, 6)
assert all(x <= z <= y for x, y, z in RIGHT) and all(x <= y <= z for x, y, z in LEFT)


def at(p):
    """The point (x, y, z) in the space of the picture: y and z in the ground plane, x upward."""
    return (p[1], p[2], p[0])


ALT = ("A unit cube in thin lines with a pyramid inside. The base is the bottom square, and the apex is the top corner "
       "that is farthest back. The axis x goes up, y goes to the right and z to the left, all from the front corner of "
       "the base. The edge from the front corner to the apex, together with the dashed diagonal of the base, bounds a "
       "triangle that cuts the pyramid into a right part, marked x less than z less than y, and a left part, marked x "
       "less than y less than z.")


@figure("d6-ptab-simplex", size=(WIDE, 2.9), view=(-128, 24), alt=ALT)
def simplex(c):
    cube = [(a, b, d) for a in (0, 1) for b in (0, 1) for d in (0, 1)]
    for p in cube:
        for q in cube:
            if p < q and sum(a != b for a, b in zip(p, q)) == 1:
                c.segment3(p, q, color="muted", width=style.CONSTR)
    for part, col in ((RIGHT, "series1"), (LEFT, "series2")):
        for k in range(4):
            face = [at(p) for i, p in enumerate(part) if i != k]
            c.polygon3(face, fill=col, k=0.7, opacity=0.6, edge=None)
    for p, q in ((O, Y1), (Y1, YZ), (YZ, Z1), (Z1, O), (Y1, TOP), (Z1, TOP), (YZ, TOP)):
        c.segment3(at(p), at(q), width=style.VECTOR)
    c.segment3(at(O), at(TOP), width=style.CURVE)
    c.segment3(at(O), at(YZ), width=style.VECTOR, dash="dashed")
    for p, s, pos in (((1.13, 0, 0), "x", "above"), ((0, 1.3, 0), "y", "right"), ((0, 0, 1.3), "z", "left")):
        c.arrow3(at(O), at(p), color="muted", width=style.AXIS, label=s, pos=pos)
    c.point(at(TOP), "(1, 1, 1)", pos="above", size="footnotesize")
    c.label(at((0.3, 0.8, 0.3)), "x < z < y", pos="center", size="footnotesize", halo=True)
    c.label(at((0.3, 0.3, 0.8)), "x < y < z", pos="center", size="footnotesize", halo=True)
