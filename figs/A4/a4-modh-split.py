"""A4, Chapter 8, fig:modh-split. A split and a non-split sequence with the ends Z/2.

Left: 0 -> Z/2 -> Z/2 + Z/2 -> Z/2 -> 0 with f(x) = (x, 0) and g(a, b) = b. Right: 0 -> Z/2 -> Z/4 -> Z/2 -> 0 with
f(x) = 2x and g(x) = x modulo 2. Each module is a column of dots, and solid arrows draw f and g. On the left a dashed
arrow s from 1 to (0, 1) is a splitting. The program checks that both sequences are exact, that on the left the
elements over 1 have order 2 and s(x) = (0, x) has gs = id, and that on the right the elements over 1 have order 4.
"""

from mhb.figlib import figure

LEFT_M = [(0, 0), (1, 0), (0, 1), (1, 1)]
RIGHT_M = [0, 2, 1, 3]


def lf(x): return (x, 0)
def lg(m): return m[1]
def rf(x): return (2 * x) % 4
def rg(m): return m % 2


for f, g, mid in ((lf, lg, LEFT_M), (rf, rg, RIGHT_M)):
    assert len({f(x) for x in (0, 1)}) == 2 and {g(m) for m in mid} == {0, 1}
    assert {f(x) for x in (0, 1)} == {m for m in mid if g(m) == 0}
assert all(lg(m) == 0 or ((2 * m[0]) % 2, (2 * m[1]) % 2) == (0, 0) for m in LEFT_M)
assert lg((0, 1)) == 1                                     # s(1) = (0, 1) is over 1, and s is additive
assert [m for m in RIGHT_M if rg(m) == 1] == [1, 3] and all((2 * m) % 4 != 0 for m in (1, 3))

ALT = ("Two panels, each with three columns of dots joined by arrows. Left: a column 0, 1 for Z/2, a column (0, 0), "
       "(1, 0), (0, 1), (1, 1) for Z/2 + Z/2 and a column 0, 1 for Z/2. Arrows f go from 0 and 1 to (0, 0) and (1, 0); "
       "arrows g go from (0, 0) and (1, 0) to 0, and from (0, 1) and (1, 1) to 1. A dashed arrow s goes back from 1 "
       "to (0, 1). Right: the same with a middle column 0, 2, 1, 3 for Z/4. Arrows f go from 0 and 1 to 0 and 2, and "
       "arrows g go from 0 and 2 to 0 and from 1 and 3 to 1. There is no dashed arrow.")

XS = (0.0, 1.5, 3.0)
YM = [1.2, 0.8, 0.2, -0.2]        # the middle column: the kernel on top, the elements over 1 below
YE = {0: 1.0, 1: 0.0}


def draw(c, mid, names, f, g, title, split):
    pos = {m: (XS[1], YM[i]) for i, m in enumerate(mid)}
    for x in (0, 1):
        c.point((XS[0], YE[x]), r=2.0)
        c.label((XS[0], YE[x]), str(x), pos="left", size="footnotesize")
        c.point((XS[2], YE[x]), r=2.0)
        c.label((XS[2], YE[x]), str(x), pos="right", size="footnotesize")
    for i, m in enumerate(mid):
        c.point(pos[m], r=2.0, color="accent" if g(m) == 1 else "ink")
        c.label(pos[m], names[i], pos="left" if split and m == mid[-1] else "above", size="scriptsize", gap=2.4)
    for x in (0, 1):
        p, q = (XS[0], YE[x]), pos[f(x)]
        c.arrow((p[0] + 0.12, p[1] + 0.12 * (q[1] - p[1]) / 1.5), (q[0] - 0.12, q[1] - 0.12 * (q[1] - p[1]) / 1.5),
                color="muted", width=0.5)
    for m in mid:
        p, q = pos[m], (XS[2], YE[g(m)])
        c.arrow((p[0] + 0.12, p[1] + 0.12 * (q[1] - p[1]) / 1.5), (q[0] - 0.12, q[1] - 0.12 * (q[1] - p[1]) / 1.5),
                color="muted", width=0.5)
    if split:
        q = pos[split]
        c.path([(XS[2] - 0.1, YE[1] - 0.12), (2.25, -0.55), (q[0] + 0.1, q[1] - 0.12)], color="accent", width=0.7,
               dash="dashed", arrow="->", smooth=True)
        c.label((2.25, -0.55), "s", pos="below", size="footnotesize", color="accent")
    c.label((0.75, 1.15), "f", pos="above", size="footnotesize", color="muted")
    c.label((2.25, 1.15), "g", pos="above", size="footnotesize", color="muted")
    c.label((XS[1], -0.85), title, pos="below", size="footnotesize")


@figure("a4-modh-split", size=(4.6, 2.2), panels=2, alt=ALT)
def split(left, right):
    draw(left, LEFT_M, ["(0,0)", "(1,0)", "(0,1)", "(1,1)"], lf, lg, r"\mathbb{Z}/2 \oplus \mathbb{Z}/2", (0, 1))
    draw(right, RIGHT_M, ["0", "2", "1", "3"], rf, rg, r"\mathbb{Z}/4", None)
