"""D12, Chapter 7, fig:grd-lateness. One swap of an inverted pair does not raise the maximum lateness.

Three jobs: a (p=1, d=2), x (p=3, d=6), y (p=2, d=4). The schedule a, x, y has the inversion x before y, since
d(x) > d(y). The program computes both schedules, checks that the swap lowers the maximum lateness from 2 to 0, and
checks by all orders that a, y, x (earliest deadline first) is optimal. Each schedule is a row of bars; a small
tick marks each deadline, and a bracket marks the lateness of y in the upper row.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, style, tint

JOBS = {"a": (1, 2), "x": (3, 6), "y": (2, 4)}


def run(order):
    t, out = 0, {}
    for j in order:
        p, d = JOBS[j]
        out[j] = (t, t + p, t + p - d)
        t += p
    return out


BEFORE, AFTER = run("axy"), run("ayx")
lmax = lambda s: max(v[2] for v in s.values())
assert lmax(BEFORE) == 2 and lmax(AFTER) == 0
assert min(lmax(run(o)) for o in permutations("axy")) == 0
assert sorted(JOBS, key=lambda j: JOBS[j][1]) == ["a", "y", "x"]

ALT = ("Two rows of bars on a time line from 0 to 7. The upper row, the schedule a, x, y, has a from 0 to 1, x from 1 "
       "to 4 and y from 4 to 6; y ends 2 units after its deadline 4, so the maximum lateness is 2. The lower row, after "
       "the swap, has a from 0 to 1, y from 1 to 3 and x from 3 to 6; each job ends at or before its deadline, so the "
       "maximum lateness is 0.")

COL = {"a": "series1", "x": "series2", "y": "series3"}


@figure("d12-grd-lateness", size=(FULL, 1.5), alt=ALT, aspect="auto")
def lateness(c):
    for t in range(0, 8):
        c.label((t, -1.15), str(t), pos="below", size="footnotesize")
        c.segment((t, -1.15), (t, 0.35), color="light", width=style.GRID)
    for sched, y, word in ((BEFORE, 0.0, "before: $L_{\\max}=2$"), (AFTER, -1.0, "after: $L_{\\max}=0$")):
        for j, (s, f, late) in sched.items():
            c.polygon([(s, y - 0.13), (f, y - 0.13), (f, y + 0.13), (s, y + 0.13)], fill=tint(COL[j], 0.7),
                      color=COL[j], width=style.CTRL)
            c.label(((s + f) / 2, y), j, pos="center", size="footnotesize")
            d = JOBS[j][1]
            c.segment((d, y + 0.13), (d, y + 0.27), color=COL[j], width=style.VECTOR)
            c.label((d, y + 0.27), f"d_{j}", pos="above", size="scriptsize", color=COL[j])
        c.text((7.2, y), word, pos="right", size="footnotesize")
    c.arrow((4, -0.22), (6, -0.22), color="series3", width=style.CTRL, both=True)
    c.label((5, -0.22), "L_y=2", pos="below", size="scriptsize", color="series3")
