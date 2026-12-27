"""P7, Chapter 10, fig:cgla-parabola. The logarithm of the likelihood ratio of a shift h/sqrt n for one Laplace sample of the size
20 and one of the size 200, with the parabola h Delta_n - h^2/2, where Delta_n is the sum of the signs divided by sqrt n.
"""

from math import sqrt
from random import Random

from mhb.figlib import FULL, figure

HS = [-3 + 0.02 * i for i in range(301)]


def sample(n, seed):
    rng = Random(seed)
    return [rng.expovariate(1.0) * rng.choice((-1, 1)) for _ in range(n)]


def log_ratio(xs, h):
    t = h / sqrt(len(xs))
    return sum(abs(x) - abs(x - t) for x in xs)


def delta(xs):
    return sum(1 if x > 0 else -1 for x in xs) / sqrt(len(xs))


DATA = [sample(20, 4), sample(200, 5)]
GAPS = [max(abs(log_ratio(xs, h) - h * delta(xs) + h * h / 2) for h in HS) for xs in DATA]
assert GAPS[1] < GAPS[0]
LOW, HIGH = -7.6, 1.4

ALT = ("Two panels over h from -3 to 3. In each a solid line with corners follows a dashed parabola that opens downwards. (a) The solid "
       "line has few corners and leaves the parabola at the ends. (b) The solid line has many corners and is close to the parabola. "
       "Short marks on the axis show the corners.")


@figure("p7-cgla-parabola", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def parabola(a, b):
    for c, xs in ((a, DATA[0]), (b, DATA[1])):
        root = sqrt(len(xs))
        c.axes(-3, 3.6, LOW, HIGH, xlabel="h", ylabel="", xticks=(), yticks=[-6, -3], over=0.15, zero="")
        knots = sorted(root * x for x in xs if -3 < root * x < 3)
        for u in knots:
            c.segment((u, 0), (u, 0.35), color="ink", width=0.5)
        for u in (-3, 3):
            c.label((u, 0), str(u), pos="below", size="footnotesize", gap=2.6)
        c.curve([(h, log_ratio(xs, h)) for h in [-3] + knots + [3]])
        c.curve([(h, h * delta(xs) - h * h / 2) for h in HS[::5]], color="ink", dash="dashed", width=0.9)
        assert all(LOW < min(log_ratio(xs, h), h * delta(xs) - h * h / 2) for h in HS)
