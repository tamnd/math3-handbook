"""N16, Chapter 1, fig:mps-ulam. Ulam's method for the golden map with 16, 64 and 256 cells.

The program runs the method and computes the L1 distance to the exact density. It asserts the errors 0.0297, 0.0247
and 0.0058 of the text.
"""

import math

from mhb.figlib import FULL, figure

PHI = (1 + math.sqrt(5)) / 2
A, B = (5 + 3 * math.sqrt(5)) / 10, (5 + math.sqrt(5)) / 10


def ulam(n, steps=200):
    p = [1 / n] * n
    for _ in range(steps):
        q = [0.0] * n
        for i, mass in enumerate(p):
            u, v = PHI * i, PHI * (i + 1)
            for j in range(math.floor(u), math.ceil(v)):
                q[j % n] += mass * (min(v, j + 1) - max(u, j)) / PHI
        p = q
    return [n * t for t in p]


def error(d):
    n, s = len(d), 0.0
    for i, v in enumerate(d):
        a, b = i / n, (i + 1) / n
        m = min(max(1 / PHI, a), b)
        s += abs(v - A) * (m - a) + abs(v - B) * (b - m)
    return s


RUNS = {n: ulam(n) for n in (16, 64, 256)}
for n, want in ((16, 0.0297), (64, 0.0247), (256, 0.0058)):
    assert abs(error(RUNS[n]) - want) < 5e-5 and abs(sum(RUNS[n]) / n - 1) < 1e-9

ALT = ("Three panels with a step curve and a dashed curve with two levels, 1.17 on the left of 0.62 and 0.72 on the "
       "right. The step curve with 16 cells differs from the dashed one near the jump and near both ends, with 64 "
       "cells it has smaller steps, and with 256 cells the two curves are nearly the same.")


@figure("n16-mps-ulam", size=(FULL, 2.0), panels=3, share=True, aspect="auto", alt=ALT)
def ulams(*cs):
    for c, n in zip(cs, RUNS):
        c.axes(0, 1, 0, 1.46, xlabel="x", ylabel="", xticks=[1 / PHI, 1], xticklabels=[r"\tfrac1\varphi", "1"],
               yticks=[0.5, 1], yticklabels=["0.5", "1"], over=0.0)
        pts = [q for i, v in enumerate(RUNS[n]) for q in ((i / n, v), ((i + 1) / n, v))]
        c.polyline(pts, color="accent", width=1.1)
        c.segment((0, A), (1 / PHI, A), color="ink", width=0.8, dash="dashed")
        c.segment((1 / PHI, A), (1 / PHI, B), color="ink", width=0.8, dash="dashed")
        c.segment((1 / PHI, B), (1, B), color="ink", width=0.8, dash="dashed")
        c.text((0.5, 1.5), f"{n} cells", pos="above", size="scriptsize")
        c.text((0.03, 0.2), f"error {error(RUNS[n]):.4f}", pos="right", size="scriptsize")
