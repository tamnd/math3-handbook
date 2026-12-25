"""N3, Chapter 9, fig:baire-takagi-slopes.

Chords of Takagi's function T(x) = sum s(2^k x)/2^k that straddle the point x0 = 3/10. For n >= 1 the chord joins
the points of the graph over u_n = j/2^n <= x0 < (j + 1)/2^n = v_n. Its slope D_n is the number of digits 0 minus
the number of digits 1 among the first n binary digits of x0 = 0.0100110011..., so D_1, ..., D_5 = 1, 0, 1, 2, 1.
Panel (a) shows T near x0 and the chords for n = 2, 3, 4, 5. Panel (b) shows D_n for n = 1, ..., 24: it repeats
1, 2, 1, 0 and has no limit.

The method: T at a dyadic point j/2^n is a finite sum, computed exactly with fractions; the program checks the
slopes against the binary digits.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

X0 = F(3, 10)


def s(x):
    f = x - (x.numerator // x.denominator)
    return min(f, 1 - f)


def T(x, terms=None):
    # Exact for a dyadic x = j/2^n with terms >= n; otherwise a partial sum.
    n = terms if terms is not None else 40
    return sum(s(2 ** k * x) / 2 ** k for k in range(n))


def chord(n):
    j = (X0 * 2 ** n).numerator // (X0 * 2 ** n).denominator
    u, v = F(j, 2 ** n), F(j + 1, 2 ** n)
    return u, v, (T(v, n) - T(u, n)) * 2 ** n


DIGITS = []
x = X0
for _ in range(24):
    x *= 2
    DIGITS.append(int(x >= 1))
    x -= int(x >= 1)
D = [chord(n)[2] for n in range(1, 25)]
for n in range(1, 25):
    assert D[n - 1] == DIGITS[:n].count(0) - DIGITS[:n].count(1)
assert D[:5] == [1, 0, 1, 2, 1]
XS = [0.2 + 0.32 * i / 2000 for i in range(2001)]
GRAPH = [(x, float(T(F(x).limit_denominator(2 ** 20), 22))) for x in XS]
CH = [chord(n) for n in (2, 3, 4, 5)]
COLS = ("series1", "series2", "series3", "series4")
ALT = ("Two panels. The first shows a jagged curve on the interval from 0.2 to 0.52, with a dashed vertical line at "
       "x = 0.3 and four straight chords whose ends lie on both sides of it: a flat one, one of slope 1, one of "
       "slope 2 and one of slope 1 again. The second panel plots the slopes D_n against n from 1 to 24 as dots "
       "joined by lines; they go up and down between 0 and 2 and never settle.")


@figure("n3-baire-takagi-slopes", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def slopes(a, b):
    a.view(0.195, 0.525, 0.46, 0.71)
    a.curve(GRAPH, color="muted", width=0.6)
    for i, (u, v, d) in enumerate(CH):
        p, q = (float(u), float(T(u, 30))), (float(v), float(T(v, 30)))
        a.segment(p, q, color=COLS[i], width=1.0)
        a.point(p, color=COLS[i], r=1.2)
        a.point(q, color=COLS[i], r=1.2)
    a.segment((0.3, 0.47), (0.3, 0.70), color="ink", width=0.4, dash="dashed")
    a.label((0.3, 0.47), "x_0", pos="right", size="footnotesize")
    a.caption = "$T$ and four chords"
    b.axes(0, 24.5, -0.3, 2.4, xlabel="n", ylabel="D_n", xticks=[5, 10, 15, 20], yticks=[1, 2], over=0.5)
    b.polyline([(n, float(D[n - 1])) for n in range(1, 25)], color="ink", width=0.6)
    for n in range(1, 25):
        b.point((n, float(D[n - 1])), color="ink", r=1.2)
    b.caption = "the slopes $D_n$ at $x_0 = 3/10$"
