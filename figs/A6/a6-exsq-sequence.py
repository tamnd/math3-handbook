"""A6, Chapter 2, fig:exsq-sequence. The elements of 0 -> Z -> Z -> Z/2 -> 0.

Top row: the integers n from -2 to 2. Middle row: the integers m from -4 to 4. Bottom row: the two elements of Z/2.
The first map is multiplication by 2, drawn as an arrow from n down to 2n; the second is reduction modulo 2, drawn
from each m to m mod 2. The program checks exactness on the window: the first map is injective, the second is onto,
and the image of the first is the set of even m, the kernel of the second.
"""

from mhb.figlib import FULL, figure

TOP = range(-2, 3)
MID = range(-4, 5)


def f(n): return 2 * n
def g(m): return m % 2


assert len({f(n) for n in TOP}) == len(TOP)                          # injective
assert {g(m) for m in MID} == {0, 1}                                 # onto
assert {f(n) for n in TOP} == {m for m in MID if g(m) == 0}          # image = kernel

ALT = ("Three rows of dots. The top row, labelled Z, has the integers from minus 2 to 2. The middle row, labelled Z, "
       "has the integers from minus 4 to 4, with the even ones coloured. An arrow labelled 2 goes from each top dot "
       "n straight down to the middle dot 2n. The bottom row, labelled Z/2, has two dots 0 and 1; each even middle "
       "dot has a line to 0 and each odd one a line to 1.")

DX = 0.55
YT, YM, YB = 2.0, 1.0, 0.0
XB = {0: -1.4, 1: 1.4}


@figure("a6-exsq-sequence", size=(FULL, 2.2), alt=ALT)
def sequence(c):
    for n in TOP:
        c.point((f(n) * DX, YT), str(n), pos="above", r=2.0, color="accent", size="footnotesize")
        c.arrow((f(n) * DX, YT - 0.1), (f(n) * DX, YM + 0.12), color="accent", width=0.5)
    for m in MID:
        even = g(m) == 0
        c.point((m * DX, YM), r=2.0, color="accent" if even else "ink")
        c.label((m * DX, YM), str(m), pos="above left" if even else "above", size="scriptsize", gap=2.6)
        c.segment((m * DX, YM - 0.08), (XB[g(m)], YB + 0.1), color="accent" if even else "muted", width=0.4)
    for x in (0, 1):
        c.point((XB[x], YB), str(x), pos="below", r=2.2, color="accent" if x == 0 else "ink", size="footnotesize")
    left = -4 * DX - 1.0
    for y, name in ((YT, r"\mathbb{Z}"), (YM, r"\mathbb{Z}"), (YB, r"\mathbb{Z}/2")):
        c.label((left, y), name, pos="center")
    c.label((left, (YT + YM) / 2), r"\downarrow 2", pos="center", size="footnotesize")
    c.label((left, (YM + YB) / 2), r"\downarrow \operatorname{mod}\, 2", pos="center", size="footnotesize")
