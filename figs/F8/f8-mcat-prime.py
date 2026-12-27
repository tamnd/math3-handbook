"""F8, Chapter 11, fig:mcat-prime. Three steps of the construction of a prime model, and a map that follows them.

The example behind the picture: A = {2} in an algebraically closed field of characteristic 0, and the elements
2^(1/2), 2^(1/4), 2^(1/8). Each is a root of x^2 = d with d in the part before it. The map f fixes 2, and the program
checks that a choice of a root at each step gives an image for the next step.
"""

import cmath

from mhb.figlib import FULL, figure, tint

steps = [2 + 0j]
for _ in range(3):
    steps.append(cmath.sqrt(steps[-1]))
for signs in ((1, 1, 1), (-1, 1, 1), (1, -1, -1), (-1, -1, 1)):
    image = [2 + 0j]
    for s in signs:
        image.append(s * cmath.sqrt(image[-1]))
    assert all(abs(image[k + 1] ** 2 - image[k]) < 1e-12 for k in range(3))
    assert all(abs(image[k] ** (2 ** k) - 2) < 1e-9 for k in range(4))

ALT = ("Two rows. The upper row is the model M: a colored box A, then three points a_0, a_1, a_2, then dots. Nested "
       "outlines show the sets A_1, A_2 and A_3, which contain A and one, two and three of the points. The lower row is the model N: a "
       "colored box f(A), then the points c_0, c_1, c_2 and dots, and a part of N further to the right that is not "
       "in the image. A solid arrow f goes from A to f(A). Dashed arrows go from each a_i to c_i.")


@figure("f8-mcat-prime", size=(FULL * 0.95, 2.8), alt=ALT)
def prime(c):
    y1, y2 = 3.4, 0.0
    c.rounded_rect(-0.5, y1 - 1.05, 13.6, y1 + 1.05, 0.15, color="ink", width=0.8)
    c.rounded_rect(-0.5, y2 - 0.9, 13.6, y2 + 0.9, 0.15, color="ink", width=0.8)
    c.label((13.75, y1), r"\mathfrak{M}", pos="right", size="footnotesize")
    c.label((13.75, y2), r"\mathfrak{N}", pos="right", size="footnotesize")
    xs = [3.4, 5.6, 7.8]
    for k in range(3):
        c.rounded_rect(-0.14 - 0.1 * k, y1 - 0.62 - 0.12 * k, xs[k] + 1.0, y1 + 0.62 + 0.12 * k, 0.12, color="muted",
                       width=0.5)
        c.label((xs[k] + 0.62, y1 - 0.32), f"A_{k + 1}", pos="center", size="scriptsize", color="muted")
    for y, name in ((y1, "A"), (y2, "f(A)")):
        c.rounded_rect(0, y - 0.42, 2.2, y + 0.42, 0.1, color="accent", width=0.8, fill=tint("accent", 0.85))
        c.label((1.1, y), name, pos="center", size="footnotesize", color="accent")
    c.arrow((1.1, y1 - 0.42), (1.1, y2 + 0.42), width=0.8, color="accent")
    c.label((1.1, (y1 + y2) / 2), "f", pos="right", size="footnotesize", gap=3, color="accent")
    for k, x in enumerate(xs):
        c.point((x, y1), r=2.4)
        c.label((x, y1), f"a_{k}", pos="left", size="footnotesize", gap=3)
        c.point((x, y2), r=2.4)
        c.label((x, y2), f"c_{k}", pos="left", size="footnotesize", gap=3)
        c.segment((x, y1 - 0.15), (x, y2 + 0.55), width=0.7, dash="dashed")
        c.arrow((x, y2 + 0.55), (x, y2 + 0.15), width=0.7)
    for y in (y1, y2):
        c.label((9.6, y), r"\cdots", pos="center", size="footnotesize")
    c.segment((10.4, y2 - 0.9), (10.4, y2 + 0.9), color="muted", width=0.6, dash="dashed")
    c.text((12.0, y2), "not in the image", pos="center", size="scriptsize", color="muted")
