"""F5, Chapter 8, fig:cenum-two-listers. Deciding the even numbers from two listers (alg:cenum-decide).

The program dovetails HaltsIfEven of Chapter 1 and its mirror HaltsIfOdd (the program HaltsIfOdd of
examples/F5/ce) for the stages 0 to 20. It checks the stages of the test TestDecide: 2i is listed at 5i + 1 and
2i + 1 at 5i + 3, so the decider asked about 7 answers at the stage 18, from the lister of the odd numbers.
"""

from f5halt import HALTS_IF_EVEN, dovetail, steps
from f5kit import parse

from mhb.figlib import FULL, figure, tint

HALTS_IF_ODD = parse("""
1 dec(1, 5)
2 dec(1, 4)
3 dec(2, 1)
4 halt
5 dec(2, 5)
""")

S = 20
EVEN, _ = dovetail(lambda x, b: steps(HALTS_IF_EVEN, x, limit=b), S)
ODD, _ = dovetail(lambda x, b: steps(HALTS_IF_ODD, x, limit=b), S)
assert [(x, s) for x, _, s in EVEN] == [(2 * i, 5 * i + 1) for i in range(4)]
assert [(x, s) for x, _, s in ODD] == [(2 * i + 1, 5 * i + 3) for i in range(4)]
X, STAGE = 7, 18
assert (X, STAGE) in [(x, s) for x, _, s in ODD]

ALT = ("Two horizontal time lines with the stages 0 to 20. On the top line, the lister of HaltsIfEven marks 0, 2, 4 "
       "and 6 at the stages 1, 6, 11 and 16. On the bottom line, the lister of HaltsIfOdd marks 1, 3, 5 and 7 at "
       "the stages 3, 8, 13 and 18. A box on the right, the decider asked about 7, waits on both lines; a dashed "
       "line at the stage 18 meets the mark 7 on the bottom line, and the decider answers odd.")

DX = 0.4


@figure("f5-cenum-two-listers", size=(FULL, 1.6), alt=ALT)
def listers(c):
    c.view(-2.4, DX * S + 3.2, -1.55, 0.75)
    for y, found, name in ((0.0, EVEN, r"\text{HaltsIfEven}"), (-1.0, ODD, r"\text{HaltsIfOdd}")):
        c.arrow((0.0, y), (DX * S + 0.3, y), color="muted", width=0.4)
        c.label((-0.1, y), name, pos="left", size="scriptsize")
        for s in range(0, S + 1, 5):
            c.segment((DX * s, y - 0.06), (DX * s, y + 0.06), color="muted", width=0.4)
        for x, _, s in found:
            hit = (x, s) == (X, STAGE)
            c.point((DX * s, y), color="accent" if hit else "ink")
            c.label((DX * s, y), str(x), pos="above", size="scriptsize", color="accent" if hit else "ink",
                    halo=True)
    for s in range(0, S + 1, 5):
        c.label((DX * s, -1.0), str(s), pos="below", size="tiny", color="muted")
    c.label((DX * S + 0.3, -1.0), r"\text{stage}", pos="below right", size="tiny", color="muted")
    c.path([(DX * STAGE, 0.35), (DX * STAGE, -1.25)], color="accent", width=0.5, dash="dashed")
    c.rounded_rect(DX * S + 0.8, -0.85, DX * S + 3.1, -0.15, 0.1, color="accent", width=0.6,
                   fill=tint("accent", 0.88))
    c.label((DX * S + 1.95, -0.33), r"\text{decide } x = 7", pos="center", size="scriptsize")
    c.label((DX * S + 1.95, -0.65), r"\text{answer: odd}", pos="center", size="scriptsize")
