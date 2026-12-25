"""N13, Chapter 3, fig:hht-stein-weiss. The set |H 1_E| > 1/2 for three sets E of measure 1.

For a finite union E of intervals, pi H 1_E(x) is the sum of log|x - a| - log|x - b| over the intervals [a, b]. The
program finds the level sets by bisection from each end point and checks that the total length is 2/sinh(pi/2) =
0.86907 for each E, with one interval around each end point.
"""

from math import log, pi, sinh

from mhb.figlib import FULL, figure

SETS = [
    [(0.0, 1.0)],
    [(0.0, 0.25), (0.5, 0.75), (2.0, 2.5)],
    [(-0.6, -0.5), (-0.2, 0.0), (0.3, 0.35), (0.7, 0.85), (1.1, 1.2), (1.5, 1.7), (2.2, 2.25), (2.7, 2.85)],
]
LAW = 2 / sinh(pi / 2)
assert round(LAW, 5) == 0.86907


def H(e, x):
    return sum(log(abs(x - a)) - log(abs(x - b)) for a, b in e) / pi


def root(e, p, q, level):
    for _ in range(200):
        m = (p + q) / 2
        if m in (p, q):
            break
        v = H(e, m)
        if v * level > 0 and abs(v) > abs(level):
            p = m
        else:
            q = m
    return p


def level_set(e, alpha):
    pts = [x for i in e for x in i]
    out = []
    for j, p in enumerate(pts):
        level = alpha if j % 2 else -alpha
        out.append((root(e, p, pts[j - 1] if j else p - 3, level), root(e, p, pts[j + 1] if j + 1 < len(pts) else p + 3,
                                                                         level)))
    return out


LEVELS = []
for e in SETS:
    assert abs(sum(b - a for a, b in e) - 1) < 1e-12
    s = level_set(e, 0.5)
    assert len(s) == 2 * len(e) and all(x[1] < y[0] for x, y in zip(s, s[1:]))
    assert abs(sum(b - a for a, b in s) - LAW) < 1e-9
    LEVELS.append(s)
assert [len(e) for e in SETS] == [1, 3, 8]

ALT = ("Three rows on one scale from -1 to 3.2. Each row has thin bars for a set E of measure 1, with one, three and "
       "eight intervals, and below them two, six and sixteen thick bars, one around each end point of E. The bars of the "
       "level set are of different lengths, and their sum is the same in the three rows.")


@figure("n13-hht-stein-weiss", size=(FULL * 0.95, 1.9), aspect="auto", alt=ALT)
def stein_weiss(c):
    c.view(-1.75, 3.35, -0.75, 4.6)
    for k, (e, s) in enumerate(zip(SETS, LEVELS)):
        y = 4.0 - 1.7 * k
        c.segment((-0.95, y), (3.25, y), color="light", width=0.5)
        c.segment((-0.95, y - 0.6), (3.25, y - 0.6), color="light", width=0.5)
        for a, b in e:
            c.segment((a, y), (b, y), color="ink", width=1.4)
        for a, b in s:
            c.segment((a, y - 0.6), (b, y - 0.6), color="accent", width=3.4)
        c.label((-0.98, y), "E", pos="left", size="scriptsize")
        c.label((-0.98, y - 0.6), r"|H 1_E| > \frac12", pos="left", color="accent", size="scriptsize")
