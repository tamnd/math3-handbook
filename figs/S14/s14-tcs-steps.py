"""S14, Chapter 6, fig:tcs-steps. The whole-number points of x + y = 10, each with its worth 2x + 5y; the worth falls
by 3 at each step, and only (6, 4) is worth 32."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane

BOX = (0, 11, 0, 11)


@figure("s14-tcs-steps", size=(FULL * 0.6, 2.9), alt="A coordinate plane from 0 to 11 across and 0 to 11 up, with the line x + y = 10. Eleven dots sit on the line at the points with whole coordinates, from (0, 10) to (10, 0). Next to the dots are the numbers 50, 47, 44 and so on down to 20. The dot at (6, 4), with the number 32, is larger and dark.")
def steps(c):
    P = plane(c, *BOX, ux=0.32, uy=0.32, xevery=2, yevery=2)
    line(c, P, -1, 10, BOX, color="muted", width=0.8)
    worths = []
    for x in range(11):
        y = 10 - x
        w = 2 * x + 5 * y
        worths.append(w)
        hit = w == 32
        dot(c, P, (x, y), label=str(w), pos="above right", color="ink" if hit else "accent", r=3.4 if hit else 2.0,
            size="small" if hit else "scriptsize", check=(-1, 10))
    assert all(a - b == 3 for a, b in zip(worths, worths[1:])) and worths.count(32) == 1
