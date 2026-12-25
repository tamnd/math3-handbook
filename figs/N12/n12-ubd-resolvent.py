"""N12, Chapter 1, fig:ubd-resolvent. The norm of the resolvent of A_0 = d/dx with u(0) = 0 on L^2(0, 1), against
a = Re z.

The resolvent is (R(z) f)(x) = -int_0^x e^{z(x - t)} f(t) dt, and multiplying by e^{i b x} shows that its norm depends
only on a. Its largest singular value s solves a boundary problem: u = sin(mu x) with mu^2 = 1/s^2 - a^2 and
tan mu = mu / a, or u = sinh(kappa x) with kappa^2 = a^2 - 1/s^2 and tanh kappa = kappa / a when a > 1. The program
finds the roots by bisection and checks the norm against a discretized operator (a Nystrom matrix with the midpoint
rule) for a few values of a, and against the values 2/pi at a = 0, 1.73358 at a = 2, 3.30520 at a = 3, 14.835 at
a = 5 and 0.4421 at a = -1 from the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def bisect(g, lo, hi, n=200):
    glo = g(lo)
    for _ in range(n):
        mid = (lo + hi) / 2
        if (g(mid) > 0) == (glo > 0):
            lo, glo = mid, g(mid)
        else:
            hi = mid
    return (lo + hi) / 2


def rnorm(a):
    """The norm of R(z) for Re z = a."""
    if a == 0:
        return 2 / math.pi
    if a == 1:
        return 1.0
    if a > 1:   # sinh branch: tanh(kappa) = kappa / a, 0 < kappa < a
        k = bisect(lambda k: math.tanh(k) - k / a, 1e-9, a)
        return 1 / math.sqrt(a * a - k * k)
    if a > 0:   # 0 < a < 1: mu cos mu = a sin mu with 0 < mu < pi/2
        m = bisect(lambda m: m * math.cos(m) - a * math.sin(m), 1e-9, math.pi / 2)
    else:       # a < 0: mu cos mu = a sin mu with pi/2 < mu < pi
        m = bisect(lambda m: m * math.cos(m) - a * math.sin(m), math.pi / 2, math.pi)
    return 1 / math.sqrt(m * m + a * a)


def nystrom(a, n=1200):
    h = 1 / n
    x = (np.arange(n) + 0.5) * h
    d = x[:, None] - x[None, :]
    k = np.where(d > 0, np.exp(a * d) * h, 0.0) + np.diag(np.full(n, h / 2))
    return np.linalg.norm(k, 2)


for a in (-2.0, -0.5, 0.0, 0.5, 2.0, 4.0):
    assert abs(nystrom(a) / rnorm(a) - 1) < 2e-3, a
assert abs(rnorm(0) - 2 / math.pi) < 1e-15
for a, v in ((2, 1.73358), (3, 3.30520), (-1, 0.4421)):
    assert abs(rnorm(a) - v) < 6e-5 * max(1, v), a
assert abs(rnorm(5) - 14.835) < 1e-3 and abs(math.exp(5) / 10 - 14.841) < 1e-3
assert abs(rnorm(0.999) - rnorm(1)) < 1e-3 and abs(rnorm(1.001) - rnorm(1)) < 1e-3

A0, A1 = -4.0, 6.0
AS = np.linspace(A0, A1, 501)
LY = [math.log10(rnorm(float(a))) for a in AS]
assert -1 < min(LY) and max(LY) < 1.6

ALT = ("A curve on logarithmic vertical scale for a from -4 to 6. It rises slowly from 0.21 at a = -4, through the "
       "dot 2/pi = 0.64 at a = 0, and then fast, to about 34 at a = 6. Two dashed curves follow it: 1/|a| on the "
       "left and e^a/(2a) on the right, which it approaches as |a| grows.")


@figure("n12-ubd-resolvent", size=(FULL * 0.85, 2.2), aspect="auto", alt=ALT)
def resolvent(c):
    c.axes(A0, A1, -1, 1.7, xlabel="a", ylabel=r"\lVert R(z) \rVert", xticks=[-4, -2, 2, 4, 6], yticks=[-1, 0, 1],
           yticklabels=["0.1", "1", "10"], over=0.25, origin=(0, -1))
    for y in (-1, 0, 1):
        c.path([(A0, y), (A1, y)], color="light", width=0.4, layer=0)
    c.function(lambda a: math.log10(1 / abs(a)), A0, -0.4, n=200, color="muted", width=0.6, dash="dashed")
    c.function(lambda a: math.log10(math.exp(a) / (2 * a)), 0.8, A1, n=200, color="muted", width=0.6, dash="dashed")
    c.curve(list(zip(AS, LY)), color="accent", width=1.0)
    c.point((0, math.log10(2 / math.pi)), color="accent", r=1.6)
    c.label((0, math.log10(2 / math.pi)), r"2/\pi", pos="below right", size="scriptsize", gap=3)
    c.label((-3.2, math.log10(1 / 3.2)), r"1/|a|", pos="above", size="scriptsize", color="muted", gap=5)
    c.label((4.2, math.log10(math.exp(4.2) / 8.4)), r"e^{a}/(2a)", pos="above left", size="scriptsize",
            color="muted", gap=5)
