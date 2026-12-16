"""A4, Chapter 4, fig:ufd-associates. The four associates of 3 + 2i in Z[i].

The associates u z for the units u = 1, i, -1, -i are the corners of a square with centre 0, since multiplication by i
is a quarter turn. The quadrant Re z > 0, Im z >= 0 is shaded: it holds exactly one associate of each nonzero Gaussian
integer. The program checks the four products and checks the quadrant claim for all z with |a|, |b| <= 6.
"""

from mhb.figlib import WIDE, figure, style

Z = complex(3, 2)
ASSOC = [Z * 1j ** k for k in range(4)]
assert ASSOC == [complex(3, 2), complex(-2, 3), complex(-3, -2), complex(2, -3)]


def in_quadrant(w):
    return w.real > 0 and w.imag >= 0


for a in range(-6, 7):
    for b in range(-6, 7):
        if a or b:
            w = complex(a, b)
            assert sum(in_quadrant(w * 1j ** k) for k in range(4)) == 1

ALT = ("The Gaussian integers with coordinates from -4 to 4 as small dots, with the real and imaginary axes. The "
       "first quadrant, without the imaginary axis, is shaded. Four larger dots mark 3 + 2i, -2 + 3i, -3 - 2i and "
       "2 - 3i, joined by dashed lines into a square around the origin.")


@figure("a4-ufd-associates", size=(WIDE, 2.9), alt=ALT)
def associates(c):
    R = 4
    c.region([(0, 0), (R + 0.4, 0), (R + 0.4, R + 0.4), (0, R + 0.4)], color="accent")
    c.path([(-R - 0.4, 0), (R + 0.6, 0)], color="muted", width=style.AXIS, arrow="->")
    c.path([(0, -R - 0.4), (0, R + 0.6)], color="muted", width=style.AXIS, arrow="->")
    c.label((R + 0.6, 0), r"\mathrm{Re}", pos="below", size="footnotesize", color="muted")
    c.label((0, R + 0.6), r"\mathrm{Im}", pos="left", size="footnotesize", color="muted")
    for a in range(-R, R + 1):
        for b in range(-R, R + 1):
            c.point((a, b), r=1.0, color="muted")
    pts = [(w.real, w.imag) for w in ASSOC]
    c.polygon(pts, color="accent", width=style.CTRL, dash="dashed")
    names = [r"3 + 2i", r"-2 + 3i", r"-3 - 2i", r"2 - 3i"]
    poss = ["right", "above", "left", "below"]
    for p, name, pos in zip(pts, names, poss):
        c.point(p, r=2.2, color="accent")
        c.label(p, name, pos=pos, size="footnotesize", halo=True)
