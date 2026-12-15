"""S13, Chapter 9, fig:tre-penalties. Leo's two penalties, each a goal G with the probability 0.7 and a miss M with
0.3. Each leaf shows how many of the 100 pairs of digits from 00 to 99 give that path."""

from mhb.figlib import FULL, figure
from _s13 import tree

GOAL, MISS = range(0, 7), range(7, 10)


@figure("s13-tre-penalties", size=(FULL, 1.6), alt="A tree for two penalties. The first branches are G with 0.7 and M with 0.3, and from each the same two branches again. The four leaves are GG with 7 times 7, 49 pairs of digits; GM with 7 times 3, 21 pairs; MG with 3 times 7, 21 pairs; MM with 3 times 3, 9 pairs.")
def penalties(c):
    digits = {"G": GOAL, "M": MISS}
    count = lambda p: sum(1 for a in range(10) for b in range(10) if a in digits[p[0]] and b in digits[p[1]])
    assert [count(p) for p in ("GG", "GM", "MG", "MM")] == [49, 21, 21, 9]
    name = lambda s: s[len(r"\mathrm{"):-1]
    S = [r"\mathrm{G}", r"\mathrm{M}"]
    out = tree(c, [S, S], at=(0.6, 0.0), dx=1.2, dy=0.36, probs=[["0.7", "0.3"], ["0.7", "0.3"]], size="footnotesize",
               leaf=lambda p: rf"{len(digits[name(p[0])])} \times {len(digits[name(p[1])])} = "
                              rf"{count(name(p[0]) + name(p[1]))}")
    assert sum(count(name(p[0]) + name(p[1])) for p, _ in out) == 100
    c.text((4.2, 0.75), "pairs of digits", pos="center", size="footnotesize")
