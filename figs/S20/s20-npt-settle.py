"""S20, Chapter 1, fig:npt-settle (05-npt-behaviour.md).

The decreasing sequence (n + 1)/n for n = 1 to 20, and the band of heights from 0.9 to 1.1 around 1. The term
1 + 1/n is inside the band exactly when n > 10, so the dots from n = 11 on lie in it.
"""
from mhb.figlib import FULL, figure

pts = [(n, (n + 1) / n) for n in range(1, 21)]
inside = [n for n, v in pts if 0.9 < v < 1.1]
assert inside == list(range(11, 21))
assert all(b[1] < a[1] for a, b in zip(pts, pts[1:]))
SY = 4.0                     # one unit of height is drawn SY units high
Y0 = 0.8                     # the height at the bottom of the window


def Y(v):
    return (v - Y0) * SY


@figure("s20-npt-settle", size=(FULL * 0.85, 2.3), aspect="auto", alt="Dots of (n + 1)/n for n from 1 to 20. They start at 2, 1.5, 1.33 and fall towards 1. A grey band of heights from 0.9 to 1.1 is shaded; the dots from n = 11 on lie inside it.")
def settle(c):
    c.region([(0, Y(0.9)), (20.6, Y(0.9)), (20.6, Y(1.1)), (0, Y(1.1))], color="muted", k=0.85)
    c.axes(0, 20.6, 0, Y(2.05), xlabel="n", ylabel="", xticks=[1, 5, 10, 15, 20], yticks=[Y(v) for v in (0.9, 1, 1.1, 1.5, 2)],
           yticklabels=["0.9", "1", "1.1", "1.5", "2"], zero="0.8")
    c.segment((0, Y(1)), (20.6, Y(1)), color="muted", dash="dashed")
    c.points([(n, Y(v)) for n, v in pts], color="accent", r=2.0)
    c.label((11, Y(1.1)), r"\text{from } n = 11 \text{ on, inside the band}", pos="above right", size="footnotesize")
