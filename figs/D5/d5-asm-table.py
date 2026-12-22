"""D5, Chapter 11, fig:asm-table. The designs of the chapter with their parameters.

For each design the program computes the numbers lambda_s from b and checks that they are integers, that lambda_t is the
stated lambda and, for t = 2 or more, that b is at least v (Fisher's inequality).
"""

from fractions import Fraction
from math import comb

from mhb.figlib import FULL, figure, tint

DESIGNS = [(2, 7, 3, 1, 7), (2, 7, 4, 2, 7), (3, 8, 4, 1, 14), (4, 11, 5, 1, 66), (5, 12, 6, 1, 132), (3, 22, 6, 1, 77),
           (4, 23, 7, 1, 253), (4, 23, 8, 4, 506), (5, 24, 8, 1, 759), (5, 24, 12, 48, 2576), (5, 24, 16, 78, 759)]
WITT = {(4, 11, 5), (5, 12, 6), (4, 23, 7), (5, 24, 8)}
for t, v, k, lam, b in DESIGNS:
    steps = [Fraction(b * comb(k, s), comb(v, s)) for s in range(t + 1)]
    assert all(x.denominator == 1 for x in steps) and steps[-1] == lam and b >= v
assert all((t, v, k) not in WITT or lam == 1 for t, v, k, lam, b in DESIGNS)

ALT = ("A table with eleven rows. Each row has a design t-(v, k, lambda), its number b of blocks, and a bar for k/v. The designs "
       "are 2-(7,3,1) with 7 blocks, 2-(7,4,2) with 7, 3-(8,4,1) with 14, 4-(11,5,1) with 66, 5-(12,6,1) with 132, 3-(22,6,1) "
       "with 77, 4-(23,7,1) with 253, 4-(23,8,4) with 506, 5-(24,8,1) with 759, 5-(24,12,48) with 2576 and 5-(24,16,78) with "
       "759. The rows 4-(11,5,1), 5-(12,6,1), 4-(23,7,1) and 5-(24,8,1) have a star.")


@figure("d5-asm-table", size=(FULL, 2.75), aspect="auto", alt=ALT)
def table(c):
    x1, x2, x3 = 2.35, 3.1, 6.6
    c.label((0.35, 0.95), r"t\text{-}(v, k, \lambda)", pos="right", size="footnotesize", gap=0)
    c.label((x1, 0.95), "b", pos="left", size="footnotesize", gap=0)
    c.label((x2, 0.95), "k/v", pos="right", size="footnotesize", gap=0)
    c.segment((0, 0.55), (x3 + 0.65, 0.55), color="ink", width=0.7)
    for i, (t, v, k, lam, b) in enumerate(DESIGNS):
        y = -i
        if (t, v, k) in WITT:
            c.label((0.12, y), r"\star", pos="center", size="normalsize", color="accent", gap=0)
        c.label((0.35, y), rf"{t}\text{{-}}({v}, {k}, {lam})", pos="right", size="footnotesize", gap=0)
        c.label((x1, y), str(b), pos="left", size="footnotesize", gap=0)
        end = x2 + (x3 - x2) * k / v
        c.polygon([(x2, y - 0.28), (x3, y - 0.28), (x3, y + 0.28), (x2, y + 0.28)], color="muted", width=0.4, fill="white")
        c.polygon([(x2, y - 0.28), (end, y - 0.28), (end, y + 0.28), (x2, y + 0.28)], color="muted", width=0.4,
                  fill="accent" if lam == 1 else tint("accent", 0.6))
        c.label((x3 + 0.65, y), f"{k}/{v}", pos="left", size="footnotesize", gap=0)
