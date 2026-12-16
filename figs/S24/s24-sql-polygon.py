"""S24, Chapter 8, fig:sql-polygon (05-sql-e.md).

Regular polygons with n sides inside the unit circle, for n = 6 and n = 12. Each side is 2 sin(pi/n), so half the
perimeter is p_n = n sin(pi/n): p_6 = 3 and p_12 = 6 (sqrt 6 - sqrt 2)/2 = 3.1058. The p_n tend to pi.
"""
import math

from mhb.figlib import WIDE, figure, tint


def p(n):
    return n * math.sin(math.pi / n)


assert abs(p(6) - 3) < 1e-12 and abs(p(12) - 3 * (math.sqrt(6) - math.sqrt(2))) < 1e-12

ALT = ("Two panels, each a unit circle with a regular polygon inside it, its corners on the circle. Panel a: a "
       "hexagon, half perimeter 3. Panel b: a regular polygon with twelve sides, half perimeter about 3.106, much "
       "closer to the circle.")


@figure("s24-sql-polygon", size=(WIDE, 1.9), panels=2, aspect="equal", alt=ALT)
def polygon(a, b):
    for cv, n in ((a, 6), (b, 12)):
        cv.circle((0, 0), 1, color="muted")
        pts = [(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)) for k in range(n)]
        cv.polygon(pts, fill=tint("accent", 0.85), color="accent")
        cv.segment((0, 0), pts[0], color="ink")
        cv.segment((0, 0), pts[1], color="ink")
        cv.point((0, 0), color="ink", r=1.3)
        cv.caption = f"$n = {n},\\ p_{{{n}}} = {p(n):.3f}$"
