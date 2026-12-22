"""G7, Chapter 11, fig:cubs-count. A tritangent plane with its three lines, and the 3 times 8 other lines.

The program checks 3 + 3 * 8 = 27 and that the points where the other lines cross the plane are different.
"""

import numpy as np

from mhb.figlib import figure

C = [np.array(p, float) for p in ((0, 0), (4, 0), (1.7, 3.1))]
N = 8
assert 3 + 3 * N == 27
ALT = ("A triangle made of three thick lines that go on beyond the corners. Eight short dark lines cross each side in "
       "marked points. The three lines have the names l 1, l 2 and l 3.")


@figure("g7-cubs-count", size=(3.6, 3.0), alt=ALT)
def count(cv):
    seen = set()
    for i in range(3):
        a, b = C[(i + 1) % 3], C[(i + 2) % 3]
        d = b - a
        for s in range(N):
            p = a + (0.16 + 0.68 * s / (N - 1)) * d
            seen.add(tuple(np.round(p, 6)))
            turn = np.radians(64 + 9 * ((3 * s) % 5))                # the directions change, so no two lines look parallel
            e = d / np.linalg.norm(d)
            v = 0.27 * np.array([np.cos(turn) * e[0] - np.sin(turn) * e[1], np.sin(turn) * e[0] + np.cos(turn) * e[1]])
            cv.segment(p - v, p + v, color="ink", width=0.7)
            cv.point(p, color="ink", r=1.3)
        cv.segment(a - 0.13 * d, b + 0.13 * d, color="accent", width=1.8)
        cv.label(b + 0.13 * d, f"l_{i + 1}", pos=float(np.degrees(np.arctan2(d[1], d[0]))))
    assert len(seen) == 3 * N
