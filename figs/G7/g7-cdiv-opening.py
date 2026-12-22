"""G7, Chapter 8, fig:cdiv-opening. The function f = t^2(t - 2)/(t - 1) on the projective line and its orders.

Left: the real graph. Right: the real points of the line as a circle, with 0 at the bottom and the point at infinity at
the top, and the four orders. The program finds the orders from the factors and checks that their sum is 0.
"""

from fractions import Fraction

from mhb.figlib import WIDE, figure, style

FACTORS = {0: 2, 2: 1, 1: -1}
ORDERS = dict(FACTORS) | {None: -sum(FACTORS.values())}          # None is the point at infinity
assert ORDERS == {0: 2, 2: 1, 1: -1, None: -2} and sum(ORDERS.values()) == 0


def f(t):
    return t * t * (t - 2) / (t - 1)


BIG = Fraction(10**9)
assert abs(f(BIG) / BIG**2 - 1) < Fraction(1, 10**6)              # a pole of order 2 at infinity

ALT = ("On the left the graph of f touches the axis at 0, crosses it at 2 and has a vertical asymptote at 1. On the right "
       "a circle carries the points 0, 1, 2 and infinity, with the orders 2, -1, 1 and -2.")


@figure("g7-cdiv-opening", size=(WIDE * 0.95, 2.1), panels=2, ratios=(1.35, 1), alt=ALT, aspect="auto")
def opening(a, b):
    a.view(-2.1, 3.6, -4.6, 6.6)
    a.axes(-1.9, 3.4, -4.2, 6, xlabel="t", ylabel="f", xticks=[1, 2], yticks=[], over=0.15, halo=("x1",))
    a.segment((1, -4.2), (1, 6), color="muted", width=style.CONSTR, dash="dashed")
    a.function(lambda t: float(f(t)), -1.75, 0.9999, n=400, ymax=5.8)
    a.function(lambda t: float(f(t)), 1.0001, 3.05, n=400, ymax=5.8)
    a.point((0, 0), color="accent")
    a.point((2, 0), color="accent")
    b.view(-1.6, 1.6, -1.84, 1.84)
    b.circle((0, 0), 1, color="ink", width=style.VECTOR)
    for t, n in ORDERS.items():
        x, y = (0, 1) if t is None else (2 * t / (1 + t * t), (t * t - 1) / (1 + t * t))
        b.point((x, y), color="accent")
        b.label((1.24 * x, 1.24 * y), r"\infty" if t is None else str(t), pos="center", size="footnotesize")
        b.label((0.74 * x, 0.74 * y), f"{n:+d}", pos="center", size="footnotesize", color="accent")
