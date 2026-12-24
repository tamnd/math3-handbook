"""F9, Chapter 4, fig:fpos-regular-open. An open set of the line, its closure and the interior of the closure."""

from mhb.figlib import FULL, figure

U = [(0, 1), (1, 2)]
CLOSED = [(min(a for a, _ in U), max(b for _, b in U))]
assert all(b == c for (_, b), (c, _) in zip(U, U[1:])) and CLOSED == [(0, 2)]

ALT = ("Three copies of the line with the ticks 0, 1 and 2. Top: the open intervals from 0 to 1 and from 1 to 2, with hollow "
       "ends. Middle: the closed interval from 0 to 2, with full ends. Bottom: the open interval from 0 to 2, with hollow "
       "ends.")


@figure("f9-fpos-regular-open", size=(FULL * 0.8, 1.6), alt=ALT)
def regular_open(c):
    rows = (("U", U, True), ("\\overline{U}", CLOSED, False), ("\\operatorname{int} \\overline{U}", CLOSED, True))
    for n, (name, parts, hollow) in enumerate(rows):
        y = -0.55 * n
        c.segment((-0.45, y), (2.45, y), color="muted", width=0.6)
        for k in range(3):
            c.tick((k, y), direction=(1, 0), color="muted")
        for a, b in parts:
            c.segment((a, y), (b, y), color="accent", width=1.8)
        for x in {x for part in parts for x in part}:
            c.point((x, y), r=2.4, color="accent", hollow=hollow)
        for k in range(3):
            c.label((k, y), str(k), pos="below", size="scriptsize", gap=5)
        c.label((-0.5, y), name, pos="left", size="footnotesize", gap=3)
