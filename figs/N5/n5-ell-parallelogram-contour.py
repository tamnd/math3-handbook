"""N5, Chapter 13, fig:ell-parallelogram-contour.

The boundary of the parallelogram P_a with corners a, a + w1, a + w1 + w2, a + w2, run counterclockwise, for
w1 = 1.6, w2 = 0.5 + 1.2i and a = -0.25 - 0.2i. The bottom side and the top side differ by the translation by w2 and
are run in opposite directions, so the integrals of an elliptic function over them cancel; the same holds for the left
and the right side with w1. Three poles of an elliptic function lie inside, none on the boundary.

The method: the program checks that the three marked poles lie inside P_a, by their coordinates in the basis w1, w2,
and that the top side is the bottom side moved by w2 and run backwards.
"""

from mhb.figlib import FULL, figure

W1, W2 = complex(1.6, 0), complex(0.5, 1.2)
A = complex(-0.25, -0.2)
POLES = [complex(0.3, 0.25), complex(1.2, 0.4), complex(0.55, 0.85)]


def coords(z):
    det = W1.real * W2.imag - W1.imag * W2.real
    return ((z.real * W2.imag - z.imag * W2.real) / det, (W1.real * z.imag - W1.imag * z.real) / det)


for p in POLES:
    s, t = coords(p - A)
    assert 0.05 < s < 0.95 and 0.05 < t < 0.95
BOTTOM = (A, A + W1)
TOP = (A + W1 + W2, A + W2)
assert abs(TOP[1] - (BOTTOM[0] + W2)) < 1e-12 and abs(TOP[0] - (BOTTOM[1] + W2)) < 1e-12

ALT = ("A slanted parallelogram with corners a, a + w1, a + w1 + w2 and a + w2, its sides drawn with arrows that run "
       "counterclockwise. Three dots inside mark poles. A dashed arrow labelled + w2 goes from the middle of the bottom "
       "side to the middle of the top side, and a dashed arrow labelled + w1 goes from the left side to the right side.")


def pt(z):
    return (z.real, z.imag)


@figure("n5-ell-parallelogram-contour", size=(FULL * 0.55, 2.2), alt=ALT)
def contour(c):
    c.view(-0.75, 2.25, -0.55, 1.35)
    cs = [A, A + W1, A + W1 + W2, A + W2]
    c.region([pt(z) for z in cs], color="accent")
    for i in range(4):
        p, q = cs[i], cs[(i + 1) % 4]
        c.segment(pt(p), pt(q), color="accent", width=1.1)
        c.arrow(pt(p + 0.45 * (q - p)), pt(p + 0.55 * (q - p)), color="accent", width=1.1)
    for z in POLES:
        c.point(pt(z), r=1.6)
    mb, mt = A + W1 / 2, A + W1 / 2 + W2
    c.arrow(pt(mb + 0.12j), pt(mt - 0.12j), color="muted", dash="dashed", label=r"+\omega_2", pos="right", at=0.3)
    ml, mr = A + W2 / 2, A + W2 / 2 + W1
    c.arrow(pt(ml + 0.15), pt(mr - 0.15), color="muted", dash="dashed", label=r"+\omega_1", pos="above", at=0.8)
    c.label(pt(A), "a", pos="below left", size="footnotesize")
    c.label(pt(A + W1), r"a + \omega_1", pos="below right", size="footnotesize")
    c.label(pt(A + W2), r"a + \omega_2", pos="above left", size="footnotesize")
