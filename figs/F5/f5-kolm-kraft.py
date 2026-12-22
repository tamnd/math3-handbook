"""F5, Chapter 12, fig:kolm-kraft. Kraft's inequality for the codes e-hat of e = 0, ..., 6.

The codes are leaves of the binary tree, 0 to the left and 1 to the right; below, each leaf owns the interval of
[0, 1) of the binary fractions that start with it, of measure 2^-|code|. The program checks the seven codes, that
none is a prefix of another, and that the measures add up to 7/8; the node 111 is the rest.
"""
from fractions import Fraction

from f5kolm import code, str_of

from mhb.figlib import FULL, figure, tint

CODES = [code(str_of(e)) for e in range(7)]
assert CODES == ["0", "100", "101", "11000", "11001", "11010", "11011"]
assert not any(a != b and b.startswith(a) for a in CODES for b in CODES)
TOTAL = sum(Fraction(1, 2 ** len(p)) for p in CODES)
assert TOTAL == Fraction(7, 8)
assert all(not code(str_of(e)).startswith(p) for e in range(7, 200) for p in CODES)
assert all(code(str_of(e)).startswith("111") for e in range(7, 200))

ALT = ("A binary tree drawn down from its root, left for 0 and right for 1. Its leaves are the seven codes 0, 100, "
       "101, 11000, 11001, 11010 and 11011, and the node 111 is drawn dashed for the codes of e from 7 on. Below the "
       "tree a bar for the interval from 0 to 1, cut into the intervals of the leaves: one half for 0, two eighths, "
       "four thirty-seconds. Together they cover 7/8, and the last eighth belongs to 111.")

W, DY = 9.6, 0.42
LEAVES = CODES + ["111"]
NODES = sorted({p[:k] for p in LEAVES for k in range(len(p) + 1)}, key=lambda s: (len(s), s))


def xpos(s):
    """A leaf of length at most 3 sits over the middle of its interval; the four leaves of length 5 are spread out,
    with a dashed line to their intervals; an inner node sits over the middle of its children."""
    if len(s) == 5:
        return 6.9 + 0.8 * int(s[3:], 2)
    if s in LEAVES:
        lo, hi = interval(s)
        return (lo + hi) / 2
    kids = [xpos(s + b) for b in "01" if s + b in NODES]
    return sum(kids) / len(kids)


def place(s):
    return xpos(s), -DY * len(s)


def interval(s):
    lo = float(Fraction(int(s, 2), 2 ** len(s))) * W
    return lo, lo + W / 2 ** len(s)


@figure("f5-kolm-kraft", size=(FULL, 1.9), alt=ALT)
def kraft(c):
    c.view(-0.3, 10.0, -3.25, 0.25)
    for s in NODES:
        if s:
            dashed = s.startswith("111")
            c.segment(place(s[:-1]), place(s), color="muted" if dashed else "ink", width=0.5,
                      dash="dashed" if dashed else "solid")
    y0, y1 = -2.75, -3.05
    for s in NODES:
        if len(s) == 5:
            lo, hi = interval(s)
            c.helper((xpos(s), -DY * len(s) - 0.32), ((lo + hi) / 2, y0))
        if s in CODES:
            c.point(place(s), r=2.0, color="accent")
            c.label(place(s), r"\mathtt{" + s + "}", pos="below", size="scriptsize", color="accent")
        elif s == "111":
            c.point(place(s), r=2.0, color="muted", hollow=True)
            c.label(place(s), r"\mathtt{111}\colon e \ge 7", pos="below", size="scriptsize", color="muted", halo=True)
        else:
            c.point(place(s), r=1.2)
    for s in LEAVES:
        lo, hi = interval(s)
        fill = tint("accent", 0.75) if s in CODES else "white"
        c.path([(lo, y0), (hi, y0), (hi, y1), (lo, y1)], closed=True, color="ink", width=0.4, fill=fill)
    c.label((0, y1), "0", pos="below", size="scriptsize")
    c.label((W, y1), "1", pos="below", size="scriptsize")
    c.label((W * 7 / 8, y1), "7/8", pos="below", size="scriptsize", color="accent")
