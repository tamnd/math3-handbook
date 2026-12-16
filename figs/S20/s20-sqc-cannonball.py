"""S20, Chapter 9, fig:sqc-cannonball (02-sqc-squares-proof.md).

For n = 1..30, the part after the point of the square root of P_n = 1^2 + ... + n^2 (sqrt(P_n) minus its whole part),
as bars. One unit of n is drawn 0.22 wide and the part is drawn 2 high. The part is 0 only for n = 1 (P = 1) and
n = 24 (P = 4900 = 70^2): these two places get dots. The labels are at n = 1, 5, 10, 15, 20, 24 and 30.
"""
import math

from mhb.figlib import FULL, figure

SX, SY = 0.22, 2.0
P = [n * (n + 1) * (2 * n + 1) // 6 for n in range(1, 31)]
frac = [math.sqrt(p) - math.isqrt(p) for p in P]
zero = [n for n, p in zip(range(1, 31), P) if math.isqrt(p) ** 2 == p]
assert zero == [1, 24] and P[23] == 4900 and math.isqrt(4900) == 70
assert min(f for n, f in zip(range(1, 31), frac) if n not in zero) > 0.01


@figure("s20-sqc-cannonball", size=(FULL * 0.85, 1.7), alt="Thin bars for n = 1 to 30. The height of bar n is the part after the point of the square root of the sum of the first n squares. The heights jump between 0 and 1 with no pattern. Only at n = 1 and n = 24 is the height 0; there the sum is 1 and 4900, which are squares.")
def cannonball(c):
    c.segment((0, 0), (31 * SX, 0), color="ink", width=0.5)
    c.segment((0, 0), (0, 1.05 * SY), color="ink", width=0.5)
    c.tick((0, SY), (1, 0))
    c.label((0, SY), "1", pos="left", size="footnotesize")
    c.label((0, 0), "0", pos="left", size="footnotesize")
    for n, f in zip(range(1, 31), frac):
        x = n * SX
        if f > 0:
            c.region([(x - 0.07, 0), (x + 0.07, 0), (x + 0.07, f * SY), (x - 0.07, f * SY)], color="accent", k=0.5)
        if (n % 5 == 0 and n != 25) or n in zero:
            c.label((x, 0), str(n), pos="below", size="footnotesize")
    for n in zero:
        c.point((n * SX, 0), color="accent", r=2.6)
    c.label((31 * SX, 0), "n", pos="right", size="footnotesize")
