"""S19, Chapter 10, fig:dha-rational (04-dha-tangent-half.md).

Lines through A = (-1, 0) with the slopes t = 1/3, 1/2, 2/3 meet the unit circle again at
((1 - t^2)/(1 + t^2), 2t/(1 + t^2)) = (4/5, 3/5), (3/5, 4/5), (5/13, 12/13).
"""
from fractions import Fraction as Fr

from mhb.figlib import figure

A = (-1.0, 0.0)
pts = {}
for t in (Fr(1, 3), Fr(1, 2), Fr(2, 3)):
    x, y = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
    assert x * x + y * y == 1 and y == t * (x + 1)
    pts[t] = (x, y)
assert pts[Fr(1, 3)] == (Fr(4, 5), Fr(3, 5)) and pts[Fr(1, 2)] == (Fr(3, 5), Fr(4, 5))
assert pts[Fr(2, 3)] == (Fr(5, 13), Fr(12, 13))
names = {Fr(1, 3): "(\\tfrac45, \\tfrac35)", Fr(1, 2): "(\\tfrac35, \\tfrac45)", Fr(2, 3): "(\\tfrac{5}{13}, \\tfrac{12}{13})"}
where = {Fr(1, 3): "right", Fr(1, 2): "above right", Fr(2, 3): "above"}


@figure("s19-dha-rational", size=(3.4, 2.5), aspect="equal", alt="The upper half of the unit circle and three lines from the point A = (-1, 0) with the slopes 1/3, 1/2 and 2/3. They meet the circle again at the points (4/5, 3/5), (3/5, 4/5) and (5/13, 12/13), whose coordinates are fractions.")
def rational(c):
    c.axes(-1.25, 1.4, -0.25, 1.25, xticks=[1], yticks=[1], halo=True)
    c.arc((0, 0), 1, 0, 180, color="muted")
    for t, (x, y) in pts.items():
        c.segment(A, (float(x), float(y)), color="accent")
        c.point((float(x), float(y)), names[t], pos=where[t], size="footnotesize")
    c.point(A, "A", pos="below left")
    c.label((-0.35, 0.22), "t = \\tfrac13", pos="below right", color="accent", size="footnotesize")
