"""S10, Chapter 5, fig:imu-jumps. 3 x (-4) as three moves of -4 from 0, which end at -12."""

from mhb.figlib import FULL, figure
from _s10 import dot, move, signed_line

U = 0.31
N, B = 3, -4


@figure("s10-imu-jumps", size=(FULL, 1.4), alt="A number line from -14 to 2. Three dashed arrows, each marked -4, go from 0 to -4, from -4 to -8 and from -8 to -12.")
def jumps(c):
    X = signed_line(c, -14, 2, unit=U, every=2)
    at = 0
    for _ in range(N):
        at = move(c, X, at, B, rise=0.45)
    assert at == N * B == -12
    dot(c, X, 0, hollow=True)
    dot(c, X, at)
