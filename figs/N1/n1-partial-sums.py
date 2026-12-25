"""N1, Chapter 4, fig:ser-partial-sums. The partial sums of two series drawn as staircases.

(a) The series 1/2 + 1/4 + 1/8 + ...: the partial sum s_n = 1 - 1/2^n, each step half the gap that is left to 1.
(b) The harmonic series 1 + 1/2 + 1/3 + ...: the steps shrink, but the staircase climbs past every height; s_12 is
about 3.10. Each step of a staircase is a term: the stair at n has height s_n, and the rise to n + 1 is a_{n+1}. The
program computes the sums in fractions and checks the values that the caption and the text give.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

N = 12


def sums(term, n):
    s, out = Fraction(0), []
    for k in range(1, n + 1):
        s += term(k)
        out.append(s)
    return out


GEO = sums(lambda k: Fraction(1, 2 ** k), N)
HAR = sums(lambda k: Fraction(1, k), N)
assert all(GEO[k - 1] == 1 - Fraction(1, 2 ** k) for k in range(1, N + 1))
assert abs(float(HAR[-1]) - 3.103) < 1e-3


def staircase(c, s, top, ticks, limit=None):
    c.axes(0, N + 0.6, 0, top, xlabel="n", ylabel="s_n", xticks=list(range(0, N + 1, 2)), yticks=ticks)
    if limit is not None:
        c.segment((0, limit), (N + 0.6, limit), color="muted", width=style.CTRL, dash="dashed")
    pts = []
    for k, v in enumerate(s, 1):
        y = float(v)
        pts += [(k, y), (k + 1 if k < N else N + 0.6, y)]
    c.polyline(pts[:-1] + [(N + 0.6, float(s[-1]))], color="accent", width=style.CURVE)
    for k, v in enumerate(s, 1):
        c.point((k, float(v)), color="accent", r=1.5)
        if k < N:
            c.segment((k + 1, float(v)), (k + 1, float(s[k])), color="accent", width=style.CURVE)


@figure("n1-partial-sums", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt="Two staircases of partial sums: the one of the sum of 1/2^k levels off at the dashed line 1, and the one of the sum of 1/k keeps climbing.")
def partial_sums(a, b):
    staircase(a, GEO, 1.15, [0, 0.5, 1], limit=1.0)
    a.caption = r"$\sum 1/2^k$"
    staircase(b, HAR, 3.4, [0, 1, 2, 3])
    b.caption = r"$\sum 1/k$"
