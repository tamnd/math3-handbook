"""N23, Chapter 8, fig:opol-mehler. Level lines of Mehler's kernel for r = 0.3 and r = 0.8.

With u = (x + y)/sqrt 2 and v = (x - y)/sqrt 2 the kernel is its largest value times
exp(-(1 - r)/(1 + r) u^2/2 - (1 + r)/(1 - r) v^2/2), so the level lines are ellipses. The program checks this form against the sum of
r^n h_n(x) h_n(y) with the Hermite functions h_n.
"""

import math

from mhb.figlib import FULL, figure

LEVELS = (0.8, 0.6, 0.4, 0.2, 0.05)


def kernel(r, x, y):
    u, v = (x + y) / math.sqrt(2), (x - y) / math.sqrt(2)
    return math.exp(-(1 - r) / (1 + r) * u * u / 2 - (1 + r) / (1 - r) * v * v / 2) / math.sqrt(math.pi * (1 - r * r))


def series(r, x, y, terms=200):
    def h(t):
        out = [math.pi**-0.25 * math.exp(-t * t / 2)]
        out.append(math.sqrt(2) * t * out[0])
        for n in range(1, terms):
            out.append(math.sqrt(2 / (n + 1)) * t * out[n] - math.sqrt(n / (n + 1)) * out[n - 1])
        return out
    return sum(r**n * a * b for n, (a, b) in enumerate(zip(h(x), h(y))))


def ellipse(r, lev, n=121):
    s = math.sqrt(-2 * math.log(lev))
    p, q = s * math.sqrt((1 + r) / (1 - r)), s * math.sqrt((1 - r) / (1 + r))
    out = []
    for k in range(n):
        t = 2 * math.pi * k / n
        u, v = p * math.cos(t), q * math.sin(t)
        out.append(((u + v) / math.sqrt(2), (u - v) / math.sqrt(2)))
    return out


for _r in (0.3, 0.8):
    for _x, _y in ((0.0, 0.0), (1.0, 0.5), (-2.0, -1.4), (0.7, -0.9)):
        assert abs(kernel(_r, _x, _y) - series(_r, _x, _y)) < 1e-10
    for _l in LEVELS:
        assert all(abs(kernel(_r, x, y) / kernel(_r, 0, 0) - _l) < 1e-12 for x, y in ellipse(_r, _l))

ALT = ("Two planes with five nested ellipses each, all with the center 0 and the long axis on the diagonal y = x. Left, for r = 0.3, the "
       "ellipses are about twice as long as they are wide. Right, for r = 0.8, they are nine times as long as they are wide and "
       "lie close to the diagonal.")


@figure("n23-opol-mehler", size=(FULL * 0.9, 2.5), alt=ALT, panels=2)
def mehler(*panels):
    R = 5.4
    for c, r in zip(panels, (0.3, 0.8)):
        c.axes(-R, R, -R, R, xlabel="x", ylabel="y", xticks=[-4, 4], yticks=[-4, 4], over=0.4, zero="")
        c.segment((-R, -R), (R, R), color="muted", width=0.5, dash="dashed")
        for lev in LEVELS:
            c.path(ellipse(r, lev), color="series1", width=0.6 + 0.5 * lev, closed=True)
        c.label((3.3, -4.6), f"r = {r}", pos="center", size="footnotesize")
