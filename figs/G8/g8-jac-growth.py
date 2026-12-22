"""G8, Chapter 5, fig:jac-growth.

(a) |J| = sn_k(t) for k = -1, -1/2, 0, 1/2, 1 and 0 <= t <= 2.4. (b) 6 (t - |J|)/t^3 for the same k.

The program checks sn_k'' + k sn_k = 0 by differences, and the limit k of the second function for t -> 0.
"""

import math

from g8rcurkit import Plot
from mhb.figlib import FULL, figure

KS = (-1.0, -0.5, 0.0, 0.5, 1.0)


def sn(k, t):
    if k == 0:
        return t
    w = math.sqrt(abs(k))
    return (math.sin(w * t) if k > 0 else math.sinh(w * t)) / w


def first(k, t):
    """6 (t - sn_k(t))/t^3, by its series near 0."""
    return k - k * k * t * t / 20 if t < 0.05 else 6 * (t - sn(k, t)) / t ** 3


for k in KS:
    for t in (0.3, 1.0, 2.0):
        h = 1e-3
        assert abs((sn(k, t + h) - 2 * sn(k, t) + sn(k, t - h)) / h ** 2 + k * sn(k, t)) < 1e-5
    assert abs(6 * (0.06 - sn(k, 0.06)) / 0.06 ** 3 - first(k, 0.0499)) < 1e-3 and abs(first(k, 1e-6) - k) < 1e-9
NAMES = {-1.0: "-1", -0.5: r"-\tfrac{1}{2}", 0.0: "0", 0.5: r"\tfrac{1}{2}", 1.0: "1"}
ALT = ("On the left five curves that start at 0 with the same slope. The highest bends up, the middle one is a line and the lowest bends down. "
       "On the right five curves that start at -1, -1/2, 0, 1/2 and 1 and change slowly.")


@figure("g8-jac-growth", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def picture(a, b):
    p = Plot(a, (0, 2.6), (0, 5.6), xlabel="t", ylabel=r"\lvert J\rvert", xticks=[(1, "1"), (2, "2")], yticks=[(2, "2"), (4, "4")], H=2.3)
    q = Plot(b, (0, 2.6), (-1.5, 1.2), xlabel="t", xticks=[(1, "1"), (2, "2")], yticks=[(-1, "-1"), (0, "0"), (1, "1")], H=2.3,
             origin=(0, -1.5))
    for k in KS:
        st = dict(color="ink" if k == 0 else "accent", width=1.2)
        p.f(lambda t: sn(k, t), 0, 2.4, **st)
        p.label((2.4, sn(k, 2.4)), NAMES[k], pos="right", gap=3)
        q.f(lambda t: first(k, t), 0, 2.4, **st)
        q.label((2.4, first(k, 2.4)), NAMES[k], pos="right", gap=3)
