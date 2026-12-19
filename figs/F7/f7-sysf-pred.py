"""F7, Chapter 5, fig:sysf-pred. The number of reduction steps of pred n in normal order, for n = 0, ..., 10.

OUT is what `sysf -norm "pred n"` prints on the lines "typed" and "erased" for n = 0, ..., 10 (examples/F7/sysf;
the test ExampleNormalize prints the same pairs). The figure checks that the β-steps of the typed term are the steps of
the erased term, and the closed forms 16n + 11 and 10n + 6 for n ≥ 1 that the caption states.
"""

import re

from mhb.figlib import FULL, figure

OUT = """\
typed     15 steps: 9 β, 6 β∀; normal true
erased    9 steps in normal order; normal true
typed     27 steps: 16 β, 11 β∀; normal true
erased    16 steps in normal order; normal true
typed     43 steps: 26 β, 17 β∀; normal true
erased    26 steps in normal order; normal true
typed     59 steps: 36 β, 23 β∀; normal true
erased    36 steps in normal order; normal true
typed     75 steps: 46 β, 29 β∀; normal true
erased    46 steps in normal order; normal true
typed     91 steps: 56 β, 35 β∀; normal true
erased    56 steps in normal order; normal true
typed     107 steps: 66 β, 41 β∀; normal true
erased    66 steps in normal order; normal true
typed     123 steps: 76 β, 47 β∀; normal true
erased    76 steps in normal order; normal true
typed     139 steps: 86 β, 53 β∀; normal true
erased    86 steps in normal order; normal true
typed     155 steps: 96 β, 59 β∀; normal true
erased    96 steps in normal order; normal true
typed     171 steps: 106 β, 65 β∀; normal true
erased    106 steps in normal order; normal true
"""
LINES = OUT.splitlines()
TYPED, BETA, ERASED = [], [], []
for k in range(0, len(LINES), 2):
    t = re.match(r"typed +(\d+) steps: (\d+) β, (\d+) β∀; normal true$", LINES[k])
    e = re.match(r"erased +(\d+) steps in normal order; normal true$", LINES[k + 1])
    assert t and e and int(t.group(1)) == int(t.group(2)) + int(t.group(3))
    TYPED.append(int(t.group(1)))
    BETA.append(int(t.group(2)))
    ERASED.append(int(e.group(1)))
N = list(range(11))
assert len(TYPED) == 11 and BETA == ERASED
assert (TYPED[0], ERASED[0]) == (15, 9)
assert all(TYPED[n] == 16 * n + 11 and ERASED[n] == 10 * n + 6 for n in N[1:])
assert (TYPED[3], ERASED[3]) == (59, 36)   # the run of pred 3 in the text
SERIES = [("all steps", "series1", TYPED), ("β-steps = erased steps", "series2", ERASED)]

H = 2.3
X0, X1 = 0.6, FULL - 1.7
Y0, Y1 = 0.4, H - 0.3
TOP = 180
ALT = ("A plot with n from 0 to 10 across and the number of steps up, from 0 to 180. Two straight series of points. "
       "All steps of the typed term go from 15 at n = 0 and 27 at n = 1 up to 171 at n = 10, 16 more for each step "
       "of n. The beta steps, which are the steps of the erased term, go from 9 and 16 up to 106, 10 more for each "
       "step of n.")


def xy(n, v):
    return (X0 + (X1 - X0) * n / 10, Y0 + (Y1 - Y0) * v / TOP)


@figure("f7-sysf-pred", size=(FULL, H), alt=ALT)
def pred(c):
    c.view(0, FULL, 0, H)
    c.segment((X0, Y0), (X1 + 0.05, Y0), color="ink", width=0.5)
    c.segment((X0, Y0), (X0, Y1 + 0.05), color="ink", width=0.5)
    for v in range(0, TOP + 1, 60):
        p = xy(0, v)
        c.tick(p, direction=(1, 0))
        c.label((X0 - 0.04, p[1]), str(v), pos="left", size="footnotesize", gap=0)
    for n in range(0, 11, 2):
        p = xy(n, 0)
        c.tick(p)
        c.label((p[0], Y0 - 0.05), str(n), pos="below", size="footnotesize", gap=0)
    c.text((X1 + 0.12, Y0), "n", pos="right", size="footnotesize", color="muted", gap=0)
    c.text((X0, Y1 + 0.18), "steps", pos="center", size="footnotesize", color="muted", gap=0)
    for name, col, vals in SERIES:
        pts = [xy(n, v) for n, v in zip(N, vals)]
        c.polyline(pts, color=col, width=1.0)
        for p in pts:
            c.point(p, color=col, r=1.4)
        c.text((pts[-1][0] + 0.08, pts[-1][1]), name, pos="right", size="footnotesize", color=col, gap=0)
