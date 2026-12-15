"""S14, Chapter 1, fig:fn-dots-or-line. (a) The cost of tickets at 5 each: only whole numbers of tickets make sense,
so the graph is a row of separate dots. (b) The water in a tank, 10 litres at the start and 4 litres more each
minute: every time between makes sense, so the graph is a whole line."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane


@figure("s14-fn-dots-or-line", size=(FULL * 0.95, 2.7), alt="Two graphs. (a) Tickets across, from 0 to 6, cost up, from 0 to 30: seven separate dots at (0, 0), (1, 5), ..., (6, 30). (b) Minutes across, from 0 to 6, litres up, from 0 to 35: a solid line from (0, 10) to (6, 34).")
def dots_or_line(c):
    P = plane(c, 0, 6, 0, 30, ux=0.45, uy=0.08, xstep=1, ystep=5, xevery=1, yevery=2, names=("tickets", "cost"))
    for n in range(7):
        dot(c, P, (n, 5 * n), check=(5, 0), r=2.2)
    c.text(P((3, -7)), "(a) tickets at 5 each", pos="below", size="footnotesize")
    Q = plane(c, 0, 6, 0, 35, ux=0.45, uy=0.07, xstep=1, ystep=5, xevery=1, yevery=2, names=("min", "litres"),
              at=(4.6, 0))
    line(c, Q, 4, 10, (0, 6, 0, 35), arrow="")
    dot(c, Q, (0, 10), check=(4, 10), r=2.2)
    dot(c, Q, (2.5, 20), check=(4, 10), r=2.2, label="(2.5, 20)", pos="above left", size="scriptsize")
    c.text(Q((3, -8)), "(b) water in a tank", pos="below", size="footnotesize")
