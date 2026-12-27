"""P7, Chapter 6, fig:dlth-three-tests. The largest log-likelihood of the table with the rows (12, 8) and (5, 15) for each value
of the log odds ratio, minus its maximum. The program computes the drop 2.567, the distance 1.504 and the slope 3.5 at 0.
"""

import math

from mhb.figlib import WIDE, figure


def share(t):
    return 1 / (1 + math.exp(-t))


def loglik(b, a):
    """The log-likelihood with the log odds a + b in the first row and a in the second row."""
    return 12 * (a + b) - 20 * math.log(1 + math.exp(a + b)) + 5 * a - 20 * math.log(1 + math.exp(a))


def profile(b):
    lo, hi = -20.0, 20.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if 17 - 20 * share(a + b) - 20 * share(a) > 0 else (lo, a)
    return loglik(b, lo)


BEST = math.log(12 * 15 / (8 * 5))
TOP = profile(BEST)
DROP = TOP - profile(0.0)
SLOPE = (profile(1e-4) - profile(-1e-4)) / 2e-4
assert abs(BEST - 1.504) < 5e-4 and abs(DROP - 2.567) < 5e-4 and abs(SLOPE - 3.5) < 1e-5
assert max(profile(0.01 * i) for i in range(-100, 400)) <= TOP + 1e-12

LOW, LEFT, RIGHT = -4.5, -0.55, 3.55
GRID = [LEFT + 0.05 * i for i in range(83)]
CURVE = [(b, profile(b) - TOP) for b in GRID if profile(b) - TOP > LOW]
ALT = ("A curve like a hill with its top at the height 0 at the point 1.504. A dashed line touches it at 0, where the curve is 2.567 "
       "lower. A horizontal double arrow from 0 to 1.504 and a vertical double arrow of the length 2.567 mark the distances.")


@figure("p7-dlth-three-tests", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def three_tests(c):
    c.axes(-0.8, RIGHT, LOW, 0.9, xlabel="\\beta", ylabel="", xticks=[0, 1, 2, 3], yticks=[-4, -3, -2, -1, 0], over=0.12, zero="",
           origin=(-0.8, LOW))
    c.construction((-0.8, 0), (RIGHT, 0))
    c.construction((BEST, LOW), (BEST, 0))
    c.curve(CURVE)
    c.segment((-0.45, -DROP - 0.45 * SLOPE), (0.78, -DROP + 0.78 * SLOPE), color="ink", width=0.8, dash="dashed")
    c.point((0, -DROP), r=1.6)
    c.point((BEST, 0), r=1.6)
    c.arrow((0, -DROP), (0, 0), width=0.8, both=True)
    c.label((0, -DROP / 2 + 0.25), "2.567", pos="left", size="footnotesize")
    c.arrow((0, 0.3), (BEST, 0.3), width=0.8, both=True)
    c.label((BEST / 2, 0.3), "1.504", pos="above", size="footnotesize")
    c.label((BEST, LOW), "\\hat\\beta", pos="above right", size="footnotesize")
    c.label((0.55, -DROP + 0.62 * SLOPE - 0.1), "3.5", pos="left", size="footnotesize")
