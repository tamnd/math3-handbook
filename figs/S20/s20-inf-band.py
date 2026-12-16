"""S20, Chapter 10, fig:inf-band (02-inf-partial-sums.md).

The partial sums 1 - 1/2^n for n = 1 to 12, and the band from 0.95 to 1.05 for the tolerance 0.05. A sum is in the
band exactly when 2^n > 20, so from n = 5 on.
"""
from mhb.figlib import FULL, figure

pts = [(n, 1 - 1 / 2 ** n) for n in range(1, 13)]
assert [n for n, v in pts if abs(v - 1) < 0.05] == list(range(5, 13))
SY, Y0 = 6.0, 0.4


def Y(v):
    return (v - Y0) * SY


@figure("s20-inf-band", size=(FULL * 0.8, 2.2), aspect="auto", alt="Dots of the partial sums of one half plus one quarter and so on, for n from 1 to 12. They rise from 0.5 towards 1. A shaded band from 0.95 to 1.05 surrounds the dashed line at 1. The dots from n equal to 5 on lie inside the band.")
def band(c):
    c.region([(0, Y(0.95)), (12.6, Y(0.95)), (12.6, Y(1.05)), (0, Y(1.05))], color="muted", k=0.85)
    c.axes(0, 12.6, 0, Y(1.08), xlabel="n", ylabel=r"S_n", xticks=[1, 5, 10],
           yticks=[Y(v) for v in (0.5, 0.75, 0.95, 1.05)], yticklabels=["0.5", "0.75", "0.95", "1.05"], zero="0.4")
    c.segment((0, Y(1)), (12.6, Y(1)), color="muted", dash="dashed")
    c.label((12.6, Y(1)), "1", pos="right", size="footnotesize")
    c.points([(n, Y(v)) for n, v in pts], color="accent", r=2.0)
    c.text((5, Y(0.95)), r"from $n = 5$ on, inside the band", pos="below right", size="footnotesize")
