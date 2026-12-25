"""A7, Chapter 13, fig:grob-twisted-cubic. The initial ideal (y^2, yz, z^2) of the twisted cubic in grevlex.

Left, the powers of y and z. Right, the ten standard monomials of degree 3 in x, y, z, w. The program lists the
monomials that y^2, yz and z^2 do not divide and checks the count 3d + 1 up to degree 12.
"""

from mhb.figlib import WIDE, figure, tint


def standard(d):
    return [(a, b, e, d - a - b - e) for a in range(d, -1, -1) for b in range(d - a + 1) for e in range(d - a - b + 1)
            if b < 2 and e < 2 and b + e < 2]


assert all(len(standard(d)) == 3 * d + 1 for d in range(13))


def name(m):
    return "".join(v if e == 1 else "%s^%d" % (v, e) for v, e in zip("xyzw", m) if e)


ROWS = [("1", [m for m in standard(3) if m[1] == m[2] == 0]), ("y", [m for m in standard(3) if m[1]]),
        ("z", [m for m in standard(3) if m[2]])]
assert [len(r) for _, r in ROWS] == [4, 3, 3]
ALT = ("Left, a grid with the power of y across and the power of z up. Three hollow dots 1, y and z lie outside a shaded region "
       "with the corners y^2, yz and z^2, which are filled dots. Right, three rows of standard monomials of degree 3. "
       "Row 1: x^3, x^2w, xw^2, w^3. Row y: x^2y, xyw, yw^2. Row z: x^2z, xzw, zw^2.")
COL = "accent"
S = 0.72
E = 0.35


@figure("a7-grob-twisted-cubic", size=(WIDE * 0.9, 1.9), alt=ALT)
def cubic(c):
    top = 2.75
    steps = [(-E * S, top * S), (-E * S, (2 - E) * S), ((1 - E) * S, (2 - E) * S), ((1 - E) * S, (1 - E) * S),
             ((2 - E) * S, (1 - E) * S), ((2 - E) * S, -E * S), (top * S, -E * S)]
    c.region(steps + [(top * S, top * S)], color=COL, k=0.8)
    c.path(steps, color=tint(COL, 0.35), width=0.9)
    for (b, e), word in {(0, 0): "1", (1, 0): "y", (0, 1): "z", (2, 0): "y^2", (1, 1): "yz", (0, 2): "z^2"}.items():
        inside = b + e == 2
        c.point((b * S, e * S), color=COL if inside else "ink", hollow=not inside)
        c.label((b * S, e * S), word, pos="right", size="footnotesize", gap=4)
    x0, dx, dy = 3.4, 0.85, 0.62
    c.text((x0 + 1.1 * dx, 1.75), "degree 3", size="footnotesize", color="muted")
    for i, (head, row) in enumerate(ROWS):
        y = 1.3 - i * dy
        c.label((x0 - 0.55, y), head, pos="center", color=COL)
        c.segment((x0 - 0.36, y - 0.17), (x0 - 0.36, y + 0.17), color="muted", width=0.5)
        for j, m in enumerate(row):
            c.label((x0 + j * dx, y), name(m), pos="center", size="footnotesize")
        c.label((x0 + 4 * dx, y), str(len(row)), pos="center", size="footnotesize", color="muted")
