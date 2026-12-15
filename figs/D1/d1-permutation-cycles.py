"""D1, Chapter 8, fig:ptn-permutation-cycles. The permutation 4 7 1 3 8 6 2 5 of [8] and its cycles.

The arrow i -> sigma(i) joins each element to its image; the arrows form the cycles (1 4 3), (2 7), (5 8) and (6).
The method: the program finds the cycles by following arrows from the least element not yet seen, checks that they
split [8] into disjoint sets, and that the product of the cycles gives sigma back.
"""

from math import cos, pi, sin

from mhb.figlib import WIDE, figure, style

SIGMA = {1: 4, 2: 7, 3: 1, 4: 3, 5: 8, 6: 6, 7: 2, 8: 5}


def cycles(s):
    seen, out = set(), []
    for i in sorted(s):
        if i in seen:
            continue
        cyc, j = [], i
        while j not in seen:
            seen.add(j)
            cyc.append(j)
            j = s[j]
        out.append(cyc)
    return out


CYC = cycles(SIGMA)
assert CYC == [[1, 4, 3], [2, 7], [5, 8], [6]]
assert sorted(x for cyc in CYC for x in cyc) == list(range(1, 9))
back = {}
for cyc in CYC:
    for a, b in zip(cyc, cyc[1:] + cyc[:1]):
        back[a] = b
assert back == SIGMA

ALT = ("Left: two rows of numbers. The top row is 1 to 8, the bottom row is 4, 7, 1, 3, 8, 6, 2, 5, each under its "
       "preimage. Right: four groups of points with arrows. The points 1, 4, 3 form a triangle with arrows 1 to 4, 4 "
       "to 3 and 3 to 1. The points 2 and 7 have arrows both ways, as do 5 and 8. The point 6 has a loop.")

R = 0.27


@figure("d1-permutation-cycles", size=(WIDE, 1.3), alt=ALT)
def perm(c):
    for i in range(1, 9):
        x = (i - 1) * 0.19
        c.label((x, 0.25), rf"{i}", pos="center", size="small")
        c.label((x, -0.15), rf"{SIGMA[i]}", pos="center", size="small", color="accent")
    c.label((-0.22, 0.25), r"i", pos="center", size="small", color="muted")
    c.label((-0.3, -0.15), r"\sigma(i)", pos="center", size="small", color="muted")
    cx = 2.0
    for cyc in CYC:
        m = len(cyc)
        if m == 1:
            p = (cx, 0.05)
            c.point(p, str(cyc[0]), pos="below")
            c.arc((p[0], p[1] + 0.12), 0.12, -60, 240, color="ink", width=style.CTRL)
            cx += 0.55
            continue
        center = (cx + R, 0.05)
        pts = [(center[0] + R * cos(pi / 2 - 2 * pi * t / m + (pi / 2 if m == 2 else 0)),
                center[1] + R * sin(pi / 2 - 2 * pi * t / m + (pi / 2 if m == 2 else 0))) for t in range(m)]
        for t, (a, p) in enumerate(zip(cyc, pts)):
            q = pts[(t + 1) % m]
            if m == 2:
                off = 0.06 if t == 0 else -0.06
                c.arrow((p[0] + 0.07 * (1 if q[0] > p[0] else -1), p[1] + off),
                        (q[0] - 0.07 * (1 if q[0] > p[0] else -1), q[1] + off), color="ink", width=style.VECTOR)
            else:
                d = ((q[0] - p[0]), (q[1] - p[1]))
                c.arrow((p[0] + 0.18 * d[0], p[1] + 0.18 * d[1]), (q[0] - 0.18 * d[0], q[1] - 0.18 * d[1]),
                        color="ink", width=style.VECTOR)
            c.point(p)
            out = (p[0] - center[0], p[1] - center[1])
            c.label((p[0] + 0.45 * out[0], p[1] + 0.45 * out[1]), str(a), pos="center", size="small")
        cx += 2 * R + 0.45
