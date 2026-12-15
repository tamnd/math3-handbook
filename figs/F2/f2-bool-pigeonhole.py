"""F2, Chapter 2, fig:bool-pigeonhole. The number of calls of DPLL on the pigeonhole formulas P_n for n from 1 to 8, on a
log scale.

The counts are the ones measured with examples/F2/sat. The program checks that they equal 2 n! - 1, and it reruns a
small DPLL of the same kind on P_1 to P_4 and checks that it makes the same number of calls.
"""

import math

from mhb.figlib import HALF, figure

MEASURED = [1, 3, 11, 47, 239, 1439, 10079, 80639]
NS = list(range(1, 9))
assert MEASURED == [2 * math.factorial(n) - 1 for n in NS]


def pigeonhole(n):
    """n + 1 pigeons and n holes; variable (i - 1) n + j says that pigeon i is in hole j."""
    v = lambda i, j: (i - 1) * n + j
    cs = [frozenset(v(i, j) for j in range(1, n + 1)) for i in range(1, n + 2)]
    for j in range(1, n + 1):
        for i in range(1, n + 2):
            for k in range(i + 1, n + 2):
                cs.append(frozenset((-v(i, j), -v(k, j))))
    return cs


def dpll(cs, count):
    count[0] += 1
    while True:
        if any(not c for c in cs):
            return False
        if not cs:
            return True
        unit = next((c for c in cs if len(c) == 1), None)
        if unit is None:
            break
        (l,) = unit
        cs = [c - {-l} for c in cs if l not in c]
    l = next(iter(sorted(cs[0], key=abs)))
    for x in (l, -l):
        if dpll([c - {-x} for c in cs if x not in c], count):
            return True
    return False


for n in range(1, 5):
    count = [0]
    assert dpll(pigeonhole(n), count) is False
    assert count[0] == MEASURED[n - 1], (n, count[0])

ALT = ("A graph with n from 1 to 8 on the horizontal axis and a logarithmic vertical axis from 1 to 10 to the 5. The "
       "points for the number of DPLL calls on the pigeonhole formula P_n are 1, 3, 11, 47, 239, 1439, 10079 and 80639. "
       "They lie on a curve that bends upward, faster than a straight line, since the counts grow like n factorial.")


@figure("f2-bool-pigeonhole", size=(HALF, 2.1), alt=ALT)
def calls(c):
    W, H, top = 5.0, 4.0, 5.0

    def m(n, y):
        return ((n - 1) / 7 * W, math.log10(y) / top * H)

    c.segment((0, 0), (W, 0), color="ink", width=0.5)
    c.segment((0, 0), (0, H), color="ink", width=0.5)
    for k in range(0, 6):
        y = m(1, 10 ** k)[1]
        c.segment((0, y), (W, y), color="light", width=0.4)
        c.label((-0.1, y), f"10^{{{k}}}", pos="left", color="muted", size="footnotesize")
    for n in NS:
        c.label((m(n, 1)[0], -0.1), str(n), pos="below", color="muted", size="footnotesize")
    c.label((W / 2, -0.75), "n", pos="center")
    c.polyline([m(n, f) for n, f in zip(NS, MEASURED)], color="accent", width=1.2)
    for n, f in zip(NS, MEASURED):
        c.point(m(n, f), color="accent")
    x, y = m(4, 47)
    c.label((x - 0.3, y + 0.45), r"2 \cdot n! - 1", pos="center", color="accent")
