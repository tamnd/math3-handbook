"""S18, Chapter 1, fig:dbl-steps (05-dbl-back-in-time.md).

Top: one hour (0 to 60 minutes) as three steps of 20 minutes, each multiplying by 2, so the hour multiplies by 8.
Bottom: 20 minutes as two steps of 10 minutes, each multiplying by an unknown factor.
"""
from mhb.figlib import FULL, figure

DX = 2.0                 # 20 minutes
assert 2 * 2 * 2 == 8
YT, YB = 1.6, 0.0


@figure("s18-dbl-steps", size=(FULL * 0.9, 1.9), alt="Top: a line from 0 to 60 minutes with ticks every 20 minutes. Three short arrows marked times 2 cover the hour, and one long arrow above them is marked times 8. Bottom: a line from 0 to 20 minutes with a tick at 10. Two short arrows are marked times question mark, and one arrow above them is marked times 2.")
def steps(c):
    c.segment((0, YT), (3 * DX, YT))
    for k in range(4):
        c.tick((k * DX, YT)) if hasattr(c, "tick") else c.segment((k * DX, YT - 0.08), (k * DX, YT + 0.08))
        c.label((k * DX, YT - 0.1), str(20 * k), pos="below", size="footnotesize")
    for k in range(3):
        c.arrow((k * DX + 0.15, YT + 0.25), ((k + 1) * DX - 0.15, YT + 0.25), color="series1", label=r"\times 2",
                pos="above", at=0.5)
    c.arrow((0.15, YT + 0.95), (3 * DX - 0.15, YT + 0.95), color="ink", label=r"\times 8", pos="above", at=0.5)
    c.segment((0, YB), (DX, YB))
    for k in range(3):
        c.segment((k * DX / 2, YB - 0.08), (k * DX / 2, YB + 0.08))
        c.label((k * DX / 2, YB - 0.1), str(10 * k), pos="below", size="footnotesize")
    for k in range(2):
        c.arrow((k * DX / 2 + 0.1, YB + 0.25), ((k + 1) * DX / 2 - 0.1, YB + 0.25), color="series2",
                label=r"\times\,?", pos="above", at=0.5)
    c.arrow((0.1, YB + 0.95), (DX - 0.1, YB + 0.95), color="ink", label=r"\times 2", pos="above", at=0.5)
    c.text((3 * DX + 0.3, YT), "minutes", pos="right", size="footnotesize")
    c.text((DX + 0.3, YB), "minutes", pos="right", size="footnotesize")
