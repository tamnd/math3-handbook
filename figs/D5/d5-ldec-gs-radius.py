"""D5, Chapter 13, fig:ldec-gs-radius. The radius of the Guruswami-Sudan algorithm for RS_256[255, 32], r = 1 to 400.

The program computes all 400 radii. The first r for the values 144, 153, 157, 159 to 166 are 1, 2, 3, 4, 5, 6, 7, 10, 14,
27 and 322. The horizontal axis is logarithmic.
"""

from math import log10, sqrt

from mhb.figlib import FULL, figure

N, K = 255, 32


def count(d):
    m = d // (K - 1)
    return (m + 1) * (d + 1) - (K - 1) * m * (m + 1) // 2


E, d = [], 0
for r in range(1, 401):
    while count(d) <= N * r * (r + 1) // 2:
        d += 1
    E.append(N - d // r - 1)
FIRST = {}
for r, e in enumerate(E, 1):
    FIRST.setdefault(e, r)
FIRST = {e: r for e, r in FIRST.items() if e == max(E[:r])}
assert FIRST == {144: 1, 153: 2, 157: 3, 159: 4, 160: 5, 161: 6, 162: 7, 163: 10, 164: 14, 165: 27, 166: 322}
TOP = N - sqrt(N * (K - 1))
assert 166.08 < TOP < 166.1 and (N - K) // 2 == 111

ALT = ("The multiplicity from 1 to 400 on a logarithmic axis and the radius from 105 to 170 upward. Points rise from 144 "
       "at r = 1 through 153 and 157 and flatten: 165 from r = 27 for most r and 166 at r = 322. A dashed line lies at 111, "
       "and a solid line at 166.09 lies just above the points.")


@figure("d5-ldec-gs-radius", size=(FULL * 0.8, 2.9), aspect="auto", alt=ALT)
def draw(c):
    x1 = log10(400)
    c.segment((-0.08, 105), (x1 + 0.06, 105), color="ink", width=0.7)
    c.segment((-0.08, 105), (-0.08, 171), color="ink", width=0.7)
    for r in (1, 2, 3, 5, 10, 27, 100, 322):
        c.segment((log10(r), 105), (log10(r), 104), color="ink", width=0.6)
        c.label((log10(r), 104), str(r), pos="below", size="scriptsize", color="muted")
    for e in (111, 120, 130, 140, 150, 160):
        c.label((-0.1, e), str(e), pos="left", size="scriptsize", color="muted")
    c.segment((-0.08, 111), (x1 + 0.03, 111), color="ink", width=1.0, dash="dashed")
    c.segment((-0.08, TOP), (x1 + 0.03, TOP), color="ink", width=0.8)
    for r, e in enumerate(E, 1):
        c.point((log10(r), e), color="accent", r=1.9 if r <= 30 or r == 322 else 0.9)
    c.label((0.03, 144), "144", pos="right", size="scriptsize")
    c.label((log10(27), 164.6), "165", pos="below", size="scriptsize")
    c.label((log10(322), 164.6), "166", pos="below", size="scriptsize")
    c.label((x1 + 0.03, TOP), "166.09", pos="above left", size="scriptsize")
    c.text((x1, 111), "unique decoding", pos="above left", size="footnotesize")
    c.label((x1 + 0.06, 105), "r", pos="right", size="footnotesize")
