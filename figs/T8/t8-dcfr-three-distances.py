"""T8, Chapter 2, fig:dcfr-three-distances. Ten multiples of the golden ratio and of e on the circle of length 1.

The program sorts the points k x mod 1 for 0 <= k <= 9, finds the lengths of the arcs, and checks the numbers of arcs from
the three-distance theorem: 5, 2, 3 for the golden ratio and 3, 6, 1 for e.
"""

from math import cos, e, pi, sin, sqrt

from mhb.figlib import FULL, figure

N = 10


def arcs(x):
    """The list (start index, end index, start, length), and (r, s)."""
    pts = sorted((k * x % 1, k) for k in range(N))
    out = [(pts[i][1], pts[(i + 1) % N][1], pts[i][0], (pts[(i + 1) % N][0] - pts[i][0]) % 1) for i in range(N)]
    return out, pts[1][1], pts[-1][1]


def kinds(x):
    data, r, s = arcs(x)
    al, be = r * x % 1, 1 - s * x % 1
    out = []
    for k, j, a, l in data:
        kind = 0 if k < N - r else 1 if k >= s else 2
        assert j == (k + r, k - s, k + r - s)[kind] and abs(l - (al, be, al + be)[kind]) < 1e-12
        out.append((k, a, l, kind))
    return out, (al, be, al + be), [N - r, N - s, r + s - N]


GOLD, GL, GC = kinds((1 + sqrt(5)) / 2)
EE, EL, EC = kinds(e)
assert GC == [5, 2, 3] and [round(v, 4) for v in GL] == [0.0902, 0.0557, 0.1459]
assert EC == [3, 6, 1] and [round(v, 4) for v in EL] == [0.028, 0.1269, 0.1548]

ALT = ("Two circles with ten points each, numbered 0 to 9. On the left the arcs have the lengths 0.0902 (five arcs), 0.0557 "
       "(two arcs) and 0.1459 (three arcs). On the right the lengths are 0.1269 (six arcs), 0.0280 (three arcs) and 0.1548 "
       "(one arc). Each length has its own kind of line.")


@figure("t8-dcfr-three-distances", size=(FULL, 2.7), panels=2, alt=ALT)
def plot(a, b):
    for c, data, lens in ((a, GOLD, GL), (b, EE, EL)):
        c.view(-1.45, 1.45, -1.4, 1.4)
        looks = [("series2", 3.0, "solid"), ("series1", 1.4, "solid"), ("ink", 0.8, "dashed")]
        order = sorted(range(3), key=lambda i: lens[i])
        styles = {kind: looks[i] for i, kind in enumerate(order)}
        for k, start, length, kind in data:
            col, w, dash = styles[kind]
            m = max(8, int(200 * length))
            c.path([(cos(2 * pi * (start + length * i / m)), sin(2 * pi * (start + length * i / m)))
                    for i in range(m + 1)], color=col, width=w, dash=dash)
        for k, start, length, kind in data:
            t = 2 * pi * start
            c.point((cos(t), sin(t)), color="ink", r=1.4)
            c.label((1.2 * cos(t), 1.2 * sin(t)), str(k), pos="center", size="scriptsize")
        for i, kind in enumerate(order):
            col, w, dash = styles[kind]
            y = 0.3 - 0.3 * i
            c.segment((-0.55, y), (-0.2, y), color=col, width=w, dash=dash)
            c.label((-0.12, y), f"{lens[kind]:.4f}", pos="right", size="scriptsize")
