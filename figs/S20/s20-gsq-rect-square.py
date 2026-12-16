"""S20, Chapter 4, fig:gsq-rect-square (04-gsq-middle.md).

A rectangle with sides 4 and 9 and a square with side 6, drawn to scale. Both have area 36, so 6 is the
geometric mean of 4 and 9.
"""
from mhb.figlib import figure

A, C = 4, 9
B = (A * C) ** 0.5
assert B == 6 and A * C == B * B
R = [(0, 0), (C, 0), (C, A), (0, A)]
G = 2.0
S = [(C + G, 0), (C + G + B, 0), (C + G + B, B), (C + G, B)]


@figure("s20-gsq-rect-square", size=(4.0, 1.75), alt="On the left a rectangle 9 wide and 4 high. On the right a square with side 6. Both are shaded and marked area 36.")
def rect_square(c):
    c.region(R, color="accent", k=0.8, edge="ink")
    c.region(S, color="accent", k=0.6, edge="ink")
    c.label((C / 2, 0), "9", pos="below", size="footnotesize")
    c.label((0, A / 2), "4", pos="left", size="footnotesize")
    c.label((C + G + B / 2, 0), "6", pos="below", size="footnotesize")
    c.label((C + G, B / 2), "6", pos="left", size="footnotesize")
    c.text((C / 2, A / 2), "area 36", size="footnotesize")
    c.text((C + G + B / 2, B / 2), "area 36", size="footnotesize")
