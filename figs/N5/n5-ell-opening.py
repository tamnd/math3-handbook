"""N5, Chapter 13, fig:ell-opening.

The lattice spanned by w1 = 1 and w2 = 0.35 + 0.9i. The fundamental parallelogram P with vertices 0, w1, w1 + w2, w2 is
shaded, and its translates by the lattice points near it are outlined. Every point of the window is congruent to exactly
one point of P.

The method: the program checks that w2/w1 is not real, and that the translates P + m w1 + k w2 with |m|, |k| <= 3 cover
the sample points of the window, each exactly once, by solving z = s w1 + t w2 for the real coordinates s and t.
"""

import math

from mhb.figlib import FULL, figure

W1, W2 = complex(1, 0), complex(0.35, 0.9)
assert abs((W2 / W1).imag) > 1e-9


def coords(z):
    """The real numbers s, t with z = s W1 + t W2."""
    det = W1.real * W2.imag - W1.imag * W2.real
    s = (z.real * W2.imag - z.imag * W2.real) / det
    t = (W1.real * z.imag - W1.imag * z.real) / det
    return s, t


for i in range(40):
    for j in range(40):
        z = complex(-1.6 + 3.2 * i / 39, -1.4 + 2.8 * j / 39)
        s, t = coords(z)
        hits = [(m, k) for m in range(-3, 4) for k in range(-3, 4) if 0 <= s - m < 1 and 0 <= t - k < 1]
        assert len(hits) == 1

ALT = ("A grid of dots, the points m w1 + k w2 of a lattice, with slanted parallelograms between them. The "
       "parallelogram with corners 0, w1, w1 + w2 and w2 is shaded and labelled P; the arrows from 0 to w1 and to w2 "
       "are drawn.")


def pt(z):
    return (z.real, z.imag)


@figure("n5-ell-opening", size=(FULL * 0.6, 2.4), alt=ALT)
def opening(c):
    c.view(-1.75, 1.95, -1.45, 1.6)
    c.region([pt(0), pt(W1), pt(W1 + W2), pt(W2)], color="accent")
    for m in range(-4, 5):
        c.line(pt(m * W1), pt(m * W1 + W2), color="muted", width=0.4)
        c.line(pt(m * W2), pt(m * W2 + W1), color="muted", width=0.4)
        for k in range(-4, 5):
            o = m * W1 + k * W2
            if -1.75 <= o.real <= 1.95 and -1.45 <= o.imag <= 1.6:
                c.point(pt(o), r=1.3)
    c.polygon([pt(0), pt(W1), pt(W1 + W2), pt(W2)], color="accent", width=1.0)
    c.arrow(pt(0), pt(W1), label=r"\omega_1", pos="below right")
    c.arrow(pt(0), pt(W2), label=r"\omega_2", pos="above left")
    c.label(pt(0), "0", pos="below left", size="footnotesize")
    c.label(pt((W1 + W2) / 2), "P", pos="center")
