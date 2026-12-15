"""S10, Chapter 10, fig:pwr-negative. The powers of -2 on the number line: -2, 4, -8, 16. Each multiplication by
-2 doubles the distance from 0 and jumps to the other side, so the odd powers are negative and the even powers are
positive."""

from mhb.figlib import FULL, figure
from _s10 import dot, move, signed_line

U = 0.2
RISE = [0.4, 1.3, 2.7]   # the arcs grow, so that their labels stay apart
POW = [(-2) ** n for n in range(1, 5)]


@figure("s10-pwr-negative", size=(FULL, 1.9), alt="A number line from -10 to 18. Dots at -2, 4, -8 and 16, named minus 2 to the 1, to the 2, to the 3 and to the 4. Arcs labelled times minus 2 go from -2 to 4, from 4 to -8 and from -8 to 16, each arc higher than the one before.")
def negative(c):
    assert POW == [-2, 4, -8, 16]
    labels = {v: "" for v in range(-10, 19, 2)}
    labels.update({v: str(v) for v in POW + [0]})
    X = signed_line(c, -10, 18, unit=U, step=2, labels=labels)
    for n, (a, b) in enumerate(zip(POW, POW[1:])):
        end = move(c, X, a, b - a, rise=RISE[n], label="" if n == 0 else r"\times (-2)")
        if n == 0:          # the first arc is low: its label goes to its left, clear of the dashed arc
            c.label((X(a) - 0.05, 0.2), r"\times (-2)", pos="above left", color="accent", size="small", gap=1.4)
        assert end == b
    for n, v in enumerate(POW, start=1):
        dot(c, X, v)
        c.label((X(v), 0), f"(-2)^{{{n}}}", pos="below", size="footnotesize", gap=13)
