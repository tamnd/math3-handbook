"""A5, Chapter 3, fig:rcc-cube. A cube of edge 1 and a cube of twice the volume.

The second cube has edge 2^(1/3) = 1.2599..., which is not constructible. The program checks the edge and the
volume ratio.
"""

from mhb.figlib import figure, tint

E = 2 ** (1 / 3)
assert abs(E ** 3 / 1 ** 3 - 2) < 1e-12
assert abs(E - 1.2599) < 1e-4
D = (0.4, 0.3)

ALT = ("Two cubes in oblique view on a common base line. The left one has edge 1 and volume 1. The right one, shaded, "
       "has edge the cube root of 2, about 1.26, and volume 2.")


def cube(c, x0, s, shade):
    dx, dy = D[0] * s, D[1] * s
    front = [(x0, 0), (x0 + s, 0), (x0 + s, s), (x0, s)]
    top = [(x0, s), (x0 + s, s), (x0 + s + dx, s + dy), (x0 + dx, s + dy)]
    side = [(x0 + s, 0), (x0 + s + dx, dy), (x0 + s + dx, s + dy), (x0 + s, s)]
    for face, k in ((front, 0.85), (top, 0.7), (side, 0.78)):
        c.polygon(face, color="accent" if shade else "ink", width=0.7, fill=tint("accent", k) if shade else "white")


@figure("a5-rcc-cube", size=(3.6, 1.9), alt=ALT)
def cubes(c):
    cube(c, 0, 1, False)
    cube(c, 2.0, E, True)
    c.label((0.5, 0), "1", pos="below", size="footnotesize")
    c.label((2.0 + E / 2, 0), r"\sqrt[3]{2} \approx 1.26", pos="below", size="footnotesize")
    c.label((0.5, 0.5), "V = 1", pos="center", size="footnotesize")
    c.label((2.0 + E / 2, E / 2), "V = 2", pos="center", size="footnotesize")
