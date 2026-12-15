"""T1, Chapter 9, fig:dio-right-triangle. Right triangles with rational sides and areas 6, 5 and 7.

The triangles have legs (3, 4), (3/2, 20/3) and (24/5, 35/12) and hypotenuses 5, 41/6 and 337/60. The program
checks the theorem of Pythagoras and the areas with exact fractions, and draws the three triangles to one scale.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

TRI = [(F(3), F(4), F(5), 6), (F(3, 2), F(20, 3), F(41, 6), 5), (F(24, 5), F(35, 12), F(337, 60), 7)]
assert all(a * a + b * b == c * c and a * b / 2 == n for a, b, c, n in TRI)

LAB = [("3", "4", "5"), (r"\tfrac32", r"\tfrac{20}{3}", r"\tfrac{41}{6}"),
       (r"\tfrac{24}{5}", r"\tfrac{35}{12}", r"\tfrac{337}{60}")]

ALT = ("Three right triangles drawn to one scale, each with the right angle at the bottom left. The first has legs "
       "3 and 4, hypotenuse 5 and area 6. The second has legs 3/2 and 20/3, hypotenuse 41/6 and area 5. The third "
       "has legs 24/5 and 35/12, hypotenuse 337/60 and area 7.")


@figure("t1-dio-right-triangle", size=(FULL, 2.2), aspect="equal", alt=ALT)
def plot(c):
    x0 = [0.0, 5.6, 9.6]
    for (a, b, cc, n), (la, lb, lc), x in zip(TRI, LAB, x0):
        a, b = float(a), float(b)
        c.region([(x, 0), (x + a, 0), (x, b)], color="accent", k=0.2, edge="ink")
        c.right_angle((x, 0), (x + a, 0), (x, b))
        c.label((x + a / 2, 0), la, pos="below", size="scriptsize")
        c.label((x, b / 2), lb, pos="left", size="scriptsize")
        c.label((x + a / 2, b / 2), lc, pos="above right", size="scriptsize")
        c.label((x + a / 4, b / 4), f"{n}", pos="center", size="scriptsize", color="accent")
