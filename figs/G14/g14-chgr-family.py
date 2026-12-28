"""G14, Chapter 12, fig:chgr-family. The graph of r = N/D with N = (x^2-1)^2 and D = x^2 (x-2)^2.

The height is r/(1+r) = N/(N+D), so 0 is the bottom line and infinity is the top line.
"""

from mhb.figlib import FULL, figure


def n(x):
    return (x * x - 1) ** 2


def d(x):
    return x * x * (x - 2) ** 2


def height(x):
    return n(x) / (n(x) + d(x))


ZEROS, POLES = (-1, 1), (0, 2)
assert all(height(x) == 0 for x in ZEROS) and all(height(x) == 1 for x in POLES)
for x in ZEROS + POLES:                         # each contact is double: halving the step divides the gap by 4
    f = (lambda t: height(t)) if x in ZEROS else (lambda t: 1 - height(t))
    assert abs(f(x + 1e-3) / f(x + 5e-4) - 4) < 0.05
assert abs(height(1e6) - 0.5) < 1e-5 and all(0 <= height(k / 50) <= 1 for k in range(-500, 501))

ALT = ("A curve W between a bottom line, marked 0, and a top line, marked infinity. The curve touches the bottom line at "
       "two points and the top line at two points. The bottom line has the label W(0) = 2[-1] + 2[1], and the top line has "
       "the label W(infinity) = 2[0] + 2[2].")
A, B = -3.4, 4.4


@figure("g14-chgr-family", size=(FULL * 0.9, 2.3), aspect="auto", alt=ALT)
def family(c):
    c.segment((A, 0), (B, 0), color="muted", width=0.9)
    c.segment((A, 1), (B, 1), color="muted", width=0.9)
    c.curve([(A + (B - A) * i / 600, height(A + (B - A) * i / 600)) for i in range(601)], color="series1", width=1.4)
    for x in ZEROS:
        c.point((x, 0), color="series2", r=2.6)
        c.label((x, 0), f"{x}", pos="below", size="small", gap=6)
    for x in POLES:
        c.point((x, 1), color="series3", r=2.6)
        c.label((x, 1), f"{x}", pos="above", size="small", gap=6)
    c.label((A, 0), "0", pos="left", size="small", gap=5)
    c.label((A, 1), r"\infty", pos="left", size="small", gap=5)
    c.label((B, height(B)), "W", pos="right", color="series1", gap=5)
    c.label((B, 0), "W(0) = 2[-1] + 2[1]", pos="below left", color="series2", size="small", gap=5)
    c.label((B, 1), r"W(\infty) = 2[0] + 2[2]", pos="above left", color="series3", size="small", gap=5)
