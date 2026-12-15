"""S18, Chapter 10, fig:hlf-doses (02-hlf-half-life.md).

Doses of 100 mg at t = 0, 6, 12, 18, 24 hours, half-life 6 hours. Between doses the amount A_n (1/2)^((t - 6(n-1))/6);
at each dose a jump of 100. The peaks are 100, 150, 175, 187.5, 193.75; a dashed level at 200 mg.
"""
from mhb.figlib import FULL, figure

D, H = 100, 6
PEAKS = [D * (2 - 0.5 ** (n - 1)) for n in range(1, 6)]
assert PEAKS == [100, 150, 175, 187.5, 193.75]


@figure("s18-hlf-doses", size=(FULL * 0.9, 2.3), aspect="auto", alt="A saw-tooth graph of the amount of medicine against the hours 0 to 30. At 0, 6, 12, 18 and 24 hours the amount jumps up by 100 mg, to 100, 150, 175, 187.5 and 193.75 mg, and between the doses it falls by one half. A dashed line at 200 mg lies above all the peaks.")
def fig(c):
    c.axes(0, 31, 0, 215, xlabel=r"\text{hours}", ylabel=r"\text{mg}", xticks=[0, 6, 12, 18, 24, 30],
           yticks=[50, 100, 150, 200], zero="")
    c.segment((0, 200), (31, 200), color="series2", dash="dashed")
    c.label((31, 200), "2D", pos="above left", size="footnotesize", color="series2")
    for n, a in enumerate(PEAKS):
        t0 = H * n
        low = PEAKS[n - 1] / 2 if n else 0
        if n:
            c.segment((t0, low), (t0, a), color="series1")
        c.function(lambda t, a=a, t0=t0: a * 0.5 ** ((t - t0) / H), t0, t0 + H, color="series1")
        c.point((t0, a), color="series1", r=1.3)
        c.label((t0, a), f"{a:g}", pos="left" if n else "above right", size="scriptsize", math=False)
