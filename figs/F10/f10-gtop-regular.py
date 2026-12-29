"""F10, Chapter 2, fig:gtop-regular. An open set of the line, its negation and its regular hull.

U = (0, 1) ∪ (1, 2) ∪ (3, 4). Its negation ¬U is the largest open set disjoint from U, the interior of the
complement: (-∞, 0) ∪ (2, 3) ∪ (4, ∞). Then ¬¬U = (0, 2) ∪ (3, 4): the point 1 comes back. The program computes the
negation of a finite union of open intervals as the complement of its closure, and checks ¬¬U and ¬¬¬U = ¬U.
"""

import math

from mhb.figlib import FULL, figure

from _gtop import bar, union

INF = math.inf


def neg(u):
    """The interior of the complement of a finite union of open intervals: the complement of its closure."""
    closed = []
    for a, b in union(u):
        if closed and a <= closed[-1][1]:
            closed[-1] = (closed[-1][0], max(closed[-1][1], b))
        else:
            closed.append((a, b))
    out, left = [], -INF
    for a, b in closed:
        if left < a:
            out.append((left, a))
        left = b
    if left < INF:
        out.append((left, INF))
    return out


U = [(0.0, 1.0), (1.0, 2.0), (3.0, 4.0)]
NU = neg(U)
NNU = neg(NU)
assert NU == [(-INF, 0.0), (2.0, 3.0), (4.0, INF)]
assert NNU == [(0.0, 2.0), (3.0, 4.0)]
assert neg(NNU) == NU
assert union(U) == U  # 1 is not in U, so U has three pieces

ALT = ("Three number lines, one above the other, with the marks 0 to 4 on the lowest. Top: U, three open intervals "
       "from 0 to 1, 1 to 2 and 3 to 4. Middle: not U, the rays to the left of 0 and to the right of 4 and the "
       "interval from 2 to 3. Bottom: not not U, the intervals from 0 to 2 and from 3 to 4.")

LO, HI = -1.0, 5.0
ROWS = [("U", U, "accent"), (r"\neg U", NU, "ink"), (r"\neg\neg U", NNU, "accent")]


@figure("f10-gtop-regular", size=(FULL, 1.3), alt=ALT)
def regular(c):
    for r, (name, u, col) in enumerate(ROWS):
        y = -0.55 * r
        c.segment((LO, y), (HI, y), color="muted", width=0.4)
        c.label((LO, y), name, pos="left", size="footnotesize", gap=6.0)
        for a, b in u:
            a2, b2 = max(a, LO), min(b, HI)
            c.segment((a2, y), (b2, y), color=col, width=1.6)
            for x in (a, b):
                if LO < x < HI:
                    c.point((x, y), color=col, hollow=True, r=1.7)
    y = -0.55 * (len(ROWS) - 1)
    for x in range(5):
        c.tick((x, y - 0.13), direction=(0, 1), length=3.0)
        c.label((x, y - 0.13), str(x), pos="below", size="footnotesize")
