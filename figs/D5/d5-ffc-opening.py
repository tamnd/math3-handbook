"""D5, Chapter 5, fig:ffc-opening. The 15 powers of alpha in F_16, alpha^4 = alpha + 1, on a circle, clockwise from the top.

The program builds the powers as bit strings and checks that all 15 nonzero elements occur. It checks the two products of
the arcs, alpha^2 alpha^4 = alpha^6 and alpha^10 alpha^9 = alpha^4, by the slow product of polynomials.
"""

from math import cos, pi, sin

from mhb.figlib import figure

EXP = [1]
for _ in range(14):
    a = EXP[-1] << 1
    EXP.append(a ^ 0b10011 if a & 16 else a)
LOG = {a: k for k, a in enumerate(EXP)}
assert len(LOG) == 15 and EXP[4] == 0b0011  # alpha generates, and alpha^4 = alpha + 1


def mul(a, b):
    return 0 if a == 0 or b == 0 else EXP[(LOG[a] + LOG[b]) % 15]


def slow(a, b):
    r = 0
    for i in range(4):
        if b >> i & 1:
            r ^= a << i
    for i in (6, 5, 4):
        if r >> i & 1:
            r ^= 0b10011 << (i - 4)
    return r


assert all(slow(a, b) == mul(a, b) for a in range(16) for b in range(16))
ARCS = [(2, 4, 0.78, "accent"), (10, 9, 0.5, "ink")]
assert slow(EXP[2], EXP[4]) == EXP[6] and slow(EXP[10], EXP[9]) == EXP[4]


def at(k, r=1.0):
    t = pi / 2 - 2 * pi * k / 15
    return r * cos(t), r * sin(t)


def name(k):
    return "1" if k == 0 else r"\alpha" if k == 1 else rf"\alpha^{{{k}}}"


ALT = ("A circle with 15 points, labelled clockwise from the top with 1, alpha, alpha squared and so on up to alpha to the "
       "14. An arc inside the circle goes four steps from alpha squared to alpha to the 6 and is marked times alpha to "
       "the 4. A second arc nearer the center goes nine steps from alpha to the 10 through 1 to alpha to the 4 and is "
       "marked times alpha to the 9.")


@figure("d5-ffc-opening", size=(3.6, 3.4), alt=ALT)
def opening(c):
    c.circle((0, 0), 1, color="muted", width=0.6)
    for s, k, r, col in ARCS:
        pts = [at(s + k * i / 60, r) for i in range(61)]
        c.path(pts, color=col, width=1.0, arrow="->")
        for e in (s, s + k):
            c.segment(at(e, r), at(e, 0.96), color=col, width=0.4, dash="dashed")
        c.label(at(s + k / 2 + (0.8 if k == 4 else 0), r - 0.13), rf"\cdot\,\alpha^{{{k}}}", color=col, size="footnotesize",
                pos="center", gap=0)
    for k in range(15):
        c.point(at(k), color="ink", r=2.2)
        c.label(at(k, 1.15), name(k), pos="center", size="footnotesize", gap=0)
