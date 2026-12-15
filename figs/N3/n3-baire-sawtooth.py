"""N3, Chapter 9, fig:baire-sawtooth.

The step of the proof that E_n has empty interior. The polynomial p(t) = 0.2 + 1.2 t - t^2 has |p'| <= 1.2 on
[0, 1]. Adding the sawtooth phi(t) = eps * s(m t), with s the distance to the nearest integer, eps = 0.2 and m = 12,
gives g = p + phi. The sawtooth has height eps/2 = 0.1 and slopes +-eps * m = +-2.4, so every slope of g on a piece
of the sawtooth is at least 2.4 - 1.2 = 1.2 in absolute value, and g stays in the band |g - p| <= eps/2.

The method: the program checks the band and the slopes on each linear piece of g.
"""

from mhb.figlib import FULL, figure, style

EPS, M = 0.2, 12


def p(t):
    return 0.2 + 1.2 * t - t * t


def s(x):
    return abs(x - round(x))


def g(t):
    return p(t) + EPS * s(M * t)


TS = [i / 1200 for i in range(1201)]
CORNERS = [i / (2 * M) for i in range(2 * M + 1)]
assert all(0 <= g(t) - p(t) <= EPS / 2 + 1e-12 for t in TS)
for a, b in zip(CORNERS, CORNERS[1:]):
    for t in (a, (a + b) / 2):
        h = 1e-6
        assert abs((g(t + h) - g(t)) / h) >= EPS * M - 1.2 - 1e-3
ALT = ("Axes with t from 0 to 1. A smooth dashed arch rises from 0.2 to about 0.56 and falls to 0.4. A light band "
       "of height 0.1 lies above it. A solid zigzag with 12 teeth runs inside the band: it rises from the arch to "
       "the top of the band and falls back, twelve times.")


@figure("n3-baire-sawtooth", size=(FULL * 0.7, 2.0), aspect="auto", alt=ALT)
def sawtooth(c):
    c.axes(0, 1.02, 0, 0.75, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[0.2, 0.4, 0.6], over=0.06)
    c.region([(t, p(t)) for t in TS] + [(t, p(t) + EPS / 2) for t in reversed(TS)], color="accent", k=0.85)
    c.curve([(t, p(t)) for t in TS], color="muted", width=0.9, dash="dashed")
    c.polyline([(t, g(t)) for t in CORNERS], color="accent", width=0.9)
    c.label((0.93, p(0.93)), "p", pos="below", size="footnotesize")
    c.label((0.24, 0.64), "g = p + \\varphi", pos="left", size="footnotesize", color="accent")
