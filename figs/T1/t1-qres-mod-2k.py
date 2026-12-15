"""T1, Chapter 3, fig:qres-mod-2k. The squares of the odd numbers modulo 32.

The sixteen odd numbers 1, 3, ..., 31 sit on a top row, and the classes 0, ..., 31 modulo 32 on a bottom row. An
arrow goes from x to x^2 mod 32. All arrows end at 1, 9, 17 or 25, the odd classes that are 1 modulo 8, and each of
these four receives four arrows. The program checks this.
"""

from mhb.figlib import FULL, figure

N = 32
SQ = {x: x * x % N for x in range(1, N, 2)}
assert sorted(set(SQ.values())) == [1, 9, 17, 25]
assert all(list(SQ.values()).count(r) == 4 for r in (1, 9, 17, 25))

ALT = ("Two rows of dots. The top row has the odd numbers 1 to 31, the bottom row the classes 0 to 31 modulo 32. "
       "Arrows go from each odd number to its square modulo 32. The arrows end only at 1, 9, 17 and 25, four arrows "
       "each, and these four bottom dots are orange.")


@figure("t1-qres-mod-2k", size=(FULL, 1.6), alt=ALT)
def rows(c):
    s = 0.19
    for x in SQ:
        c.arrow((x * s, 0.95), (SQ[x] * s, 0.08), color="series1", width=0.4)
    for x in SQ:
        c.point((x * s, 1.0), color="ink", r=1.3)
        c.label((x * s, 1.05), str(x), pos="above", size="scriptsize")
    for v in range(N):
        hit = v in SQ.values()
        c.point((v * s, 0), color="series2" if hit else "muted", hollow=not hit, r=1.6 if hit else 1.0)
        if hit or v % 4 == 0:
            c.label((v * s, -0.05), str(v), pos="below", size="scriptsize", color="series2" if hit else "muted")
    c.text((-0.25, 1.0), r"$x$", pos="center", size="footnotesize")
    c.text((-0.25, 0), r"$x^2$", pos="center", size="footnotesize")
