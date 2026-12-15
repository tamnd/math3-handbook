"""S9, Chapter 10, fig:scl-bar. A scale bar for 1 : 25,000 (2 cm is 500 m) and a strip of paper with the length
of the path, 6.4 cm, laid along it: the end is at 1.6 km."""

from mhb.figlib import FULL, figure
from s9kit_scl import scale_bar


@figure("s9-scl-bar", size=(FULL, 1.6), alt="A scale bar with marks 0, 500 m, 1 km, 1.5 km and 2 km, each 2 cm apart. Above it a strip of paper from 0 to 6.4 cm. The end of the strip points to 1.6 km on the bar.")
def bar(c):
    end = 6.4
    assert end * 250 == 1600
    scale_bar(c, (0, 0), 1.0, ["0", "", "500 m", "", "1 km", "", "1.5 km", "", "2 km"])
    c.polygon([(0, 0.55), (end, 0.55), (end, 1.05), (0, 1.05)], fill="white", color="ink", width=0.7)
    c.text((end / 2, 0.8), "strip of paper", pos="center", size="footnotesize")
    c.path([(0, 0.4), (0, 1.2)], color="accent", width=0.9)
    c.path([(end, 0.4), (end, 1.2)], color="accent", width=0.9)
    c.text((end, 1.15), "the path: 6.4 cm", pos="above", size="small", color="accent")
    c.path([(end, 0.45), (end, -0.05)], color="accent", width=0.8, arrow="->")
    c.text((end + 0.05, -0.7), "1.6 km", pos="right", size="small", color="accent")
