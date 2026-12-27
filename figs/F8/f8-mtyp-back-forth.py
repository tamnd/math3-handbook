"""F8 Chapter 7, fig:mtyp-back-forth. Three steps of the back and forth between two saturated models.

The example is M = N = (Q, <), which is countable and saturated. Step 1 goes forth: it takes 0 in M and chooses 5 in
N. Step 2 goes back: it takes 0 in N, which is below 5, so it chooses -1 in M, below 0. Step 3 goes forth: it takes 1
in M, above 0, and chooses 6 in N, above 5. The program checks after each step that the map is one to one and keeps
the order, so that it is partial elementary by the elimination of quantifiers for dense orders, and that the arrows
in the picture do not cross.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

STEPS = [("forth", Q(0), Q(5)), ("back", Q(-1), Q(0)), ("forth", Q(1), Q(6))]  # (kind, element of M, element of N)


def XM(v):
    return float(v) * 1.6


def XN(v):
    return (float(v) - 3) * 0.7


done = []
for kind, m, n in STEPS:
    done.append((m, n))
    ms, ns = [a for a, _ in done], [b for _, b in done]
    assert len(set(ms)) == len(ms) and len(set(ns)) == len(ns)
    assert all((a < c) == (b < d) for a, b in done for c, d in done)
order = sorted(done)
assert [XN(n) for _, n in order] == sorted(XN(n) for _, n in order)

ALT = ("Two horizontal lines: M on top with the points -1, 0 and 1, and N below with the points 0, 5 and 6. Three "
       "arrows join them. Arrow 1, forth, goes down from 0 in M to 5 in N. Arrow 2, back, goes up from 0 in N to -1 "
       "in M. Arrow 3, forth, goes down from 1 in M to 6 in N.")

YM, YN = 0.0, -1.9


@figure("f8-mtyp-back-forth", size=(FULL * 0.9, 2.0), alt=ALT)
def back_forth(c):
    c.segment((XM(-2.1), YM), (XM(2.1), YM), color="ink", width=0.6)
    c.segment((XN(-1.5), YN), (XN(7.5), YN), color="ink", width=0.6)
    c.label((XM(-2.1), YM), r"\mathfrak{M}", pos="left", gap=4)
    c.label((XN(-1.5), YN), r"\mathfrak{N}", pos="left", gap=4)
    for k, (kind, m, n) in enumerate(STEPS, 1):
        pm, pn = (XM(m), YM), (XN(n), YN)
        c.point(pm, r=2.0)
        c.point(pn, r=2.0)
        c.label(pm, str(m), pos="above", size="footnotesize", gap=4)
        c.label(pn, str(n), pos="below", size="footnotesize", gap=4)
        a, b = (pm, pn) if kind == "forth" else (pn, pm)
        a = (a[0] + 0.06 * (b[0] - a[0]), a[1] + 0.06 * (b[1] - a[1]))
        b = (b[0] - 0.06 * (b[0] - a[0]), b[1] - 0.06 * (b[1] - a[1]))
        c.arrow(a, b, color="accent", width=0.8)
        mid = ((pm[0] + pn[0]) / 2, (YM + YN) / 2)
        c.text(mid, f"{k}. {kind}", pos="right" if k == 3 else "left", size="footnotesize", gap=5)
