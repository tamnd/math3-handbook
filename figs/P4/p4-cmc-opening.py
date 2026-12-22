"""P4, Chapter 2, fig:cmc-opening. Thirty winters of wet and dry days at Los Angeles, and the chain fitted to them.

Panel (a) draws the 2708 days of the record examples/P4/data/la-rain-djf.csv as 30 rows, one for each winter from
1991/92 at the top, with a dark cell for each wet day (precipitation above 0). Panel (b) draws the chain with two
states fitted to the 2678 pairs of consecutive days in the same winter. The program checks the counts 1879, 269,
265 and 265, the 536 wet days and the estimates a = 269/2148 and b = 1/2.
"""

from fractions import Fraction

from _cmc import bend, counts, loop, node, winters
from mhb.figlib import FULL, figure

WS, FIRST = winters()
N = counts(WS)
assert len(WS) == 30 and sum(map(len, WS)) == 2708 and sum(map(sum, WS)) == 536
assert N == [[1879, 269], [265, 265]] and sum(map(sum, N)) == 2678
A = Fraction(N[0][1], N[0][0] + N[0][1])
B = Fraction(N[1][0], N[1][0] + N[1][1])
assert A == Fraction(269, 2148) and B == Fraction(1, 2)
assert FIRST[0].year == 1991 and FIRST[-1].year == 2020 and all(d.month == 12 and d.day == 1 for d in FIRST)

if __name__ == "__main__":
    print(f"counts {N}; a = {A} = {float(A):.4f}; b = {B}; pi_wet = {A / (A + B)} = {float(A / (A + B)):.4f}")

ALT = ("Two panels. (a) A grid of 30 rows of about 90 small cells, one row for each winter from December 1991 to "
       "February 2021; the wet days are dark cells, scattered in short clusters, about one day in five. (b) Two "
       "circles, dry and wet, with an arrow from dry to wet marked a, an arrow from wet to dry marked b, and loops "
       "marked 1 - a and 1 - b.")


@figure("p4-cmc-opening", size=(FULL, 2.4), panels=2, ratios=(2.3, 1), share=False, aspect="equal", alt=ALT)
def opening(a, b):
    a.view(-1, 92, -31.5, 1.5)
    for i, w in enumerate(WS):
        y = -i - 1
        a.region([(0, y), (len(w), y), (len(w), y + 1), (0, y + 1)], color="series1", k=0.93)
        for d, s in enumerate(w):
            if s:
                a.region([(d, y), (d + 1, y), (d + 1, y + 1), (d, y + 1)], color="series1", k=0.0)
    a.text((-1, -0.5), "1991/92", pos="left", size="scriptsize")
    a.text((-1, -29.5), "2020/21", pos="left", size="scriptsize")
    a.text((0, 0.4), "1 Dec", pos="above right", size="scriptsize")
    a.text((90, 0.4), "end of Feb", pos="above left", size="scriptsize")
    a.caption = r"wet days, one row for each winter"
    b.view(-0.8, 2.8, -1.0, 1.55)
    p, q = (0.0, 0.0), (2.0, 0.0)
    node(b, p, r"\text{dry}", r=0.52, color="ink")
    node(b, q, r"\text{wet}", r=0.52, color="series1")
    bend(b, p, q, r=0.52, k=0.12, label="a", side=1, lgap=0.2)
    bend(b, q, p, r=0.52, k=0.12, label="b", side=1, lgap=0.2)
    loop(b, p, 90, r=0.52, label="1 - a", lr=0.75, s=0.17)
    loop(b, q, 90, r=0.52, label="1 - b", lr=0.75, s=0.17)
    b.caption = r"$a = \frac{269}{2148}$, $b = \frac12$"
