"""G2, Chapter 3, fig:isp-schlafli.

The pairs (p, q) with p, q >= 3. The curve (p - 2)(q - 2) = 4 is the curve 1/p + 1/q = 1/2. The five pairs below it
are the five regular polyhedra; the three pairs on it are the tilings of the plane.

The method: the program lists the integer pairs 3 <= p, q <= 7 with 1/p + 1/q > 1/2 and with = 1/2, and checks the
lists.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

PTS = [(p, q) for p in range(3, 8) for q in range(3, 8)]
IN = [(p, q) for p, q in PTS if Fr(1, p) + Fr(1, q) > Fr(1, 2)]
ON = [(p, q) for p, q in PTS if Fr(1, p) + Fr(1, q) == Fr(1, 2)]
assert sorted(IN) == [(3, 3), (3, 4), (3, 5), (4, 3), (5, 3)]
assert sorted(ON) == [(3, 6), (4, 4), (6, 3)]
NAMES = {(3, 3): "tetra", (4, 3): "cube", (3, 4): "octa", (5, 3): "dodeca", (3, 5): "icosa"}
WHERE = {(3, 3): "left", (4, 3): "below", (3, 4): "left", (5, 3): "below", (3, 5): "left"}

ALT = ("A grid of points (p, q) for p and q from 3 to 7, with the curve 1/p + 1/q = 1/2. The five points (3,3), "
       "(4,3), (3,4), (5,3), (3,5) lie below the curve and are labelled with the five solids. The points (4,4), "
       "(3,6), (6,3) lie on the curve and are hollow.")


@figure("g2-isp-schlafli", size=(2.9, 2.7), alt=ALT)
def schlafli(c):
    c.axes(2, 7.4, 2, 7.4, xlabel="p", ylabel="q", xticks=range(3, 8), yticks=range(3, 8), origin=(2, 2),
           zero="")
    c.function(lambda p: 2 + 4 / (p - 2), 2.55, 7.4, ymax=7.4, color="accent")
    c.label((2.6, 7.4), r"\tfrac1p+\tfrac1q=\tfrac12", pos="right", color="accent")
    for pq in PTS:
        if pq in IN:
            c.point(pq, color="accent")
            c.text(pq, NAMES[pq], pos=WHERE[pq], size="scriptsize")
        elif pq in ON:
            c.point(pq, hollow=True)
        else:
            c.point(pq, color="muted", r=0.9)
