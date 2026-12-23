"""S2, Chapter 5, fig:break-count-up-close. 503 - 497 by counting up: from 497 hop 3 to 500, then 3 to 503. The hops add up to 6.

Method: open_line() of the kit with the marks 497, 500 and 503 at x = (n - 495) * 0.55; hop() for each step. The code checks 3 + 3 = 503 - 497.
"""
from mhb.figlib import HALF, figure
from mhb.figlib.school import kid

from s2kit import check, hop, mark, open_line

STOPS = (497, 500, 503)


def X(n):
    return (n - 495) * 0.55


ALT = ("A number line with marks at 497, 500 and 503. Two equal hops go from left to right, each labelled +3: from "
       "497 to 500, then from 500 to 503.")


@figure("s2-break-count-up-close", size=(HALF + 0.4, 1.2), alt=ALT)
def close(c):
    kid(c)
    open_line(c, X(495.5), X(504.5))
    for n in STOPS:
        mark(c, X(n), 0, str(n), size="large")
    steps = [b - a for a, b in zip(STOPS, STOPS[1:])]
    check("hops", sum(steps), 503 - 497)
    for (a, b), s in zip(zip(STOPS, STOPS[1:]), steps):
        hop(c, X(a), X(b), label=f"+{s}", size="large", height=0.6)
