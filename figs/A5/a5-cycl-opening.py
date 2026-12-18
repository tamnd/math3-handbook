"""A5, Chapter 7, fig:cycl-opening. The primitive seventh roots of unity, grouped in triples and in pairs.

zeta = exp(2 pi i/7). Left: the cosets of {1, 2, 4} in (Z/7)^x, the triples {zeta, zeta^2, zeta^4} and
{zeta^3, zeta^5, zeta^6}, drawn as two triangles. Their sums are (-1 +- sqrt(-7))/2, marked as two points off the
circle. Right: the cosets of {1, 6}, the pairs {zeta^k, zeta^-k}, drawn as vertical chords. Their sums
2 cos(2 pi k/7) are marked on the real axis. The program checks both sets of sums.
"""

import cmath
import math

from mhb.figlib import figure, tint

Z = [cmath.exp(2j * math.pi * k / 7) for k in range(7)]
TRIPLES = [(1, 2, 4), (3, 5, 6)]
PAIRS = [(1, 6), (2, 5), (3, 4)]
assert sorted(sum(TRIPLES, ())) == [1, 2, 3, 4, 5, 6] and sorted(sum(PAIRS, ())) == [1, 2, 3, 4, 5, 6]
assert all(a * 2 % 7 in t for t in TRIPLES for a in t)  # each triple is a coset of {1, 2, 4}
ETA = [sum(Z[k] for k in t) for t in TRIPLES]
assert abs(ETA[0] - (-1 + 1j * math.sqrt(7)) / 2) < 1e-12 and abs(ETA[1] - (-1 - 1j * math.sqrt(7)) / 2) < 1e-12
LAM = [(Z[a] + Z[b]).real for a, b in PAIRS]
assert all(abs((Z[a] + Z[b]).imag) < 1e-12 for a, b in PAIRS)
assert abs(sum(LAM) + 1) < 1e-12 and abs(LAM[0] - 2 * math.cos(2 * math.pi / 7)) < 1e-12
for x in LAM:  # roots of x^3 + x^2 - 2x - 1
    assert abs(x ** 3 + x ** 2 - 2 * x - 1) < 1e-12

ALT = ("Two copies of the unit circle with the seven seventh roots of unity on it. Left: the roots zeta, zeta "
       "squared and zeta to the fourth form one shaded triangle, the roots zeta cubed, to the fifth and to the sixth "
       "another. Two points above and below the circle at real part minus one half mark the sums of the triangles, "
       "minus one plus or minus the square root of minus seven, over 2. Right: vertical chords join each root to its "
       "complex conjugate, and three points on the real axis mark the sums 2 cos(2 pi k/7).")


def roots(c):
    c.segment((-1.75, 0), (1.75, 0), color="muted", width=0.4)
    c.circle((0, 0), 1.0, color="muted", width=0.5)
    c.point((1, 0), hollow=True, color="muted")
    c.label((1, 0), "1", pos="below right", size="footnotesize", color="muted")


def place(k):
    a = 2 * math.pi * k / 7
    return (math.cos(a), math.sin(a)), math.degrees(a)


@figure("a5-cycl-opening", size=(5.1, 2.6), panels=2, share=True, alt=ALT)
def opening(a, b):
    roots(a)
    for t, col in zip(TRIPLES, ("accent", "ink")):
        pts = [(Z[k].real, Z[k].imag) for k in t]
        a.region(pts, color=col, k=0.85)
        a.polygon(pts, color=col, width=0.8)
    for t, col in zip(TRIPLES, ("accent", "ink")):
        for k in t:
            p, ang = place(k)
            a.point(p, color=col)
            a.label(p, rf"\zeta^{{{k}}}" if k > 1 else r"\zeta", pos=ang, size="footnotesize", color=col)
    for e, sign, col in zip(ETA, "+-", ("accent", "ink")):
        a.point((e.real, e.imag), rf"\tfrac{{-1 {sign} \sqrt{{-7}}}}{{2}}", pos="left", color=col, size="footnotesize")
    a.view(-1.8, 1.6, -1.55, 1.55)

    roots(b)
    for (i, j), col in zip(PAIRS, ("accent", "ink", tint("accent", 0.55))):
        p, ang = place(i)
        q, ang2 = place(j)
        b.segment(p, q, color=col, width=0.8)
        b.point(p, color=col)
        b.point(q, color=col)
        b.label(p, rf"\zeta^{{{i}}}" if i > 1 else r"\zeta", pos=ang, size="footnotesize", color=col)
        b.label(q, rf"\zeta^{{{j}}}", pos=ang2, size="footnotesize", color=col)
    for x, col in zip(LAM, ("accent", "ink", tint("accent", 0.55))):
        b.point((x, 0), color=col, r=2.4)
    b.view(-1.8, 1.6, -1.55, 1.55)
