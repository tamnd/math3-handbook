"""A15, Chapter 1, fig:prim-minimal-block. A run of the algorithm for the smallest block that contains two points.

The program runs the algorithm for the two perfect shuffles on twelve points and draws the pairs of its queue."""

import math

from mhb.figlib import FULL, figure

O = [2 * t if t < 6 else 2 * t - 11 for t in range(12)]
I = [2 * t + 1 if t < 6 else 2 * t - 12 for t in range(12)]
assert sorted(O) == sorted(I) == list(range(12)) and O[0] == 0 and O[11] == 11 and (I[0], I[11]) == (1, 10)


def run(gens, first):
    """The pairs of the queue, each with the number of the pair that it comes from, and the number of comparisons."""
    cls = list(range(12))
    cls[first[1]] = first[0]
    queue, origin, count, k = [first], [None], 0, 0
    while k < len(queue):
        x, y = queue[k]
        for g in gens:
            p, q = cls[g[x]], cls[g[y]]
            count += 1
            if p != q:
                cls = [p if v == q else v for v in cls]
                queue.append((g[x], g[y]))
                origin.append(k)
        k += 1
    return queue, origin, count, cls


QUEUE, ORIGIN, COUNT, CLASS = run([O, I], (0, 11))
PAIRS = [tuple(sorted(p)) for p in QUEUE]
assert PAIRS == [(0, 11), (1, 10), (2, 9), (3, 8), (4, 7), (5, 6)] and COUNT == 12
assert ORIGIN == [None, 0, 1, 1, 2, 2]
assert all(CLASS[t] == CLASS[11 - t] for t in range(12)) and len(set(CLASS)) == 6
ROWS = [1, 2, 4, 6]
STEP = 1.75

ALT = ("Four rows with the points 0 to 11. Arcs above the points join pairs. Row one: a thick arc from 0 to 11. Row two: this arc is "
       "thin, and a thick arc joins 1 and 10. Row three: thick arcs join 2 and 9, and 3 and 8. Row four: thick arcs join 4 and "
       "7, and 5 and 6, so that six nested arcs join each t with 11 minus t.")


@figure("a15-prim-minimal-block", size=(FULL, 3.3), alt=ALT)
def minimal_block(c):
    for r, n in enumerate(ROWS):
        y = -r * STEP
        old = ROWS[r - 1] if r else 0
        for k, (i, j) in enumerate(PAIRS[:n]):
            m, w = (i + j) / 2, (j - i) / 2
            h = 0.12 + 0.2 * w
            pts = [(m - w * math.cos(math.pi * s / 40), y + h * math.sin(math.pi * s / 40)) for s in range(41)]
            c.path(pts, color="accent" if k >= old else "ink", width=1.7 if k >= old else 0.7)
        for t in range(12):
            c.point((t, y), str(t) if r == 3 else None, pos="below", size="scriptsize", r=1.6)
        c.text((-0.5, y + 0.05), "1 pair" if n == 1 else f"{n} pairs", pos="left", size="footnotesize")
