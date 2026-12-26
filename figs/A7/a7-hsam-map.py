"""A7, Chapter 9, fig:hsam-map. How the results of the chapter depend on one another.

Boxes: graded rings, Hilbert's theorem, the associated graded ring, the Hilbert-Samuel polynomial, the dimension
theorem, systems of parameters, multiplicity. The program runs through the chain for the cone xz = y^2: the layers
2n + 1 add up to n^2, of degree 2 with leading coefficient 1, so the dimension is 2 and the multiplicity is 2! = 2.
"""

from math import factorial

from mhb.figlib import WIDE, figure, tint

LAYERS = [2 * n + 1 for n in range(12)]
LENGTHS = [sum(LAYERS[:n]) for n in range(12)]
assert LENGTHS == [n * n for n in range(12)]
SECOND = {LENGTHS[n + 2] - 2 * LENGTHS[n + 1] + LENGTHS[n] for n in range(10)}
assert SECOND == {factorial(2)}

ALT = ("Seven rounded boxes. Top row: graded rings, with arrows to Hilbert's theorem and to the associated graded "
       "ring below. Middle row: associated graded ring, with an arrow to Hilbert-Samuel polynomial, which also has "
       "an arrow from Hilbert's theorem. Bottom row: systems of parameters, dimension theorem and multiplicity. From "
       "the polynomial an arrow marked degree goes to the dimension theorem and one marked leading coefficient goes "
       "to multiplicity. The dimension theorem has arrows to systems of parameters and to multiplicity.")
COL = "accent"
HH = 0.44
BOX = {"gr": (0.6, 2.5, 1.7, "graded rings"), "hil": (3.5, 2.5, 1.9, "Hilbert's theorem"),
       "ass": (0.6, 1.3, 2.2, "associated graded ring"), "sam": (3.5, 1.3, 2.9, "Hilbert-Samuel polynomial"),
       "par": (0.6, 0.0, 2.2, "systems of parameters"), "dim": (3.5, 0.0, 1.9, "dimension theorem"),
       "mul": (6.3, 0.0, 1.4, "multiplicity")}


@figure("a7-hsam-map", size=(WIDE * 0.95, 2.4), alt=ALT)
def chapter_map(c):
    for x, y, w, words in BOX.values():
        c.rounded_rect(x - w / 2, y - HH / 2, x + w / 2, y + HH / 2, 0.1, color=tint(COL, 0.35), width=0.7)
        c.text((x, y), words, pos="center", size="footnotesize")
    e = 0.05

    def across(a, b):
        s = 1 if BOX[b][0] > BOX[a][0] else -1
        c.arrow((BOX[a][0] + s * (BOX[a][2] / 2 + e), BOX[a][1]), (BOX[b][0] - s * (BOX[b][2] / 2 + e), BOX[b][1]), color=COL, width=0.7)

    def down(a, b):
        c.arrow((BOX[a][0], BOX[a][1] - HH / 2 - e), (BOX[b][0], BOX[b][1] + HH / 2 + e), color=COL, width=0.7)

    across("gr", "hil")
    across("ass", "sam")
    across("dim", "par")
    across("dim", "mul")
    down("gr", "ass")
    down("hil", "sam")
    down("sam", "dim")
    c.arrow((4.5, 1.3 - HH / 2 - e), (6.1, HH / 2 + e), color=COL, width=0.7)
    c.text((3.5, 0.65), "degree", pos="left", size="scriptsize", color="muted")
    c.text((5.35, 0.72), "leading coefficient", pos="right", size="scriptsize", color="muted")
