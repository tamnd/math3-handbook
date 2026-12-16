"""P2, Chapter 4, fig:mle-newton (07-mle-computing.md). Newton steps on the score of the gamma shape.

The profile score of the shape a of a gamma law is g(a) = log a - psi(a) - c, with c = log(mean) - mean(log x); here
c = 0.2. g is convex and decreasing, so Newton's steps from a0 = 0.5 climb to the root without passing it. psi and psi'
are computed by the recurrence and the asymptotic series, as in examples/P2/mle. The program asserts psi(1) = -gamma,
psi'(1) = pi^2/6, the iterates 0.5, 0.865, 1.406, 2.042, 2.507, and the root 2.65485.
"""

import math

from mhb.figlib import FULL, figure, style

C = 0.2


def digamma(x):
    r = 0.0
    while x < 10:
        r -= 1 / x
        x += 1
    f = 1 / (x * x)
    return r + math.log(x) - 0.5 / x - f * (1 / 12 - f * (1 / 120 - f * (1 / 252 - f * (1 / 240 - f / 132))))


def trigamma(x):
    r = 0.0
    while x < 10:
        r += 1 / (x * x)
        x += 1
    f = 1 / (x * x)
    return r + 1 / x + f / 2 + f / x * (1 / 6 - f * (1 / 30 - f * (1 / 42 - f / 30)))


assert abs(digamma(1) + 0.5772156649015329) < 1e-12
assert abs(trigamma(1) - math.pi ** 2 / 6) < 1e-12


def g(a):
    return math.log(a) - digamma(a) - C


def dg(a):
    return 1 / a - trigamma(a)


IT = [0.5]
for _ in range(8):
    IT.append(IT[-1] - g(IT[-1]) / dg(IT[-1]))
for got, want in zip(IT, (0.5, 0.865, 1.406, 2.042, 2.507)):
    assert abs(got - want) < 1e-3
ROOT = IT[-1]
assert abs(ROOT - 2.65485) < 1e-5 and abs(g(ROOT)) < 1e-12
assert all(u < v < ROOT + 1e-12 for u, v in zip(IT, IT[1:5]))

ALT = ("The decreasing convex curve of the score of the gamma shape a, from a equal to 0.3 to 3.2, crossing 0 at 2.65. "
       "From a start at 0.5, four tangent lines lead down to the axis at 0.86, 1.41, 2.04 and 2.51, and dashed "
       "vertical lines go back up to the curve. The steps climb toward the root without passing it.")


@figure("p2-mle-newton", size=(FULL, 2.0), aspect="auto", alt=ALT)
def newton(a):
    a.axes(0, 3.2, -0.15, 1.3, xlabel="a", ylabel="g(a)", xticks=(), yticks=[0.5, 1],
           over=0.08, zero="0")
    a.function(g, 0.42, 3.2, color="accent", width=style.CURVE)
    for k in range(4):
        x0, x1 = IT[k], IT[k + 1]
        a.segment((x0, g(x0)), (x1, 0), color="ink", width=style.VECTOR)
        a.segment((x1, 0), (x1, g(x1)), color="muted", width=style.CTRL, dash="dashed")
        a.point((x0, g(x0)), color="ink", r=1.4)
        a.label((x1, 0), fr"a_{k + 1}", pos="below", size="scriptsize")
    a.label((0.5, g(0.5)), r"a_0", pos="right", size="scriptsize")
    a.point((ROOT, 0), color="accent")
    a.label((ROOT, 0), r"\hat a", pos="above right", color="accent", size="scriptsize")
