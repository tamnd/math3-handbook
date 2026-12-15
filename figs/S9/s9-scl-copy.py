"""S9, Chapter 10, fig:scl-copy. A map and a copy at twice the size: the path is 3 cm and then 6 cm, but the scale
bar doubles too, so the path reaches 750 m on both."""

from mhb.figlib import FULL, figure
from s9kit_scl import scale_bar

MARKS = ["0", "250", "500", "750", "1000 m"]


def side(c, k, words):
    path = 3 * k
    assert path / k * 250 == 750
    scale_bar(c, (0, 0), 1.0 * k, MARKS, size="footnotesize")
    y = 0.95
    c.path([(0, y), (path, y)], color="ink", width=1.1, dash="dashed")
    c.point((0, y), r=2.2)
    c.point((path, y), r=2.2)
    c.text((path / 2, y + 0.1), words, pos="above", size="small", color="accent")
    c.path([(path, y - 0.15), (path, 0.3)], color="accent", width=0.7, arrow="->")


@figure("s9-scl-copy", size=(FULL, 1.6), panels=2, ratios=(5.2, 9.2), share=True, alt="Left: a path of 3 cm above a scale bar with 1 cm for 250 m; the path ends at 750 m. Right: the copy at twice the size, a path of 6 cm above a scale bar with 2 cm for 250 m; the path ends at 750 m too.")
def copy(a, b):
    side(a, 1, "3 cm")
    a.caption = "the map"
    side(b, 2, "6 cm")
    b.caption = "the copy, twice the size"
