"""G5, Chapter 9, fig:coh-resolution. The free resolution 0 -> Z -(3)-> Z -> Z/3 -> 0.

The top line is F_1 = Z, drawn so that the integer n sits above 3n on the middle line F_0 = Z; the vertical arrows
are the map n -> 3n. The middle line shows -7 to 7, with the multiples of 3 in ink and the other integers in the
accent, filled for the class 1 and hollow for the class 2. The bottom row holds the three classes of Z/3 below 0, 1
and 2, and thin arrows send -3, ..., 5 to their classes. The program checks that the map is injective on the drawn
range, that its image is the kernel of the quotient map there, and that the quotient map is onto.
"""

from mhb.figlib import FULL, figure

TOP = range(-2, 3)
MID = range(-7, 8)
SENT = range(-3, 6)

image = {3 * n for n in TOP}
assert len(image) == len(TOP)
assert image == {x for x in MID if x % 3 == 0 and abs(x) <= 6}
assert {x % 3 for x in SENT} == {0, 1, 2}

ALT = ("Three rows. The top row is a number line with the integers -2 to 2, spaced out so that each integer n "
       "sits above 3n on the middle line; vertical arrows go down from n to 3n. The middle row is a number line "
       "from -7 to 7: the multiples of 3 are black dots, the integers of class 1 are filled coloured dots and those "
       "of class 2 are hollow coloured dots. The bottom row has three dots for the classes 0, 1 and 2 of Z/3, "
       "with thin arrows from -3 to 5 on the middle line to their classes.")

Y1, Y0, YQ = 2.2, 1.0, -0.5


def dot(c, x, y, k, **kw):
    if k == 0:
        c.point((x, y), r=2.0, **kw)
    else:
        c.point((x, y), r=2.0, color="accent", hollow=(k == 2), **kw)


@figure("g5-coh-resolution", size=(FULL, 2.0), alt=ALT)
def plot(c):
    c.path([(-7.5, Y1), (7.5, Y1)], color="ink", width=0.5, arrow="<->")
    for n in TOP:
        c.tick((3 * n, Y1), (0, 1))
        c.label((3 * n, Y1), str(n), pos="above", size="footnotesize", gap=3)
        c.arrow((3 * n, Y1 - 0.12), (3 * n, Y0 + 0.14), color="muted", width=0.5)
    c.number_line(-7, 7, 1, y=Y0)
    for x in MID:
        dot(c, x, Y0, x % 3)
    for x in SENT:
        c.arrow((x, Y0 - 0.5), (x % 3 + 0.0, YQ + 0.13), color="muted", width=0.4)
    for k in range(3):
        dot(c, k, YQ, k)
        c.label((k, YQ), "\\bar{" + str(k) + "}", pos="below", size="footnotesize", gap=3)
    c.label((-9.3, Y1), "F_1 = \\mathbb{Z}", pos="center", size="footnotesize")
    c.label((-9.3, Y0), "F_0 = \\mathbb{Z}", pos="center", size="footnotesize")
    c.label((-9.3, YQ), "\\mathbb{Z}/3", pos="center", size="footnotesize")
    c.arrow((-9.3, Y1 - 0.25), (-9.3, Y0 + 0.25), width=0.6, label="\\cdot 3", pos="left", at=0.5)
    c.arrow((-9.3, Y0 - 0.25), (-9.3, YQ + 0.25), width=0.6)
    c.view(-10.3, 7.8, -0.95, 2.55)
