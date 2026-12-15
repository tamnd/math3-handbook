"""T1, Chapter 8, fig:pell-chakravala. Steps of the chakravala method against steps of the continued fraction.

For each non-square d <= 200 the program runs the chakravala method (start at the integer nearest sqrt(d); at each
step choose m with k | a + b m and |m^2 - d| least) and counts its steps to k = 1. It compares the count with the
number of convergents of sqrt(d) up to the least solution, k or 2k for period length k. It checks that both reach
the same solution and that the chakravala is never slower.
"""

import math

from mhb.figlib import WIDE, figure

DMAX = 200


def period(d):
    a0 = math.isqrt(d)
    m, q, a, out = 0, 1, a0, []
    while a != 2 * a0:
        m = q * a - m
        q = (d - m * m) // q
        a = (a0 + m) // q
        out.append(a)
    return a0, out


def least(d):
    a0, per = period(d)
    terms = [a0] + per + (per if len(per) % 2 else [])
    p0, q0, p1, q1 = 1, 0, a0, 1
    for a in terms[1:-1]:
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
    return (p1, q1), len(terms) - 1


def chakravala(d):
    r = math.isqrt(d)
    a = r if d - r * r <= (r + 1) ** 2 - d else r + 1
    b, k, steps = 1, a * a - d, 0
    while k != 1:
        ak = abs(k)
        res = 0 if ak == 1 else (-a * pow(b, -1, ak)) % ak
        m = r - (r - res) % ak
        if m <= 0 or abs(m * m - d) > abs((m + ak) ** 2 - d):
            m += ak
        a, b, k = (a * m + d * b) // ak, (a + b * m) // ak, (m * m - d) // k
        assert a * a - d * b * b == k
        steps += 1
    return (a, b), steps


PTS = []
for d in range(2, DMAX + 1):
    if math.isqrt(d) ** 2 == d:
        continue
    (sol, n), (sol2, s) = least(d), chakravala(d)
    assert sol == sol2 and s <= n
    PTS.append((d, n, s))
assert max(n for _, n, _ in PTS) == 42 and max(s for _, _, s in PTS) == 29
assert [(n, s) for d, n, s in PTS if d == 61] == [(22, 13)]

ALT = ("A scatter plot over the non-square d from 2 to 200. The horizontal axis is the number of continued fraction "
       "steps to the least solution of x^2 - d y^2 = 1, up to 42; the vertical axis is the number of chakravala "
       "steps, up to 29. All points lie on or below the dashed diagonal; d = 61 sits at 22 and 13.")


@figure("t1-pell-chakravala", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 44, 0, 31, xlabel="", ylabel="", xticks=[10, 20, 30, 40],
           yticks=[10, 20, 30], over=1, grid=False)
    c.segment((0, 0), (31, 31), color="muted", width=0.5, dash="dashed")
    for d, n, s in PTS:
        if d != 61:
            c.point((n, s), color="series1", r=1.0)
    c.point((22, 13), color="series2", r=1.5)
    c.label((44, 0), "continued fraction steps", pos="above left", size="scriptsize", math=False)
    c.label((0, 31), "chakravala steps", pos="right", size="scriptsize", math=False)
    c.label((22, 13), "d = 61", pos="below right", size="scriptsize")
