"""S14, front matter, fig:front-two-rules. Two rules with a constant rate as lines: (a) a taxi fare of 12 at the
start and 3 for each kilometre; (b) a candle of 20 cm that burns down 2 cm each hour."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane


@figure("s14-front-two-rules", size=(FULL, 2.6), alt="Two graphs side by side. (a) Distance in km across, from 0 to 8, and the fare up, from 0 to 40. A line goes up from (0, 12) to (8, 36), with dots at each whole kilometre. (b) Time in hours across, from 0 to 10, and the height of the candle in cm up, from 0 to 20. A line goes down from (0, 20) to (10, 0), with dots at each even hour.")
def two_rules(c):
    fare = (3, 12)
    P = plane(c, 0, 8, 0, 40, ux=0.42, uy=0.075, xstep=1, ystep=5, xevery=2, yevery=2, names=("km", "fare"))
    line(c, P, *fare, (0, 8, 0, 40), arrow="")
    for k in range(0, 9):
        dot(c, P, (k, 3 * k + 12), check=fare, r=1.9)
    c.text(P((4, -9)), "(a) a taxi fare", pos="below", size="footnotesize")
    candle = (-2, 20)
    Q = plane(c, 0, 10, 0, 20, ux=0.34, uy=0.15, xstep=1, ystep=2, xevery=2, yevery=2, names=("hours", "cm"),
              at=(5.6, 0))
    line(c, Q, *candle, (0, 10, 0, 20), arrow="")
    for k in range(0, 11, 2):
        dot(c, Q, (k, 20 - 2 * k), check=candle, r=1.9)
    c.text(Q((5, -4.5)), "(b) a candle", pos="below", size="footnotesize")
