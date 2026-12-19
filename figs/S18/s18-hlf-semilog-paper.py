"""S18, Chapter 10, fig:hlf-semilog-paper (05-hlf-semi-log.md).

Semi-log paper for 1 to 1000: grid lines at log10(d * 10^k), d = 1..9, k = 0..2; numbered lines at 1, 10, 100, 1000.
Dots at (t, log10(3 * 2^t)), t = 0..8, on the line y = log 3 + t log 2.
"""
import math

from mhb.figlib import FULL, figure

LINES = sorted({math.log10(d * 10 ** k) for k in range(3) for d in range(1, 10)} | {3.0})
PTS = [(t, math.log10(3 * 2 ** t)) for t in range(9)]
assert 3 * 2 ** 8 == 768 and all(0 <= y <= 3 for _, y in PTS)
assert abs(LINES[1] - math.log10(2)) < 1e-12


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-hlf-semilog-paper", size=(FULL * 0.75, 2.6), aspect="auto", alt="A grid with hours 0 to 8 across. The vertical lines are evenly spaced, but the horizontal lines crowd together toward 10, 100 and 1000, which are evenly spaced and numbered, as are 1, 2, 5, 20, 50, 200 and 500. Nine dots from 3 at hour 0 to 768 at hour 8 lie on a straight line.")
def fig(c):
    for y in LINES:
        w = 0.6 if abs(y - round(y)) < 1e-9 else 0.3
        c.segment((0, y), (8.5, y), color="muted" if w > 0.5 else "light", width=w)
    for t in range(9):
        c.segment((t, 0), (t, 3), color="light", width=0.3)
    halo_axes(c, 0, 8.5, 0, 3.0, xlabel=r"\text{hours}", ylabel="", xticks=list(range(9)), yticks=[0, 1, 2, 3],
                 yticklabels=["1", "10", "100", "1000"], zero="")
    for v in (2, 5, 20, 50, 200, 500):
        c.label((0, math.log10(v)), str(v), pos="left", size="tiny", color="muted", math=False)
    c.function(lambda t: math.log10(3) + t * math.log10(2), 0, 8.3, color="series1")
    c.points(PTS, color="series1", r=1.5)
    c.label((8, math.log10(768)), "768", pos="below right", size="footnotesize", math=False)
    c.label((0, math.log10(3)), "3", pos="below right", size="footnotesize", math=False)
