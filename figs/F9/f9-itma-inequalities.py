"""F9, Chapter 9, fig:itma-inequalities. The order of the four cardinals between aleph_1 and the continuum."""

from mhb.figlib import FULL, figure

NODES = [r"\aleph_1", r"\mathfrak{p}", r"\mathfrak{t}", r"\mathfrak{b}", r"\mathfrak{d}", r"2^{\aleph_0}"]
DX = 2.4
assert len(NODES) == 6

ALT = ("Six cardinals in a row: aleph_1, p, t, b, d and the continuum. An arrow goes from each one to the next. The "
       "arrow from p to t has an equality sign above it. A bracket below the last five has the words: all equal under "
       "MA.")


@figure("f9-itma-inequalities", size=(FULL * 0.95, 1.0), alt=ALT)
def inequalities(c):
    for k, name in enumerate(NODES):
        c.label((k * DX, 0), name, pos="center")
        if k:
            c.segment(((k - 1) * DX + 0.45, 0), (k * DX - 0.45, 0), color="accent" if k == 2 else "ink", width=0.9,
                      arrow="->")
    c.label((1.5 * DX, 0.08), "=", pos="above", size="footnotesize", color="accent")
    a, b, y = DX - 0.25, 5 * DX + 0.4, -0.55
    c.polyline([(a, y), (a, y - 0.15), (b, y - 0.15), (b, y)], color="muted", width=0.7)
    c.text((3 * DX, y - 0.2), "all equal under MA", pos="below", size="footnotesize")
