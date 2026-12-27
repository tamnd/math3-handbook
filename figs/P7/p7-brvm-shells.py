"""P7, Chapter 11, fig:brvm-shells. (a) The three parts of a parameter set in the proof of lem:brvm-tests. (b) For n = 100 values
from N(theta, 1) and the test that rejects for |mean| >= 0.25, the logarithm of the error of the second kind and the bound
-n min(theta^2, 1)/8. The program finds the point from which the bound holds.
"""

import math

from mhb.figlib import FULL, figure, tint

N, CUT, C = 100, 0.25, 1 / 8


def log_upper(x):
    """ln P(Z > x) for a standard normal Z."""
    return math.log(math.erfc(x / math.sqrt(2)) / 2)


def log_error(t):
    """ln P(|mean| < CUT) for the mean of N values from N(t, 1), t >= 0."""
    s = math.sqrt(N)
    a, b = log_upper(s * (t - CUT)), log_upper(s * (t + CUT))
    return a + math.log1p(-math.exp(b - a))


def bound(t):
    return -C * N * min(t * t, 1)


lo, hi = 0.25, 0.5
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (lo, mid) if log_error(mid) < bound(mid) else (mid, hi)
START = hi
assert abs(START - 0.286) < 5e-4
assert all(log_error(START + 0.001 * i) < bound(START + 0.001 * i) for i in range(1, 1200))

LOW = -30.0
EXACT = [(0.01 * i, log_error(0.01 * i)) for i in range(120) if log_error(0.01 * i) >= LOW]
BLOB = [(3.3 * math.cos(t) + 0.35 * math.cos(2 * t) + 0.3, 1.75 * math.sin(t) + 0.2 * math.sin(3 * t) + 0.1 * math.cos(t))
        for t in (2 * math.pi * i / 90 for i in range(90))]
DELTA, SMALL = 1.25, 0.6
assert min(math.hypot(x, y) for x, y in BLOB) > DELTA + 0.1

ALT = ("(a) A rounded region with a shaded disc around the point theta 0 and a dashed circle with the radius delta around the disc. The ring between "
       "them has the word score, and the part outside has the word blocks. (b) A solid curve starts at 0 and falls faster and faster to minus 30 near 0.99. "
       "A dashed parabola falls to minus 12.5 at 1 and is flat from there on. The curves cross at 0.286, and then the solid one is lower.")


@figure("p7-brvm-shells", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def shells(a, b):
    a.aspect = "equal"
    a.region(BLOB, color="ink", k=0.93, edge="ink", width=0.8)
    a.circle((0, 0), SMALL, color="accent", width=0.8, fill=tint("accent", 0.6))
    a.circle((0, 0), DELTA, color="ink", width=0.8, dash="dashed")
    a.point((0, 0), "\\theta_0", pos="right", size="footnotesize")
    a.text((0, 0.92), "score", size="footnotesize")
    a.text((2.45, 0.1), "blocks", size="footnotesize")
    a.label((DELTA * math.cos(-0.75), DELTA * math.sin(-0.75)), "\\delta", pos="below right", size="footnotesize")
    a.label((-2.15, 0.0), "\\Theta", pos="center")
    a.caption = "the parts of the parameter set"
    b.axes(0, 1.4, LOW, 1.8, xlabel="\\theta", ylabel="", xticks=[0.29, 1], yticks=[-30, -20, -12.5, 0], over=0.1, zero="",
           origin=(0, LOW))
    b.helper((START, LOW), (START, bound(START)))
    b.curve(EXACT)
    b.curve([(0.02 * i, bound(0.02 * i)) for i in range(71)], color="ink", dash="dashed", width=0.9)
    b.caption = "logarithm of the error"
