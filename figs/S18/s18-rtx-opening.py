"""S18, Chapter 2, fig:rtx-opening (index.md).

(a) A cube of volume 1 (edge 1) next to a cube of volume 2 (edge 2^(1/3) = 1.2599...). (b) The points (n, 2^n) for n = -2, ..., 2, and a
hollow point (1/3, 2^(1/3)) between them.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s18_rtx import cube  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

E = 2 ** (1 / 3)
assert abs(E ** 3 - 2) < 1e-12 and 1.25 < E < 1.26
assert 2 ** 0 < E < 2 ** 1


@figure("s18-rtx-opening", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1), aspect="auto", alt="Left: a small cube with edge 1 metre and volume 1 cubic metre beside a larger cube with volume 2 cubic metres and edge about 1.26 metres. Right: dots at the points (n, 2 to the n) for whole n from -2 to 2, and a hollow dot at x = 1/3 with the height of the cube root of 2.")
def opening(a, b):
    a.view(-0.2, 3.4, -0.45, 1.9)
    cube(a, 0, 0, 1)
    a.label((0.5, 0.5), r"1\ \mathrm{m}^3", pos="center")
    a.label((0.5, 0), r"1\ \mathrm{m}", pos="below")
    cube(a, 1.6, 0, E)
    a.label((1.6 + E / 2, E / 2), r"2\ \mathrm{m}^3", pos="center")
    a.label((1.6 + E / 2, 0), r"\sqrt[3]{2} \approx 1.26\ \mathrm{m}", pos="below")
    a.caption = "the tank"
    b.axes(-2.4, 2.6, 0, 4.6, xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4])
    for n in range(-2, 3):
        b.point((n, 2.0 ** n), color="ink")
    b.point((1 / 3, E), color="accent", hollow=True, r=2.2)
    b.label((1 / 3, E), r"\left(\tfrac{1}{3},\ \sqrt[3]{2}\right)?", pos="right", color="accent")
    b.caption = "powers of 2"
