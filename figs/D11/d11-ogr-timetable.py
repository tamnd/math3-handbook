"""D11, Chapter 9, fig:ogr-timetable. A timetable as a split of a bipartite multigraph into matchings.

Left: three teachers t_1, t_2, t_3 at the top and three classes c_1, c_2, c_3 at the bottom, with one edge for each
lesson. Teacher t_1 gives two lessons to c_1 and one to c_2, t_2 one each to c_2 and c_3, and t_3 one to c_1 and two
to c_3. No vertex has more than 3 edges. The edges carry three colours, one for each period, and the edges of one
colour form a matching. Right: the timetable that the colours give, one row for each period. The method: the program
finds the colouring by a search, checks that each colour is a matching, and checks that every lesson has a period.
"""

import itertools

from mhb.figlib import FULL, figure, tint

LESSONS = [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 1), (3, 3), (3, 3)]  # (teacher, class), with repeats
K = 3
assert max(max(sum(1 for t, c in LESSONS if t == x) for x in (1, 2, 3)),
           max(sum(1 for t, c in LESSONS if c == x) for x in (1, 2, 3))) == K


def proper(col):
    for p in range(K):
        es = [LESSONS[i] for i in range(len(LESSONS)) if col[i] == p]
        if len({t for t, c in es}) < len(es) or len({c for t, c in es}) < len(es):
            return False
    return True


COL = next(col for col in itertools.product(range(K), repeat=len(LESSONS)) if proper(col))
TABLE = {(p, t): c for (t, c), p in zip(LESSONS, COL)}
assert len(TABLE) == len(LESSONS)

ALT = ("Left: three teacher dots t1, t2, t3 in a top row and three class dots c1, c2, c3 in a bottom row, joined by "
       "eight edges in three colours: two edges from t1 to c1, one from t1 to c2, one each from t2 to c2 and c3, one "
       "from t3 to c1 and two from t3 to c3. Right: a table with a row for each of the periods 1, 2, 3 and a column "
       "for each teacher. Its cells name the class that the teacher meets in that period, or stay empty, and each "
       "row has the colour of its period.")
SERIES = ["series1", "series2", "series3"]


@figure("d11-ogr-timetable", size=(FULL, 1.9), panels=2, alt=ALT)
def timetable(left, right):
    tx = {t: (t - 2) * 1.1 for t in (1, 2, 3)}
    seen = {}
    for (t, c), p in zip(LESSONS, COL):
        j = seen.get((t, c), 0)
        seen[(t, c)] = j + 1
        mult = LESSONS.count((t, c))
        off = 0.0 if mult == 1 else (-0.12 if j == 0 else 0.12)
        a, b = (tx[t], 1.2), (tx[c], 0.0)
        mid = ((a[0] + b[0]) / 2 + off, 0.6)
        left.path([a, mid, b], color=SERIES[p], width=1.4)
    for t in (1, 2, 3):
        left.point((tx[t], 1.2), r=2.4)
        left.label((tx[t], 1.42), f"t_{t}", pos="center")
        left.point((tx[t], 0.0), r=2.4)
        left.label((tx[t], -0.22), f"c_{t}", pos="center")
    w, h = 0.75, 0.36
    for t in (1, 2, 3):
        right.label((t * w + w / 2, 3 * h + 0.18), f"t_{t}", pos="center", size="footnotesize")
    for p in range(K):
        y = (K - 1 - p) * h
        right.text((0.7, y + h / 2), f"period {p + 1}", size="footnotesize", pos="left")
        for t in (1, 2, 3):
            x = t * w
            c = TABLE.get((p, t))
            right.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="muted", width=0.4,
                          fill=tint(SERIES[p], 0.3) if c else "white")
            if c:
                right.label((x + w / 2, y + h / 2), f"c_{c}", pos="center", size="footnotesize")
