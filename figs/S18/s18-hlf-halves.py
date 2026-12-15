"""S18, Chapter 10, fig:hlf-halves (02-hlf-half-life.md).

80 * (1/2)^(t/8.02) mg of iodine-131 for t = 0 to 42 days, with the halving steps at t = 8.02 k (k = 1..4) and the
masses 40, 20, 10, 5 mg.
"""
from mhb.figlib import FULL, figure

H = 8.02
M = lambda t: 80 * 0.5 ** (t / H)
STEPS = [(k * H, M(k * H)) for k in range(5)]
assert [round(v, 9) for _, v in STEPS] == [80, 40, 20, 10, 5]


@figure("s18-hlf-halves", size=(FULL * 0.85, 2.3), aspect="auto", alt="A curve that falls from 80 mg at day 0 toward the time axis. Dashed steps mark the days 8.02, 16.04, 24.06 and 32.08, where the masses are 40, 20, 10 and 5 mg.")
def fig(c):
    c.axes(0, 42, 0, 85, xlabel=r"\text{days}", ylabel=r"\text{mg}", xticks=[8.02, 16.04, 24.06, 32.08, 40],
           xticklabels=["8.02", "16.04", "24.06", "32.08", "40"], yticks=[20, 40, 60, 80], zero="")
    c.function(M, 0, 42, color="series1")
    for k in range(1, 5):
        t, v = STEPS[k]
        c.segment((t, 0), (t, v), color="muted", dash="dashed")
        c.segment((0, v), (t, v), color="light", dash="dashed")
        c.point((t, v), color="series1")
        c.label((t, v), f"{v:g}", pos="above right", size="footnotesize", math=False)
    c.point((0, 80), color="series1")
