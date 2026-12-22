"""N12, Chapter 2, fig:sadj-cayley. The Cayley map t -> (t - i)/(t + i) on the eigenvalues 2 pi k.

The program checks that the images of real t lie on the unit circle, that 0 goes to -1, that positive t go to the
lower half and negative t to the upper half of the circle, and that the images of 2 pi k tend to 1 as |k| grows.
"""

import math

from mhb.figlib import figure


def cayley(t):
    return (t - 1j) / (t + 1j)


KS = range(-3, 4)
IMG = {k: cayley(2 * math.pi * k) for k in KS}
for k, w in IMG.items():
    assert abs(abs(w) - 1) < 1e-12
    assert (k > 0 and w.imag < 0) or (k < 0 and w.imag > 0) or k == 0
assert abs(IMG[0] + 1) < 1e-12
assert abs(cayley(2 * math.pi * 1000) - 1) < 4e-4
assert abs(IMG[3] - 1) < abs(IMG[2] - 1) < abs(IMG[1] - 1)
R = 3 * 2 * math.pi + 2.5

ALT = ("Two panels. Left: the real line with dots at 2 pi k for k from -3 to 3. Right: the unit circle with the "
       "images (2 pi k - i)/(2 pi k + i) of these dots. The image of 0 is -1; the images of the positive multiples lie "
       "on the lower half and those of the negative multiples on the upper half, and they crowd towards the point 1, "
       "drawn as an open circle because no real number goes there.")


@figure("n12-sadj-cayley", size=(4.6, 1.9), panels=2, share=False, alt=ALT)
def cayley_fig(left, right):
    left.path([(-R, 0), (R, 0)], color="ink", width=0.6, arrow="<->")
    for k in KS:
        left.point((2 * math.pi * k, 0), color="accent", r=1.6)
    for k, lab in ((-2, r"-4\pi"), (0, r"0"), (2, r"4\pi")):
        left.label((2 * math.pi * k, 0), lab, pos="below", size="footnotesize", gap=4)
    left.label((R, 0), "t", pos="above left", gap=3)
    right.path([(-1.35, 0), (1.35, 0)], color="ink", width=0.4, arrow="->")
    right.path([(0, -1.25), (0, 1.25)], color="ink", width=0.4, arrow="->")
    right.circle((0, 0), 1.0, color="muted")
    for k, w in IMG.items():
        right.point((w.real, w.imag), color="accent", r=1.6)
    right.point((1, 0), hollow=True, r=2.0)
    right.label((-1, 0), "-1", pos="above left", size="footnotesize", gap=3)
    right.label((1, 0), "1", pos="above right", size="footnotesize", gap=3)
    w = IMG[1]
    right.label((w.real, w.imag), r"\tfrac{2\pi - i}{2\pi + i}", pos="below right", size="scriptsize",
                color="accent", gap=3)
