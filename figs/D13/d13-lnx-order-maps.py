"""D13, Chapter 2, fig:lnx-order-maps. The six order-preserving maps from 2 + 1 (a < b, and c apart) to the chain
1 < 2, each drawn as a panel with the elements placed at the height of their values. Checked: the maps are exactly
the maps f with f(a) <= f(b), there are six, and six is Omega(2 + 1, 2) = 2^2 (2 + 1)/2."""

from itertools import product

from mhb.figlib import figure

MAPS = [dict(zip("abc", v)) for v in product((1, 2), repeat=3)]
MAPS = [f for f in MAPS if f["a"] <= f["b"]]
assert len(MAPS) == 6 == 2 * 2 * (2 + 1) // 2
MAPS.sort(key=lambda f: (f["a"], f["b"], f["c"]))
assert [(f["a"], f["b"], f["c"]) for f in MAPS] == [(1, 1, 1), (1, 1, 2), (1, 2, 1), (1, 2, 2), (2, 2, 1),
                                                     (2, 2, 2)]

ALT = ("Six small panels side by side. Each has two dotted levels, 1 below and 2 above, and the three elements a, b "
       "and c placed on them. In the six panels the values of a, b and c are 1 1 1, 1 1 2, 1 2 1, 1 2 2, 2 2 1 and "
       "2 2 2. When a is on level 1 and b on level 2, a line joins them. In no panel is b below a.")


@figure("d13-lnx-order-maps", size=(4.6, 1.1), aspect="equal", alt=ALT)
def order_maps(c):
    for k, f in enumerate(MAPS):
        x0 = 1.9 * k
        for lev in (1, 2):
            c.segment((x0 - 0.2, lev - 1), (x0 + 1.2, lev - 1), color="light", width=0.4, dash="dotted")
        if k == 0:
            c.label((x0 - 0.35, 0), "1", size="scriptsize", pos="left")
            c.label((x0 - 0.35, 1), "2", size="scriptsize", pos="left")
        pa, pb, pc = (x0, f["a"] - 1), (x0 + 0.4, f["b"] - 1), (x0 + 1.0, f["c"] - 1)
        if f["a"] < f["b"]:
            c.segment(pa, pb, color="ink", width=0.7)
        c.point(pa, label="a", pos="below" if f["a"] == 1 else "above", r=2.2, color="series1", lcolor="ink")
        c.point(pb, label="b", pos="below" if f["b"] == 1 else "above", r=2.2, color="series1", lcolor="ink")
        c.point(pc, label="c", pos="below" if f["c"] == 1 else "above", r=2.2, color="series2", lcolor="ink")
