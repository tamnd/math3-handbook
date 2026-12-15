"""S19, Chapter 5, fig:uci-signs (02-uci-unit-circle.md).

The signs of sin, cos and tan in the four quadrants: x is cos, y is sin, and tan = y / x.
"""
from mhb.figlib import figure

signs = {}
for qx, qy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
    signs[(qx, qy)] = (qy > 0, qx > 0, qx * qy > 0)     # sin, cos, tan positive?
assert signs[(1, 1)] == (True, True, True) and signs[(-1, 1)] == (True, False, False)
assert signs[(-1, -1)] == (False, False, True) and signs[(1, -1)] == (False, True, False)


def word(p):
    return "+" if p else "-"


@figure("s19-uci-signs", size=(2.8, 2.4), alt="The four quadrants. In the first quadrant sin, cos and tan are all positive. In the second only sin is positive. In the third only tan is positive. In the fourth only cos is positive.")
def sign_chart(a):
    a.axes(-2, 2, -1.6, 1.6, xticks=(), yticks=(), zero="")
    for (qx, qy), (s, c, t) in signs.items():
        cx, cy = qx * 1.0, qy * 0.8
        a.label((cx, cy + 0.3), f"\\sin\\ {word(s)}", pos="center", size="footnotesize", color="accent" if s else "ink")
        a.label((cx, cy), f"\\cos\\ {word(c)}", pos="center", size="footnotesize", color="accent" if c else "ink")
        a.label((cx, cy - 0.3), f"\\tan\\ {word(t)}", pos="center", size="footnotesize", color="accent" if t else "ink")
