"""D2, Chapter 3, fig:pst-fundamental. The fundamental transformation of w = 3612574.

Left: the cycles (3 1), (5) and (7 4 2 6) of w, each drawn with its largest element on top. Right: the word
u = 3157426 that lists the cycles with the largest element first, in increasing order of the largest elements. The
records of u, the entries larger than all entries before them, are the boxed 3, 5 and 7, and they start the
cycles. The 3 descents of u, at 31, 74 and 42, are the 3 places i with w(i) < i. The method: the program computes
the cycles from w, builds u, checks u = 3157426, checks that cutting u before each record gives back w, and checks
the counts of records and descents.
"""

import math

from mhb.figlib import FULL, figure, style

W = [3, 6, 1, 2, 5, 7, 4]
N = len(W)
CYC = []
for m in range(1, N + 1):
    cyc = [m]
    j = W[m - 1]
    while j != m:
        cyc.append(j)
        j = W[j - 1]
    if max(cyc) == m:
        CYC.append(cyc)
U = [v for cyc in CYC for v in cyc]
assert CYC == [[3, 1], [5], [7, 4, 2, 6]] and U == [3, 1, 5, 7, 4, 2, 6]
REC = [i for i in range(N) if all(U[i] > U[j] for j in range(i))]
assert [U[i] for i in REC] == [3, 5, 7]
back = [0] * N
cuts = REC + [N]
for a, b in zip(cuts, cuts[1:]):
    for j in range(a, b):
        back[U[j] - 1] = U[j + 1] if j + 1 < b else U[a]
assert back == W
DES = [i for i in range(N - 1) if U[i] > U[i + 1]]
assert len(DES) == sum(W[i] < i + 1 for i in range(N)) == 3

ALT = ("Left: three cycles of arrows. The first joins 3 and 1, the second is a loop at 5, the third goes 7, 4, 2, 6 "
       "and back to 7. Right: the word 3 1 5 7 4 2 6, with the records 3, 5 and 7 in boxes and vertical bars before "
       "5 and 7; brackets under the word group 3 1, 5 and 7 4 2 6.")


def cycle(c, centre, cyc, r):
    k = len(cyc)
    if k == 1:
        p = centre
        c.point(p, str(cyc[0]), pos="below", r=2.2)
        c.circle((p[0], p[1] + 0.32), 0.3, color="series1", width=style.VECTOR)
        return
    pts = [(centre[0] + r * math.sin(2 * math.pi * i / k), centre[1] + r * math.cos(2 * math.pi * i / k))
           for i in range(k)]
    for i in range(k):
        p, q = pts[i], pts[(i + 1) % k]
        t = 0.2 / math.dist(p, q)
        c.arrow((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])),
                (q[0] - t * (q[0] - p[0]), q[1] - t * (q[1] - p[1])), color="series1", width=style.VECTOR)
    for i, v in enumerate(cyc):
        ang = 90 - 360 * i / k
        c.point(pts[i], str(v), pos=ang, r=2.2)


@figure("d2-pst-fundamental", size=(FULL, 1.8), alt=ALT)
def fundamental(c):
    cycle(c, (0.0, 0.0), CYC[0], 0.6)
    cycle(c, (1.4, -0.3), CYC[1], 0.6)
    cycle(c, (3.1, 0.0), CYC[2], 0.75)
    x0 = 5.4
    c.arrow((4.3, 0.0), (5.0, 0.0), color="muted", width=style.CTRL)
    for i, v in enumerate(U):
        x = x0 + 0.5 * i
        if i in REC:
            c.polygon([(x - 0.18, -0.2), (x + 0.18, -0.2), (x + 0.18, 0.2), (x - 0.18, 0.2)], color="series2",
                      width=style.VECTOR)
            if i > 0:
                c.segment((x - 0.25, -0.35), (x - 0.25, 0.35), color="series2", width=style.VECTOR)
        c.label((x, 0), str(v), pos="center", size="footnotesize")
    for a, b in zip(REC, REC[1:] + [N]):
        c.brace((x0 + 0.5 * (b - 1) + 0.15, -0.35), (x0 + 0.5 * a - 0.15, -0.35), color="muted")
