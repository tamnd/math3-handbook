"""S14, Chapter 7, fig:sub-field. A field of width x m and length 3x - 4 m with perimeter 64 m: x = 9, length 23."""

from mhb.figlib import FILL, FULL, figure, tint
from _s14 import LINE

X = 9
Y = 3 * X - 4


@figure("s14-sub-field", size=(FULL * 0.55, 1.6), alt="A long rectangle, the field. Its short side is labelled x m, and x = 9. Its long side is labelled y = 3x - 4 m, and y = 23. Inside the field are the words perimeter 64 m.")
def field(c):
    assert 2 * X + 2 * Y == 64 and Y == 23
    pts = [(0, 0), (Y, 0), (Y, X), (0, X)]
    c.polygon(pts, fill=tint("accent", 0.85), color=None, layer=FILL)
    c.path(pts, color="accent", width=LINE, closed=True)
    c.label((Y / 2, 0), "y = 3x - 4 \\text{ m}", pos="below", size="small")
    c.label((Y / 2, X), "y = 23", pos="above", size="small", color="accent")
    c.label((0, X / 2), "x \\text{ m}", pos="left", size="small")
    c.label((Y, X / 2), "x = 9", pos="right", size="small", color="accent")
    c.text((Y / 2, X / 2), "perimeter 64 m", size="small")
