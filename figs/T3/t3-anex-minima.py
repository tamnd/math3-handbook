"""T3, Chapter 9, fig:anex-minima. The points n a modulo 1 for n = 1, ..., 13 and a = (sqrt 5 - 1)/2.

The program checks that each point is within 1/13 of the multiple 8n/13 modulo 1, and that these are all different."""

from _anex import GOLDEN
from mhb.figlib import FULL, figure

Q = 13
PTS = [(n * GOLDEN % 1, n) for n in range(1, Q + 1)]
for x, n in PTS:
    d = abs(x - (8 * n % Q) / Q)
    assert min(d, 1 - d) < 1 / Q
assert len({8 * n % Q for n in range(1, Q + 1)}) == Q and abs(GOLDEN - 8 / 13) < 1 / 169
ORDER = [n for _, n in sorted(PTS)]
print(ORDER)
ALT = ("The segment from 0 to 1 with a tick at each multiple of 1/13. Thirteen points lie on it, about evenly. Above each point "
       "is its number n. From left to right the numbers are " + ", ".join(map(str, ORDER)) + ".")


@figure("t3-anex-minima", size=(FULL, 0.75), aspect="auto", alt=ALT)
def minima(c):
    c.view(-0.02, 1.02, -1, 1)
    c.segment((0, 0), (1, 0), width=0.6)
    for k in range(Q + 1):
        c.tick((k / Q, 0), (0, 1), length=8 if k in (0, Q) else 5)
    c.label((0, -0.1), "0", pos="below", size="footnotesize", gap=4)
    c.label((1, -0.1), "1", pos="below", size="footnotesize", gap=4)
    for k in (1, 2):
        c.label((k / Q, -0.1), r"\frac{%d}{13}" % k, pos="below", size="footnotesize", gap=4)
    for x, n in PTS:
        c.point((x, 0), str(n), pos="above", color="accent", lcolor="ink", size="footnotesize", r=2.0, gap=5)
