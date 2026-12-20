"""S10, Chapter 5, fig:imu-mirror. Multiplying by -1 gives the opposite: (-1) x 3 = -3 and (-1) x (-2) = 2. Each
number goes to its mirror image in 0."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import dot, move, signed_line

U = 0.45


@figure("s10-imu-mirror", size=(FULL, 1.9), alt="A number line from -5 to 5. An arrow above the line goes from 3 to -3 and is marked times -1. An arrow below the line goes from -2 to 2 and is marked times -1.")
def mirror(c):
    X = signed_line(c, -5, 5, unit=U)
    for v, below in [(3, False), (-2, True)]:
        end = move(c, X, v, Fraction(-2 * v), y=-0.27 if below else 0.0, rise=0.5, below=below,
                   label=r"\times(-1)")  # the arc below starts under the numbers
        assert end == -1 * v
        dot(c, X, v, hollow=True)
        dot(c, X, end)
