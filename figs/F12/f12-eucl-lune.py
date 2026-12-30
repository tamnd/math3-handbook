"""F12, Chapter 3, fig:eucl-lune. The lune on the side of a square inscribed in a circle (Heath 1921, vol. I,
pp. 185 and 191-192): the side AB of the inscribed square subtends a quarter of the circle with center O. On AB
as diameter stands a semicircle outside the circle. The lune between the semicircle and the arc AB has the area
of the triangle AOB. The program checks the areas numerically."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

R = 1.0
O = (0.0, 0.0)
A, B = (R, 0.0), (0.0, R)
M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
rho = math.hypot(A[0] - B[0], A[1] - B[1]) / 2  # radius of the semicircle on AB
semicircle = math.pi * rho ** 2 / 2
sector = math.pi * R ** 2 / 4
triangle = R * R / 2
segment = sector - triangle
lune = semicircle - segment
assert math.isclose(semicircle, sector) and math.isclose(lune, triangle)
# The semicircle lies outside the circle, so the lune is the part of it outside the circle.
far = (M[0] + rho / math.sqrt(2), M[1] + rho / math.sqrt(2))
assert math.hypot(*far) > R
ang = math.degrees(math.atan2(A[1] - M[1], A[0] - M[0]))  # -45: the semicircle runs from A to B through far
outer = [(M[0] + rho * math.cos(math.radians(t)), M[1] + rho * math.sin(math.radians(t)))
         for t in [ang + 180 * k / 60 for k in range(61)]]
inner = [(R * math.cos(math.radians(t)), R * math.sin(math.radians(t))) for t in [90 - 90 * k / 60 for k in range(61)]]

ALT = ("A quarter of a circle with center O and the radii OA and OB at right angles. The chord AB is the side of "
       "the inscribed square. A semicircle on AB bulges outward beyond the arc AB. The crescent between the "
       "semicircle and the arc is tinted, and the triangle AOB is tinted in another color.")


@figure("f12-eucl-lune", size=(2.6, 2.4), aspect="equal", alt=ALT)
def draw(cv):
    cv.region(outer + inner[1:-1], color="series1")
    cv.region([O, A, B], color="series2")
    cv.arc(O, R, -20, 110, color="muted", width=style.CTRL, dash="dashed")
    cv.arc(O, R, 0, 90, color="ink", width=style.CURVE)
    cv.curve(outer, color="ink", width=style.CURVE)
    cv.polygon([O, A, B], color="ink", width=style.VECTOR)
    cv.point(O, "O", pos="below left")
    cv.point(A, "A", pos="below right")
    cv.point(B, "B", pos="above left")
