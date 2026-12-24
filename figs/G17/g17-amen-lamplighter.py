"""G17, Chapter 7, fig:amen-lamplighter.

The set F_3 of the lamplighter group: the pairs (A, p) with A in {0, 1, 2} and 0 <= p < 3. A column is a set A, a row is a
position p. The columns stand in the order of the Gray code, so the arcs of one row do not cross. The program counts 24
elements and 16 edges that leave the set.
"""

from mhb.figlib import FULL, figure

N = 3
ORDER = [i ^ (i >> 1) for i in range(1 << N)]
COL = {on: i for i, on in enumerate(ORDER)}
F = {(on, p) for on in ORDER for p in range(N)}
STEPS = [((on, p), (on, p + 1)) for on in ORDER for p in range(-1, N)]
SWITCH = [((on, p), (on ^ (1 << p), p)) for on, p in F if COL[on] < COL[on ^ (1 << p)]]
LEAVE = [e for e in STEPS if (e[0] in F) != (e[1] in F)]
assert (len(F), len(LEAVE), len(SWITCH)) == (24, 16, 12)


def name(on):
    return r"\{" + ", ".join(str(i) for i in range(N) if on >> i & 1) + r"\}" if on else r"\varnothing"


ALT = ("Eight columns of three points. Vertical edges join the points of a column, and a dashed edge leads up from the top "
       "point and down from the bottom point of each column. Arcs join two columns in the same row: neighbours in the "
       "lowest row, columns with a distance of one or three in the middle row, and columns with a distance of up to seven "
       "in the top row.")


@figure("g17-amen-lamplighter", size=(FULL, 2.75), aspect="free", alt=ALT)
def lamplighter(c):
    c.view(-0.75, 7.6, -1.05, 3.2)
    for (on, p), (_, q) in STEPS:
        x, out = COL[on], ((on, p), (on, q)) in LEAVE
        lo, hi = (p, q) if not out else ((-0.55, 0) if p < 0 else (N - 1, N - 0.45))
        c.path([(x, lo), (x, hi)], color="series2" if out else "series1", width=1.3 if out else 1.0,
               dash="dashed" if out else "solid")
    for (on, p), (off, _) in SWITCH:
        x, y = COL[on], COL[off]
        h = 0.2 + 0.05 * (y - x - 1)
        c.path([(x + (y - x) * t / 24, p + 4 * h * t / 24 * (1 - t / 24)) for t in range(25)], color="muted", width=0.8)
    for on, p in F:
        c.point((COL[on], p), color="series1", r=2.0)
    for on, x in COL.items():
        c.label((x, -0.6), name(on), pos="below", size="footnotesize")
    for p in range(N):
        c.label((-0.3, p), f"p = {p}", pos="left", size="footnotesize")
