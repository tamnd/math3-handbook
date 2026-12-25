"""D7, Chapter 9, fig:capm-rates. The upper and lower bounds for the rate of cap sets by the year of the journal article: upper 3,
then 2.7552 from 2017; lower 2.2173 (Edel 2004), 2.2180 (Tyrrell 2023), 2.2202 (Romera-Paredes and others 2024), and 2.2203 as a
claim of a preprint of 2025. Checked: the values increase or decrease as drawn, and 2.7552 is above the minimum of
t^(-2/3)(1 + t + t^2)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

LOWER = [(2004, 2.2173), (2023, 2.2180), (2024, 2.2202)]
CLAIM = (2025, 2.2203)
UPPER = 2.7552
r = 0.84
assert UPPER > (1 + r**3 + r**6) / r**2 > 2.7551
assert abs((3 / 8) * (207 + 33 * math.sqrt(33)) ** (1 / 3) - 2.755105) < 1e-6
assert all(a[0] < b[0] and a[1] < b[1] for a, b in zip(LOWER, LOWER[1:] + [CLAIM]))
END = 2027

ALT = ("Two panels over the years. On the left, from 2000 to 2027, the upper bound is 3 until 2017 and then 2.7552, "
       "and the lower bound is near 2.22 from 2004 on. On the right the scale is much finer, and the lower bound has "
       "steps at 2004, 2023 and 2024. A hollow point at 2025 is a little higher.")


def lower(c):
    pts = []
    for (y, v), (z, _) in zip(LOWER, LOWER[1:] + [(END, 0)]):
        pts += [(y, v), (z, v)]
    c.polyline(pts, color="accent", width=style.CURVE)


@figure("d7-capm-rates", size=(FULL, 2.5), panels=2, aspect="auto", share=False, alt=ALT)
def draw(p, q):
    p.axes(2000, END, 2, 3.1, xlabel="", ylabel="", xticks=[2004, 2017], yticks=[2, 2.2, 2.4, 2.6, 2.8, 3], origin=(2000, 2),
           over=0)
    p.polyline([(2000, 3), (2017, 3), (2017, UPPER), (END, UPPER)], color="ink", width=style.CURVE)
    p.region([(2004, LOWER[0][1]), (END, LOWER[-1][1]), (END, UPPER), (2017, UPPER), (2017, 3), (2004, 3)], color="grey", k=0.9)
    lower(p)
    p.label((2022, UPPER), "2.7552", pos="above", size="footnotesize")
    p.label((2014, LOWER[0][1]), "2.2173", pos="below", color="accent", size="footnotesize")
    q.axes(2000, END, 2.2165, 2.221, xlabel="", ylabel="", xticks=[2004, 2023], yticks=[2.217, 2.218, 2.219, 2.22],
           origin=(2000, 2.2165), over=0)
    lower(q)
    for z in LOWER:
        q.point(z, color="accent")
    q.point(CLAIM, color="ink", hollow=True, r=2.4)
    q.label(LOWER[0], "2.2173", pos="above", color="accent", size="footnotesize")
    q.label(LOWER[1], "2.2180", pos="above left", color="accent", size="footnotesize")
    q.label(LOWER[2], "2.2202", pos="left", color="accent", size="footnotesize")
