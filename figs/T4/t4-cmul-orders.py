"""T4, Chapter 10, fig:cmul-orders.

Three orders as lattices in the window |Re z| <= 2, |Im z| <= 2.7: Z[i] (25 points), Z[2i] (15 points) and
Z[(1 + sqrt(-7))/2] (23 points). Each panel shades the parallelogram spanned by 1 and the second generator, of
area 1, 2 and sqrt(7)/2, which is sqrt(|D|)/2 for D = -4, -16 and -7.

The method: the program lists the points m + n w in the window, counts them, and checks each area against
sqrt(|D|)/2 with D = (w + conj w)^2 - 4 w conj w, the discriminant of 1, w.
"""

import math

from mhb.figlib import FULL, figure

X, Y = 2, 2.7
GENS = ((1j, "i", -4), (2j, "2i", -16), (complex(0.5, math.sqrt(7) / 2), r"\tfrac{1 + \sqrt{-7}}{2}", -7))


def window(w):
    out = []
    for m in range(-6, 7):
        for n in range(-6, 7):
            z = m + n * w
            if abs(z.real) <= X + 1e-9 and abs(z.imag) <= Y + 1e-9:
                out.append(z)
    return out


PTS = [window(w) for w, _, _ in GENS]
assert [len(p) for p in PTS] == [25, 15, 23]
for w, _, d in GENS:
    t, n = 2 * w.real, abs(w) ** 2
    assert abs(t - round(t)) < 1e-12 and abs(n - round(n)) < 1e-12
    assert round(t) ** 2 - 4 * round(n) == d
    assert abs(w.imag - math.sqrt(-d) / 2) < 1e-12
assert abs(GENS[2][0].imag - 1.3229) < 1e-4

ALT = ("Three panels of dots in the same rectangle. Left: the square lattice of 25 dots with a shaded unit "
       "square. Middle: 15 dots in rows two units apart, with a shaded 1 by 2 rectangle. Right: 23 dots in "
       "rows shifted by one half, with a shaded slanted parallelogram from 0 to 1 and to (1 + sqrt(-7))/2.")


@figure("t4-cmul-orders", size=(FULL, 2.7), panels=3, alt=ALT)
def orders(*cs):
    for c, (w, name, d), pts in zip(cs, GENS, PTS):
        c.view(-2.4, 2.4, -3.0, 3.0)
        c.path([(-X, 0), (X, 0)], color="light", width=0.4)
        c.path([(0, -Y), (0, Y)], color="light", width=0.4)
        c.region([(0, 0), (1, 0), (1 + w.real, w.imag), (w.real, w.imag)], color="muted", edge="muted")
        for z in pts:
            c.point((z.real, z.imag), color="series1")
        c.label((w.real, w.imag), name, pos="above left")
        c.caption = rf"$D = {d}$"
