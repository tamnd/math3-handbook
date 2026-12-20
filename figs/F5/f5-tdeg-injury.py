"""F5, Chapter 11, fig:tdeg-injury. The run of FriedbergMuchnik against Opponents as a time line.

Stages 1 to 12 go from left to right, with a row for each of R_0, ..., R_3. A bar shows the stages at which a
witness is held, with the witness above it; a dot marks an action and a cross an injury. The program runs
friedberg_muchnik, the mirror of FriedbergMuchnik in priority.go, and checks the witnesses of R_0, ..., R_3 and
that R_2 ends with its fourth witness.
"""

from f5tdeg import OPPONENTS, friedberg_muchnik

from mhb.figlib import FULL, figure, tint

STAGES = 12
_, _, EVENTS, WIT, _, INJ, SPANS = friedberg_muchnik(OPPONENTS, STAGES)
assert WIT[:4] == [[1], [2, 10], [3, 6, 11, 21], [4, 7, 12, 16, 22, 27]]
assert SPANS[2] == [[3, 5], [6, 6], [7, 8], [9, None]] and len(WIT[2]) == 4
assert SPANS[:2] == [[[1, None]], [[2, 6], [7, None]]]
assert SPANS[3] == [[4, 5], [6, 6], [7, 7], [8, 8], [9, 9], [10, None]]
assert INJ[:4] == [0, 1, 2, 1]
ROWS = 4

ALT = ("A time line over stages 1 to 12 with rows R_0 to R_3. R_0 holds 1 from stage 1 and acts at stage 6. R_1 "
       "holds 2 from stage 2, acts at stage 5 and is injured at stage 6; it then holds 10 and acts at stage 8. R_2 "
       "holds 3, acts at stage 3, is injured at stage 5, holds 6 for stage 6 only, holds 11, acts at 7, is injured "
       "at 8, and holds 21 from stage 9, acting at 9. R_3 holds 4, acts at 4, is injured at 5, then holds 7, 12, "
       "16 and 22 for one stage each and 27 from stage 10, acting at 10.")

CW, RH = 0.62, 0.62


def sx(s):
    return (s - 1) * CW


@figure("f5-tdeg-injury", size=(FULL, 1.9), alt=ALT)
def injury(c):
    c.view(-1.0, sx(STAGES) + 0.5, -ROWS * RH - 0.1, 0.75)
    for s in range(1, STAGES + 1):
        c.label((sx(s), 0.45), str(s), pos="center", size="scriptsize", color="muted")
    c.label((-0.4, 0.45), r"\text{stage}", pos="left", size="scriptsize", color="muted")
    acted = {(i, s) for s, i, *_ in EVENTS}
    hurt = {(j, s) for s, _, _, _, inj in EVENTS for j in inj}
    for i in range(ROWS):
        y = -(i + 0.5) * RH
        c.label((-0.4, y), f"R_{i}", pos="left", size="footnotesize")
        for (got, lost), w in zip(SPANS[i], WIT[i]):
            end = sx(lost) if lost else sx(STAGES) + 0.3
            c.path([(sx(got) - 0.12, y), (end + (0.12 if lost == got else 0), y)], color="accent", width=2.2)
            c.label((sx(got) - 0.1, y + 0.05), str(w), pos="above right", size="scriptsize")
        for s in range(1, STAGES + 1):
            if (i, s) in acted:
                c.point((sx(s), y), color="ink", r=2.2)
            if (i, s) in hurt:
                d = 0.1
                c.segment((sx(s) - d, y - d), (sx(s) + d, y + d), color="ink", width=0.8)
                c.segment((sx(s) - d, y + d), (sx(s) + d, y - d), color="ink", width=0.8)
