"""D15, Chapter 9, fig:mcmc-cftp. The four rounds of coupling from the past in ex:mcmc-cftp-p4.

The counts are the output of TestNumbersCFTPPath4 in examples/D15/mcmc (the heat bath on P_4 with r = 2 and the
generator rand.NewPCG(2026, 92)): the number of spins +1 of the top copy and of the bottom copy at the times -T,
..., 0. The program checks that each round has T + 1 counts in 0, ..., 4, that the top copy starts at 4 and the
bottom copy at 0, that the top count is never below the bottom count (monotone coupling), that the rounds with
T = 1, 2, 4 end apart, and that in the round with T = 8 both counts are 0 at the time -3, the first time with equal
counts, and agree from there on, with the final count 1 of the sample (-1, -1, -1, +1).
"""

from mhb.figlib import FULL, figure, style

ROUNDS = {
    1: ([4, 4], [0, 0]),
    2: ([4, 4, 4], [0, 0, 0]),
    4: ([4, 3, 4, 4, 4], [0, 0, 1, 1, 1]),
    8: ([4, 4, 3, 2, 1, 0, 1, 1, 1], [0, 0, 0, 0, 0, 0, 1, 1, 1]),
}
for T, (up, lo) in ROUNDS.items():
    assert len(up) == len(lo) == T + 1 and up[0] == 4 and lo[0] == 0
    assert all(0 <= b <= a <= 4 for a, b in zip(up, lo))
    if T < 8:
        assert up[-1] != lo[-1]
UP8, LO8 = ROUNDS[8]
MEET = next(i for i in range(9) if UP8[i] == LO8[i])
assert MEET - 8 == -3 and UP8[MEET] == 0 and UP8[MEET:] == LO8[MEET:] and UP8[-1] == 1

ALT = ("Four rows, one for each round, labelled T = 1, T = 2, T = 4 and T = 8 from top to bottom, over a common "
       "time axis from -8 to 0. Light lines mark the levels 0 and 4 in each row, with the numbers 0 and 4 at the "
       "left end of each row. In each row two lines run from the time -T to the time 0: the upper line is the "
       "number of spins +1 of the top copy, which starts at 4, and the lower, dashed line is that of the bottom "
       "copy, which starts at 0. In the first three rows the lines end apart. In the last row the upper line "
       "falls step by step from 4 to 0 by the time -3, where a dot marks the meeting. From there both lines run "
       "together and end at 1.")

GAP = 1.9     # the distance between the rows
SCALE = 0.25  # the height of one spin


@figure("d15-mcmc-cftp", size=(0.9 * FULL, 3.4), aspect="auto", alt=ALT)
def draw(c):
    rows = sorted(ROUNDS)
    bottom = -GAP * (len(rows) - 1)
    for k, T in enumerate(rows):
        y0 = -GAP * k
        up, lo = ROUNDS[T]
        c.segment((-T - 0.2, y0), (0.2, y0), color="light", width=style.CTRL)
        c.segment((-T - 0.2, y0 + 4 * SCALE), (0.2, y0 + 4 * SCALE), color="light", width=style.CTRL)
        c.text((-9.8, y0 + 2 * SCALE), f"T = {T}", size="footnotesize")
        ts = range(-T, 1)
        c.path([(t, y0 + SCALE * a) for t, a in zip(ts, up)], color="series1", width=style.CURVE)
        c.path([(t, y0 + SCALE * b) for t, b in zip(ts, lo)], color="series2", width=style.CURVE, dash="dashed")
        if T == 8:
            c.point((-3, y0), r=2.4)
        c.label((-T - 0.2, y0 + 4 * SCALE), "4", pos="left", size="footnotesize", gap=3.0)
        c.label((-T - 0.2, y0), "0", pos="left", size="footnotesize", gap=3.0)
    for t in range(-8, 1):
        c.segment((t, bottom - 0.12), (t, bottom - 0.02), color="muted", width=style.CTRL)
        c.label((t, bottom - 0.12), str(t), pos="below", size="footnotesize", gap=2.0)
    c.text((-4.0, bottom - 0.75), "time", size="footnotesize")
