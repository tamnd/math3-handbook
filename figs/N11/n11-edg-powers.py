"""N11, Chapter 9, fig:edg-powers. The mean of order p of the values 1 to 16, for p from minus to plus infinity."""

import math

from mhb.figlib import FULL, figure

VALUES = range(1, 17)
P0 = 0.5


def mean(p):
    if abs(p) < 1e-9:
        return math.exp(sum(math.log(v) for v in VALUES) / 16)
    m = 1 if p < 0 else 16
    return m * (sum((v / m) ** p for v in VALUES) / 16) ** (1 / p)


def place(p):
    return p / (abs(p) + 2)


def back(s):
    return 2 * s / (1 - abs(s))


CURVE = [(s, mean(back(s))) for s in (-0.995 + 1.99 * i / 200 for i in range(201))]
assert all(a[1] < b[1] for a, b in zip(CURVE, CURVE[1:])) and abs(mean(1) - 8.5) < 1e-12
assert CURVE[0][1] < 1.01 and CURVE[-1][1] > 15.8 and abs(back(place(-3)) + 3) < 1e-12

ALT = ("An increasing curve from 1 at p = minus infinity to 16 at p = infinity. The points at -p_0 and p_0 near the "
       "middle are marked. An arrow goes from -p_0 to the left end and one from p_0 to the right end. A short bridge "
       "joins the two points.")


@figure("n11-edg-powers", size=(FULL * 0.85, 2.6), aspect="auto", alt=ALT)
def draw(c):
    a, b = place(-P0), place(P0)
    c.axes(-1, 1, 0, 16.5, xlabel="p", ylabel="", origin=(-1, 0), xticks=[-1, place(-4), a, b, place(4), 1],
           xticklabels=[r"-\infty", "-4", "-p_0", "p_0", "4", r"\infty"], yticks=[1, 4, 8, 12, 16], over=0.07)
    c.path([(-1, 1)] + CURVE + [(1, 16)], color="accent", width=1.4)
    for s in (a, b):
        c.segment((s, 0), (s, mean(back(s))), color="muted", width=0.6, dash="dotted")
        c.point((s, mean(back(s))), color="ink", r=2.2)
    c.path([(s, mean(back(s)) + 1.3) for s in (a - 0.08 - (0.86 + a) * i / 40 for i in range(41))], color="ink",
           width=0.9, arrow="->")
    c.path([(s, mean(back(s)) + 1.3) for s in (b + 0.02 + (0.9 - b) * i / 40 for i in range(41))], color="ink",
           width=0.9, arrow="->")
    ya, yb = mean(-P0), mean(P0)
    c.path([(a + (b - a) * i / 30, ya + (yb - ya) * i / 30 + 7.6 * (i / 30) * (1 - i / 30)) for i in range(1, 30)],
           color="ink", width=0.9, dash="dashed")
    c.text((a - 0.02, 10.4), "bridge", size="footnotesize")
    c.text((-0.62, 5), "iteration", size="footnotesize")
    c.text((0.36, 13.7), "iteration", size="footnotesize")
