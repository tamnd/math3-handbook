"""G17, Chapter 1, fig:wmet-opening.

Two Cayley graphs of the integers from -7 to 7: with the generator 1, and with the generators 2 and 3. The distances
from 0 are found by a breadth-first search on the integers from -40 to 40.
"""

from collections import deque

import numpy as np

from mhb.figlib import FULL, figure

N, FAR = 7, 40


def distances(gens):
    d, q = {0: 0}, deque([0])
    while q:
        g = q.popleft()
        for s in gens:
            for h in (g + s, g - s):
                if abs(h) <= FAR and h not in d:
                    d[h] = d[g] + 1
                    q.append(h)
    return d


D1, D23 = distances([1]), distances([2, 3])
assert all(D1[k] == abs(k) for k in range(-N, N + 1))
assert [D23[k] for k in range(N + 1)] == [0, 2, 1, 1, 2, 2, 2, 3]
WAY = [0, 2, 4, 7]
assert D23[WAY[-1]] == len(WAY) - 1


def arc(p, q, rise):
    t = np.linspace(np.pi, 0, 41)
    return [((p + q) / 2 + (q - p) / 2 * np.cos(u), rise * np.sin(u)) for u in t]


ALT = ("Two rows of fifteen points on a line. In the upper row lines join neighbours, and the numbers under the points "
       "go down from 7 to 0 and up to 7. In the lower row low solid arcs join points two apart, higher dashed arcs "
       "join points three apart, and the numbers are 3, 2, 2, 2, 1, 1, 2, 0 and back in mirror order. Three heavy arcs "
       "lead from the point 0 to the last point.")


@figure("g17-wmet-opening", size=(FULL, 2.05), panels=2, cols=1, share=True, alt=ALT)
def opening(a, b):
    a.path([(-N, 0), (N, 0)], color="muted", width=0.8)
    for step, rise, dash in ((2, 0.62, "solid"), (3, 1.25, "dashed")):
        for k in range(-N, N + 1 - step):
            heavy = any((k, k + step) == e for e in zip(WAY, WAY[1:]))
            b.path(arc(k, k + step, rise), color="accent" if heavy else "muted", width=1.7 if heavy else 0.6, dash=dash)
    for c, dist in ((a, D1), (b, D23)):
        for k in range(-N, N + 1):
            c.point((k, 0), r=2.4 if k == 0 else 1.7, color="ink")
            c.label((k, 0), str(dist[k]), pos="below", size="footnotesize", gap=4.0)
    a.caption = "the generator $1$"
    b.caption = "the generators $2$ and $3$"
