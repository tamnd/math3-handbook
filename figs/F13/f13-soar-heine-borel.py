"""F13, Chapter 10, fig:soar-heine-borel. The cover of the interval from 0 to 1 that belongs to a small tree.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

TREE = ["", "1"]
OUTER = [s + d for s in TREE for d in "01" if s + d not in TREE]
assert OUTER == ["0", "10", "11"]
UNIT = 27


def closed(s):
    a, n = F(0), F(1)
    for d in s:
        n /= 3
        a += 2 * n * int(d)
    return a, a + n


def parts(a, b):
    assert (a * UNIT).denominator == (b * UNIT).denominator == 1
    return int(a * UNIT), int(b * UNIT)


def widen(s):
    a, b = closed(s)
    return a - (b - a) / 3, b + (b - a) / 3


J = {s: parts(*closed(s)) for s in TREE + OUTER}
GAP = {s: parts(closed(s)[0] + (closed(s)[1] - closed(s)[0]) / 3, closed(s)[1] - (closed(s)[1] - closed(s)[0]) / 3) for s in TREE}
OUT = {s: parts(*widen(s)) for s in OUTER}
assert GAP == {"": (9, 18), "1": (21, 24)} and OUT == {"0": (-3, 12), "10": (17, 22), "11": (23, 28)}
ALL = list(GAP.values()) + list(OUT.values())
assert all(any(a < F(k, 2) < b for a, b in ALL) for k in range(2 * UNIT + 1))   # ends and middles: the five cover the interval
assert [i for i in ALL if i[0] < J["1"][0] < i[1]] == [OUT["10"]]                # only one contains the point 18/27

HI = 2.9
ALT = ("A horizontal line from 0 to 1 with marks at 9, 12, 17, 18, 21, 22, 23 and 24 parts of 27. Above the line are the closed intervals J of the tree: the one of the "
       "empty sequence from 0 to 27, and the one of the sequence 1 from 18 to 27. Below the line are the open intervals of the cover. "
       "The two gaps go from 9 to 18 and from 21 to 24. The three outer intervals go from minus 3 to 12, from 17 to 22 and from 23 to 28. "
       "A dashed vertical line goes down from the left end of the second closed interval, at 18, and meets only the outer interval from 17 to 22.")


@figure("f13-soar-heine-borel", size=(FULL, HI), alt=ALT)
def heine_borel(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    u = (W - 0.5) / 31.6

    def X(k):
        return 0.25 + u * (k + 3.3)

    line = 4.2
    x = X(18)
    for lo, hi in ((0.35, line - 0.55), (line, line + 0.85)):
        c.segment((x, lo), (x, hi), color="muted", width=0.6, dash="dashed")
    c.segment((X(-3.3), line), (X(28.3), line), color="muted", width=0.5)
    c.segment((X(0), line), (X(UNIT), line), width=1.4)
    for k in sorted({0, UNIT, *(e for i in ALL for e in i if 0 < e < UNIT)}):
        c.segment((X(k), line - 0.09), (X(k), line + 0.09), width=0.7)
        c.label((X(k), line - 0.33), str(k), pos="center", size="scriptsize")
    for s, y in zip(TREE, (line + 1.75, line + 0.85)):
        a, b = J[s]
        c.segment((X(a), y), (X(b), y), width=1.4)
        for k in (a, b):
            c.point((X(k), y), r=1.7)
        c.label(((X(a) + X(b)) / 2, y + 0.3), rf"J_{{{s or chr(92) + 'emptyset'}}}", pos="center", size="small")
    rows = [("gap of $\\emptyset$", GAP[""], 2.95), ("gap of 1", GAP["1"], 2.95), ("$U_0$", OUT["0"], 1.75), ("$U_{10}$", OUT["10"], 1.75),
            ("$U_{11}$", OUT["11"], 0.55)]
    for t, (a, b), y in rows:
        gap = t.startswith("gap")
        c.rounded_rect(X(a), y - 0.09, X(b), y + 0.09, 0.05, color="ink" if gap else "accent", width=0.7, fill="white" if gap else tint("accent", 0.6))
        c.text(((X(a) + X(b)) / 2 + (0.35 if t == "$U_{10}$" else 0), y + 0.36), t, size="small")
        c.label((X(a) - 0.05, y - 0.3), str(a), pos="center", size="scriptsize", color="muted")
        c.label((X(b) + (0.28 if b == 18 else 0.05), y - 0.3), str(b), pos="center", size="scriptsize", color="muted")
