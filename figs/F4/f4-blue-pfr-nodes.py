"""F4, Chapter 10, fig:blue-pfr-nodes. The nodes of the PFR blueprint by day.

The data: for each day from 15 November to 5 December 2023, the blueprint at the last commit of the day (UTC) of the
repository github.com/teorth/pfr, read on server3 in December 2026. TOTAL counts the nodes (the labelled
definitions, lemmas, propositions, theorems and corollaries of the blueprint), and PROVED counts those with a
\\leanok mark in their proof, or in their statement for a definition.
"""

from mhb.figlib import FULL, figure, style

TOTAL = [53, 75, 75, 78, 78, 79, 84, 83, 88, 89, 90, 90, 90, 91, 94, 94, 94, 94, 94, 94, 94]
PROVED = [15, 24, 30, 31, 39, 44, 48, 63, 68, 72, 77, 78, 84, 89, 90, 90, 90, 92, 92, 93, 94]
DAYS = list(range(15, 31)) + list(range(1, 6))
assert len(TOTAL) == len(PROVED) == len(DAYS) == 21
assert all(p <= t for p, t in zip(PROVED, TOTAL)) and TOTAL[-1] == PROVED[-1] == 94
assert TOTAL[-1] - TOTAL[0] == 41 and PROVED[6] == 48 and PROVED[13] == 89 and TOTAL.index(94) == 14

ALT = ("Two lines over the days from 15 November to 5 December 2023, with the number of nodes up to 100. The dashed "
       "line of all nodes jumps from 53 to 75 on the second day and reaches 94 on 29 November. The solid line of "
       "proved nodes rises from 15 to 89 by 28 November, then slowly to 94 on 5 December, where the two lines meet.")


@figure("f4-blue-pfr-nodes", size=(FULL, 2.2), aspect="auto", alt=ALT)
def nodes(c):
    c.axes(-0.5, 20.5, 0, 100, xlabel="", ylabel="", xticks=(), yticks=[0, 25, 50, 75, 100], grid=True,
           origin=(-0.5, 0), over=0.4, zero="")
    c.text((-0.2, 108), "nodes", pos="right", size="footnotesize")
    for i, d in enumerate(DAYS):
        if i % 2 == 0:
            c.tick((i, 0), (0, 1))
            c.text((i, -4), str(d), pos="below", size="scriptsize")
    c.text((7.5, -16), "November 2023", pos="below", size="scriptsize", color="muted")
    c.text((18, -16), "December", pos="below", size="scriptsize", color="muted")
    c.segment((15.5, -2), (15.5, -22), color="light", width=style.GRID)
    c.polyline([(i, t) for i, t in enumerate(TOTAL)], color="series1", width=style.CTRL, dash="dashed")
    c.polyline([(i, p) for i, p in enumerate(PROVED)], color="series1", width=style.CURVE)
    for i, p in enumerate(PROVED):
        c.point((i, p), r=1.4, color="series1")
    c.text((1.3, 86), "all nodes", pos="right", size="footnotesize")
    c.text((5.2, 40), "proved", pos="right", size="footnotesize")
