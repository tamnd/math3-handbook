"""N11, Chapter 2, fig:esm-extremal. The quotient of the two norms for u_a(x) = (1 + |x|^2)^(-a) in R^3.

The integral of u_a^6 is 2 pi B(3/2, 6a - 3/2), and that of |grad u_a|^2 is 8 pi a^2 B(5/2, 2a - 1/2). The program checks
these formulas by a sum in r = e^s, and that the maximum is 0.42726 at a = 1/2.
"""

import math

from mhb.figlib import FULL, figure


def beta(x, y):
    return math.gamma(x) * math.gamma(y) / math.gamma(x + y)


def norms(a):
    return 2 * math.pi * beta(1.5, 6 * a - 1.5), 8 * math.pi * a * a * beta(2.5, 2 * a - 0.5)


def quotient(a):
    top, bottom = norms(a)
    return top ** (1 / 6) / math.sqrt(bottom)


for a in (0.4, 0.5, 1.5):
    h = 1 / 16
    rs = [math.exp(i * h) for i in range(-60 * 16, 60 * 16 + 1)]
    top = 4 * math.pi * h * sum(r ** 3 * (1 + r * r) ** (-6 * a) for r in rs)
    bottom = 4 * math.pi * h * sum(r ** 3 * (2 * a * r * (1 + r * r) ** (-a - 1)) ** 2 for r in rs)
    assert abs(top / norms(a)[0] - 1) < 1e-6 and abs(bottom / norms(a)[1] - 1) < 1e-6
S3 = 2 ** (2 / 3) / (math.sqrt(3) * math.pi ** (2 / 3))
assert abs(S3 - 0.42726) < 5e-6 and abs(quotient(0.5) - S3) < 1e-12
assert all(quotient(0.26 + i / 100) < S3 for i in range(300) if i != 24)

ALT = ("Two panels. (a) Three curves that start at height 1 with a flat top and fall. The one for a = 0.3 falls slowly, the "
       "one for a = 1.5 falls fast. (b) A curve over the axis a that rises steeply after a = 1/4, touches a dashed horizontal "
       "line at a = 1/2, and then falls slowly.")


@figure("n11-esm-extremal", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(0, 4.1, 0, 1.1, xlabel="r", ylabel="u_a", xticks=[1, 2, 3, 4], yticks=[1], over=0.08)
    for a, col, w in ((0.3, "muted", 1.0), (0.5, "accent", 1.5), (1.5, "ink", 1.0)):
        one.path([(i / 50, (1 + (i / 50) ** 2) ** -a) for i in range(206)], color=col, width=w)
    one.label((2.6, (1 + 2.6 ** 2) ** -0.3), "a = 0.3", pos="above right", size="scriptsize", gap=2)
    one.label((2.8, (1 + 2.8 ** 2) ** -0.5), "0.5", pos="below", size="scriptsize", color="accent", gap=3)
    one.label((1.3, (1 + 1.3 ** 2) ** -1.5), "1.5", pos="below left", size="scriptsize", gap=2)
    two.axes(0, 2.1, 0.25, 0.45, xlabel="a", ylabel="", xticks=[0.5, 1, 1.5, 2], yticks=[0.3, 0.4], over=0.012,
             origin=(0, 0.25), zero="0")
    two.segment((0, S3), (2.1, S3), color="muted", width=0.7, dash="dashed")
    pts = [(a, quotient(a)) for a in (0.2505 + i / 400 for i in range(741))]
    two.path([p for p in pts if p[1] >= 0.25], color="ink", width=1.3)
    two.point((0.5, S3), color="accent", r=2)
    two.label((0.5, S3), "0.42726", pos="above right", size="scriptsize", color="accent", gap=3)
