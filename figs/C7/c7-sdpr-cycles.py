"""C7, Chapter 11, fig:sdpr-cycles. The part of the edges in the program and in a largest cut, for cycles.

The program checks the closed formula against the largest eigenvalue of the Laplacian, the values for the triangle and for
the cycle with five vertices, and the quotients 0.8889, 0.8845 and 0.9018."""

import math

import numpy as np
from mhb.figlib import WIDE, figure

NS = range(3, 16)


def value(n):
    return n if n % 2 == 0 else n / 2 * (1 + math.cos(math.pi / n))


for n in NS:
    L = 2 * np.eye(n) - np.roll(np.eye(n), 1, 0) - np.roll(np.eye(n), -1, 0)
    assert abs(value(n) - n * np.linalg.eigvalsh(L)[-1] / 4) < 1e-9
SDP = {n: value(n) / n for n in NS}
CUT = {n: 2 * (n // 2) / n for n in NS}
assert abs(value(3) - 2.25) < 1e-9 and f"{value(5):.4f}" == "4.5225"
assert [f"{CUT[n] / SDP[n]:.4f}" for n in (3, 5, 7)] == ["0.8889", "0.8845", "0.9018"]
assert all(CUT[n] / SDP[n] > CUT[5] / SDP[5] for n in NS if n != 5)

ALT = ("A plot for cycles with 3 to 15 vertices and values from 0.6 to 1. The solid line with circles has 0.75 for 3, "
       "0.905 for 5, 0.950 for 7 and 0.989 for 15 vertices, and 1 for all even numbers. The dashed line with squares has "
       "0.667 for 3, 0.8 for 5, 0.857 for 7 and 0.933 for 15 vertices, and 1 for all even numbers.")
assert [f"{SDP[n]:.3f}" for n in (3, 5, 7, 15)] == ["0.750", "0.905", "0.950", "0.989"]
assert [f"{CUT[n]:.3f}" for n in (3, 5, 7, 15)] == ["0.667", "0.800", "0.857", "0.933"]


@figure("c7-sdpr-cycles", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def cycles(c):
    c.view(1.6, 18.2, 0.565, 1.06)
    c.axes(2.5, 15, 0.6, 1, xlabel="n", ylabel="", origin=(2.4, 0.6), zero="", xticks=list(NS),
           yticks=[0.7, 0.8, 0.9, 1], yticklabels=["0.7", "0.8", "0.9", "1"], over=0.0)
    c.polyline([(n, CUT[n]) for n in NS], color="series2", width=1.0, dash="dashed")
    c.polyline([(n, SDP[n]) for n in NS], color="series1", width=1.2)
    for n in NS:
        x, y, sx, sy = n, CUT[n], 0.11, 0.0068
        c.polygon([(x - sx, y - sy), (x + sx, y - sy), (x + sx, y + sy), (x - sx, y + sy)], fill="series2",
                  color="series2", width=0.4)
        c.point((n, SDP[n]), color="series1", r=1.9)
    c.text((15, SDP[15]), "program", pos="right", color="series1", gap=5)
    c.text((15, CUT[15]), "largest cut", pos="right", color="series2", gap=5)
