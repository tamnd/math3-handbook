"""A3, Chapter 6, fig:alt-classes-s5. The seven conjugacy classes of S_5.

The classes of S_5 match the partitions of 5. The program lists the partitions, counts the permutations of each cycle
type by brute force over all 120 permutations, checks the count against n! / prod(k^{m_k} m_k!), and finds the order
(the lcm of the parts) and the sign. Each class is a box with its cycle shape drawn as dots on loops, its size, its
order and its sign; the even classes, which make up A_5, are shaded.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint

N = 5


def ctype(p):
    seen, t = set(), []
    for i in range(N):
        if i in seen:
            continue
        j, n = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            n += 1
        t.append(n)
    return tuple(sorted(t, reverse=True))


COUNT = {}
for p in itertools.permutations(range(N)):
    COUNT[ctype(p)] = COUNT.get(ctype(p), 0) + 1


def formula(t):
    d = 1
    for k in set(t):
        m = t.count(k)
        d *= k ** m * math.factorial(m)
    return math.factorial(N) // d


SHAPES = [(1, 1, 1, 1, 1), (2, 1, 1, 1), (2, 2, 1), (3, 1, 1), (3, 2), (4, 1), (5,)]
assert sorted(COUNT) == sorted(SHAPES) and all(COUNT[t] == formula(t) for t in SHAPES)
assert [COUNT[t] for t in SHAPES] == [1, 10, 15, 20, 20, 30, 24] and sum(COUNT.values()) == 120
EVEN = {t: (N - len(t)) % 2 == 0 for t in SHAPES}
assert sum(COUNT[t] for t in SHAPES if EVEN[t]) == 60

ALT = ("Seven boxes in a row, one for each conjugacy class of S5. Each box shows the cycle shape as dots on small "
       "loops, then the partition, the size and the order. The shapes and sizes are: 1+1+1+1+1, size 1; 2+1+1+1, "
       "size 10; 2+2+1, size 15; 3+1+1, size 20; 3+2, size 20; 4+1, size 30; 5, size 24. The four even classes, of "
       "sizes 1, 15, 20 and 24, are shaded; together they hold 60 elements.")


def shape(c, x0, y0, t, colour):
    x = x0
    for k in t:
        r = 0.0 if k == 1 else 0.06 + 0.028 * k
        cx = x + r
        if k > 1:
            c.circle((cx, y0), r, color=colour, width=0.6)
        for j in range(k):
            a = math.radians(90 - 360 * j / k)
            c.point((cx + r * math.cos(a), y0 + r * math.sin(a)), color=colour, r=1.4)
        x += 2 * r + 0.12
    return x - 0.12


@figure("a3-alt-classes-s5", size=(FULL, 1.5), alt=ALT)
def classes(c):
    w = 0.92
    for k, t in enumerate(SHAPES):
        x = k * (w + 0.08)
        colour = "series1" if EVEN[t] else "muted"
        c.rounded_rect(x, 0, x + w, 1.3, 0.08, color=colour, width=0.7,
                       fill=tint("series1", 0.85) if EVEN[t] else "white")
        # centre the shape in the box
        span = sum((2 * (0.06 + 0.028 * k_) if k_ > 1 else 0.0) for k_ in t) + 0.12 * (len(t) - 1)
        shape(c, x + (w - span) / 2, 0.98, t, "ink")
        c.label((x + w / 2, 0.62), "+".join(map(str, t)), pos="center", size="scriptsize")
        c.text((x + w / 2, 0.36), f"size {COUNT[t]}", pos="center", size="scriptsize")
        c.text((x + w / 2, 0.14), f"order {math.lcm(*t)}", pos="center", size="scriptsize")
