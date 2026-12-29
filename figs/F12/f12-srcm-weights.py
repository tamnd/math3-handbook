"""F12, Chapter 1, fig:srcm-weights. Two dates of one object, 1000 +- 20 and 1100 +- 40 years. Their weights 1/s^2
are in the ratio 4 : 1, drawn as the heights of the bars, so the weighted mean 1020 lies four times nearer the precise
date than the other; the plain mean 1050 is marked for comparison."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

T = [1000.0, 1100.0]
S = [20.0, 40.0]
W = [1 / s ** 2 for s in S]
MEAN = sum(w * t for w, t in zip(W, T)) / sum(W)
ERR = 1 / math.sqrt(sum(W))
PLAIN = sum(T) / 2
assert math.isclose(W[0] / W[1], 4.0, rel_tol=1e-12)
assert math.isclose(MEAN, 1020.0, rel_tol=1e-12)
assert math.isclose(ERR, 17.89, abs_tol=0.005)
assert math.isclose((MEAN - T[0]) * W[0], (T[1] - MEAN) * W[1], rel_tol=1e-12)  # the balance of the lever

X0, X1 = 940.0, 1160.0
H = 1.0  # height of the bar of the larger weight
U = 100.0  # years per unit on the page


def x(t):
    return (t - X0) / U


ALT = ("A horizontal axis of years from 950 to 1150. Above 1000 stands a tall bar and above 1100 a bar a quarter as "
       "tall: the heights are the weights 1 over sigma squared. Below the axis, on two rows, intervals show one sigma, "
       "20 years and 40 years. A third interval marks the weighted mean 1020 with its error 17.9 years, and "
       "a hollow mark shows the plain mean 1050.")


@figure("f12-srcm-weights", size=(4.25, 2.3), aspect="equal", alt=ALT)
def draw(c):
    c.segment((x(X0), 0), (x(X1), 0), color="ink", width=style.AXIS)
    for t in (950, 1000, 1050, 1100, 1150):
        c.tick((x(t), 0))
        c.label((x(t), 0), str(t), pos="below", size="footnotesize")
    for t, s, w, col in zip(T, S, W, ("series1", "series2")):
        h = H * w / W[0]
        c.segment((x(t), 0.0), (x(t), h), color=col, width=3.0)
        y = -0.45 if t == T[0] else -0.75
        c.segment((x(t - s), y), (x(t + s), y), color=col, width=style.VECTOR)
        c.point((x(t), y), color=col)
        name = "t_1" if t == T[0] else "t_2"
        c.label((x(t + s), y), rf"{name}\pm {int(s)}", pos="right", color=col, size="footnotesize")
        c.label((x(t), h), rf"w=1/{int(s)}^2", pos="above", color=col, size="footnotesize")
    y = -1.05
    c.segment((x(MEAN - ERR), y), (x(MEAN + ERR), y), color="series3", width=style.VECTOR)
    c.point((x(MEAN), y), color="series3", r=2.2)
    c.label((x(MEAN + ERR), y), r"\bar t=1020\pm 17.9", pos="right", color="series3", size="footnotesize")
    c.point((x(PLAIN), 0), hollow=True, color="muted", r=2.2)
    c.label((x(PLAIN), 0.0), r"\tfrac12(t_1+t_2)", pos="above", color="muted", size="footnotesize")
