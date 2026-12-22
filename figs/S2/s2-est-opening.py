"""S2, Chapter 7, fig:est-opening. (a) Ben's work for 286 + 315: he forgot both carries and wrote 11 under the ones, so his answer is 5911; (b) Lan's estimate on a number line from 0 to 1000: 286 is about 300 and 315 is about 300, so the sum is about 600.

Method: columns() of the kit with four columns in (a); line_with_ticks() and hop() of the kit in (b), with numbers only at 0, 300, 600 and 1000, and 600 in the accent. The code checks Ben's digits (2 + 3, 8 + 1, 6 + 5), the right sum 601 and the estimate 600.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns, hop, line_with_ticks

SCALE = 0.0036


ALT = ("(a) Ben's work: 286 plus 315 in columns, with no carries and 5911 under the line. (b) Lan's estimate: a "
       "number line from 0 to 1000 with a tick at each hundred, and two hops of +300, from 0 to 300 and from 300 to "
       "a dot at 600.")


@figure("s2-est-opening", size=(FULL, 1.9), panels=2, ratios=(0.6, 1.4), alt=ALT)
def opening(a, b):
    kid(a)
    kid(b)
    check("Ben", int(f"{2 + 3}{8 + 1}{6 + 5}"), 5911)
    check("right", 286 + 315, 601)
    columns(a, ["286", "315"], "+", "5911", ncols=4, size="large")
    a.caption = "Ben's work"
    X = line_with_ticks(b, 0, 1000, SCALE, 100, labels=False)
    for v in (0, 300, 600, 1000):
        b.label((X(v), -0.2), str(v), pos="below", size="footnotesize", color="accent" if v == 600 else "ink",
                gap=1.5)
    check("estimate", 300 + 300, 600)
    hop(b, X(0), X(300), label="+300", height=0.5)
    hop(b, X(300), X(600), label="+300", height=0.5)
    b.circle((X(600), 0), 0.08, color=None, fill="accent")
    b.path([(X(0), -0.6), (X(1000) + 0.35, 1.0)], color=None)
    b.caption = "Lan's estimate"
