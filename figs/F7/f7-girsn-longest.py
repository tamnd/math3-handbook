"""F7, Chapter 6, fig:girsn-longest. Longest reductions of the erased numerals m̄ applied to n̄.

TABLE is what ExampleLongest prints (examples/F7/girsn), with the row m = 3, n = 3 from `girsn -nu` and a limit of
300000. Left, ν(m̄ n̄) against n for m = 1, 2, 3. Right, the number of terms in the reduction graph on a logarithmic
scale. The program recomputes with f7kit every row whose graph has at most 412 terms, by a search of the reduction
graph, and checks ν and the count against the table. It also checks that each point fits 2 + 2(n + ... + n^(m-1)) for
n ≥ 1 and m + 1 for n = 0, a pattern of the table that the chapter does not prove.
"""

import math

from f7kit import graph, parse

from mhb.figlib import FULL, figure

TABLE = """\
m n  nu  terms
1 0  2   3
1 1  2   3
1 2  2   3
1 3  2   3
2 0  3   4
2 1  4   6
2 2  6   12
2 3  8   30
3 0  4   5
3 1  6   13
3 2  14  412
3 3  26  175646
"""
ROWS = [tuple(int(x) for x in ln.split()) for ln in TABLE.splitlines()[1:]]


def numeral(n):
    return "(λf.λx." + "f(" * n + "x" + ")" * n + ")"


def nu_and_terms(m, n):
    nodes, edges = graph(parse(numeral(m) + numeral(n)), limit=500)
    nu = [0] * len(nodes)
    for _ in nodes:
        for i, j in edges:
            nu[i] = max(nu[i], nu[j] + 1)
    return nu[0], len(nodes)


for m, n, v, k in ROWS:
    if k <= 412:
        assert nu_and_terms(m, n) == (v, k), (m, n)
    assert v == (2 + 2 * sum(n ** j for j in range(1, m)) if n else m + 1), (m, n)
COLS = {1: "series1", 2: "series2", 3: "series3"}
H = 2.2
W = (FULL - 0.6) / 2
Y0, Y1 = 0.4, H - 0.3
ALT = ("Two plots with n from 0 to 3 across. Left, nu of m applied to n, from 0 to 26: for m = 1 a flat line at 2; "
       "for m = 2 the values 3, 4, 6, 8; for m = 3 the values 4, 6, 14, 26. Right, the number of terms of the "
       "reduction graph on a logarithmic scale from 1 to 10 to the 6: for m = 3 it goes 5, 13, 412, 175646, much "
       "faster than nu.")


def panel(c, x0, values, ymax, log, label):
    x1 = x0 + W - 0.35

    def xy(n, v):
        f = math.log10(v) / ymax if log else v / ymax
        return (x0 + (x1 - x0) * n / 3, Y0 + (Y1 - Y0) * f)
    c.segment((x0, Y0), (x1 + 0.05, Y0), color="ink", width=0.5)
    c.segment((x0, Y0), (x0, Y1 + 0.05), color="ink", width=0.5)
    ticks = [10 ** e for e in range(0, ymax + 1, 2)] if log else list(range(0, ymax + 1, 10))
    for v in ticks:
        p = xy(0, v)
        c.tick(p, direction=(1, 0))
        txt = (str(v) if v < 100 else f"10^{round(math.log10(v))}") if log else str(v)
        c.label((x0 - 0.04, p[1]), txt, pos="left", size="scriptsize", gap=0)
    for n in range(4):
        p = (xy(n, 1)[0], Y0)
        c.tick(p)
        c.label((p[0], Y0 - 0.05), str(n), pos="below", size="scriptsize", gap=0)
    c.text((x1 + 0.1, Y0), "n", pos="right", size="scriptsize", color="muted", gap=0)
    c.label((x0 + 0.1, Y1 + 0.15), label, pos="right", size="scriptsize", color="muted", gap=0)
    for m, col in COLS.items():
        pts = [xy(n, v) for (mm, n, v) in values if mm == m]
        c.polyline(pts, color=col, width=1.0)
        for p in pts:
            c.point(p, color=col, r=1.4)
        c.label((pts[-1][0] + 0.06, pts[-1][1]), f"m = {m}", pos="right", size="scriptsize", color=col, gap=0)


@figure("f7-girsn-longest", size=(FULL, H), alt=ALT)
def longest(c):
    c.view(0, FULL, 0, H)
    panel(c, 0.35, [(m, n, v) for m, n, v, k in ROWS], 30, False, r"\nu(\overline{m}\,\overline{n})")
    panel(c, 0.35 + W + 0.3, [(m, n, k) for m, n, v, k in ROWS], 6, True, r"\text{terms}")
