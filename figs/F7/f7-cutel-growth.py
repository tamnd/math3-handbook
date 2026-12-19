"""F7, Chapter 4, fig:cutel-growth. The sizes of three derivations of Γ_n ⇒ q_n on a logarithmic scale.

TABLE is what `seq -growth 10` prints (examples/F7/seq): for n = 0, ..., 10 the number of cuts and of rules of the
derivation D_n of the function Family, the number of rules after Eliminate, and the number of rules of the
derivation that the prover G4ip finds. The figure checks the closed forms of prop:cutel-growth, 12n + 1 and
10 · 2^n - 9, and the form 3n · 2^n + 3 (for n ≥ 1) of the G4ip column, which the chapter leaves to an exercise.
"""

import math

from mhb.figlib import FULL, figure

TABLE = """\
n  cuts  rules  cut-free  G4ip
0  0     1      1         1
1  1     13     11        9
2  2     25     31        27
3  3     37     71        75
4  4     49     151       195
5  5     61     311       483
6  6     73     631       1155
7  7     85     1271      2691
8  8     97     2551      6147
9  9     109    5111      13827
10 10    121    10231     30723
"""
ROWS = [[int(x) for x in ln.split()] for ln in TABLE.splitlines()[1:]]
N = [r[0] for r in ROWS]
assert N == list(range(11)) and all(r[1] == r[0] for r in ROWS)
assert all(r[2] == 12 * n + 1 and r[3] == 10 * 2 ** n - 9 for n, r in zip(N, ROWS))
assert all(r[4] == (3 * n * 2 ** n + 3 if n else 1) for n, r in zip(N, ROWS))
SERIES = [("with cuts", "series1", [r[2] for r in ROWS]), ("cut-free", "series2", [r[3] for r in ROWS]),
          ("G4ip", "series3", [r[4] for r in ROWS])]

H = 2.45
X0, X1 = 0.75, FULL - 0.95
Y0, Y1 = 0.4, H - 0.35
TOPE = 5   # the axis goes up to 10^5
ALT = ("A plot with n from 0 to 10 across and the number of rules up, on a logarithmic scale from 1 to 10 to the 5. "
       "Three series: the derivation with cuts grows along a flat curve from 1 to 121 rules; the cut-free "
       "derivation doubles at each step, from 1 to 10231 rules; the derivation of G4ip grows faster still, from 1 "
       "to 30723 rules, and passes the cut-free one at n = 3.")


def xy(n, v):
    return (X0 + (X1 - X0) * n / 10, Y0 + (Y1 - Y0) * math.log10(v) / TOPE)


@figure("f7-cutel-growth", size=(FULL, H), alt=ALT)
def growth(c):
    c.view(0, FULL, 0, H)
    c.segment((X0, Y0), (X1 + 0.05, Y0), color="ink", width=0.5)
    c.segment((X0, Y0), (X0, Y1 + 0.05), color="ink", width=0.5)
    for e in range(TOPE + 1):
        p = xy(0, 10 ** e)
        c.tick(p, direction=(1, 0))
        c.label((X0 - 0.04, p[1]), "1" if e == 0 else ("10" if e == 1 else f"10^{e}"), pos="left",
                size="footnotesize", gap=0)
    for n in range(0, 11, 2):
        p = xy(n, 1)
        c.tick(p)
        c.label((p[0], Y0 - 0.05), str(n), pos="below", size="footnotesize", gap=0)
    c.text((X1 + 0.12, Y0), "n", pos="right", size="footnotesize", color="muted", gap=0)
    c.text((X0, Y1 + 0.22), "rules", pos="center", size="footnotesize", color="muted", gap=0)
    for name, col, vals in SERIES:
        pts = [xy(n, v) for n, v in zip(N, vals)]
        c.polyline(pts, color=col, width=1.0)
        for p in pts:
            c.point(p, color=col, r=1.4)
        c.text((pts[-1][0] + 0.08, pts[-1][1]), name, pos="right", size="footnotesize", color=col, gap=0)
