"""A4, Chapter 1, fig:rng-gaussian-lattice. The Gaussian integers Z[i] as the lattice of points a + bi in the plane.

The points with |a|, |b| <= 3 are drawn. The four units 1, i, -1, -i are ringed. The element z = 2 + i and its products
iz = -1 + 2i, i^2 z = -z and i^3 z = 1 - 2i are joined to the origin: multiplication by i is a quarter turn, so the
four points form a square. The program checks the products in Z[i] with Python's complex numbers of integers.
"""

from mhb.figlib import WIDE, figure, style, tint

R = 3
z = complex(2, 1)
ORBIT = [z * 1j ** k for k in range(4)]
assert ORBIT == [complex(2, 1), complex(-1, 2), complex(-2, -1), complex(1, -2)]
UNITS = [1, 1j, -1, -1j]
assert all(abs(u) == 1 for u in UNITS)

ALT = ("A square grid of dots for the points a + bi with a and b from -3 to 3, with the real and imaginary axes. "
       "The four points 1, i, -1 and -i are ringed. Arrows go from the origin to 2 + i, -1 + 2i, -2 - i and 1 - 2i, "
       "labelled z, iz, -z and -iz, and dashed segments join these four points into a tilted square. A curved "
       "arrow marked times i turns z a quarter turn to iz.")


@figure("a4-rng-gaussian-lattice", size=(WIDE, 2.9), alt=ALT)
def lattice(c):
    c.path([(-R - 0.5, 0), (R + 0.5, 0)], color="muted", width=style.AXIS, arrow="->")
    c.path([(0, -R - 0.5), (0, R + 0.5)], color="muted", width=style.AXIS, arrow="->")
    c.label((R + 0.5, 0), r"\mathrm{Re}", pos="below", size="footnotesize", color="muted")
    c.label((0, R + 0.5), r"\mathrm{Im}", pos="left", size="footnotesize", color="muted")
    for a in range(-R, R + 1):
        for b in range(-R, R + 1):
            c.point((a, b), color="ink", r=1.3)
    for u, pos in zip(UNITS, ["below right", "above left", "below left", "below left"]):
        c.circle((u.real, u.imag), 0.2, color="ink", width=style.VECTOR)
    names = ["z", "iz", "-z", "-iz"]
    poss = ["above right", "above left", "below left", "below right"]
    pts = [(w.real, w.imag) for w in ORBIT]
    for p, name, pos in zip(pts, names, poss):
        c.arrow((0, 0), p, color="accent", width=style.VECTOR)
        c.point(p, color="accent", r=2.0)
        c.label(p, name, pos=pos, size="footnotesize", color="accent", halo=True)
    c.polygon(pts, color="accent", width=style.CTRL, dash="dashed")
    c.arc((0, 0), 1.45, 32, 110, color="ink", width=style.CTRL, arrow="->")
    c.label((0.47, 1.17), r"\cdot i", pos="center", size="footnotesize", halo=True)
