"""F5, Chapter 12, fig:kolm-counting. The counting argument of thm:kolm-incompressible.

Left: the 7 strings of length less than 3, matched one to one with the first 7 strings of length 3; the string 111
is left over. Right: for n = 1, ..., 16, the bound 2^n - 1 and the number of strings x of length n with C_D(x) < n,
where it is not zero, on a scale of log_2. The counts come from short_count, the mirror of Count in count.go, which
runs D on every program of length less than n.
"""
import math

from f5kolm import run_d, str_of

from mhb.figlib import FULL, figure


def short_count(n):
    """The number of strings of length n printed by D-programs of length less than n (Count(n, 0).Short)."""
    return len({x for e in range(2 ** n - 1) if (x := run_d(str_of(e))) is not None and len(x) == n})


SHORT = [str_of(e) for e in range(7)]
LONG = [str_of(e) for e in range(7, 15)]
assert len(SHORT) == 7 and all(len(s) < 3 for s in SHORT) and all(len(x) == 3 for x in LONG)
assert LONG[-1] == "111"

NS = range(1, 17)
COUNT = {n: short_count(n) for n in NS}
assert [COUNT[n] for n in NS] == [0] * 9 + [34, 2, 76, 2, 130, 38, 256]
assert all(COUNT[n] <= 2 ** n - 1 for n in NS)

ALT = ("Left: two columns of strings. The 7 strings of length less than 3, from the empty string to 11, each with an "
       "arrow to a different string of length 3, from 000 to 110. The string 111 has no arrow. Right: a plot for n "
       "from 1 to 16 on a scale of powers of 2. The bound 2 to the n minus 1 rises as a line. The number of strings "
       "of length n with a shorter D-program is zero up to n = 9, then 34, 2, 76, 2, 130, 38 and 256, far below the "
       "line.")

DY = 0.3
X0, SX, SY = 5.2, 0.31, 0.15


def pt(n, v):
    return (X0 + SX * n, SY * math.log2(v))


@figure("f5-kolm-counting", size=(FULL, 1.9), alt=ALT)
def counting(c):
    c.view(-0.6, 11.0, -0.45, 2.95)
    for i, s in enumerate(SHORT):
        y = 2.4 - DY * i
        c.label((0.6, y), r"\mathtt{" + s + "}" if s else r"\varepsilon", pos="left", size="footnotesize")
        c.arrow((0.7, y), (2.0, 2.4 - DY * i), color="muted", width=0.5)
    for i, x in enumerate(LONG):
        y = 2.4 - DY * i
        c.label((2.1, y), r"\mathtt{" + x + "}", pos="right", size="footnotesize",
                color="accent" if x == "111" else "ink")
    c.label((0.3, 2.75), r"\lvert p \rvert < 3", pos="center", size="scriptsize", color="muted")
    c.label((2.4, 2.75), r"\lvert x \rvert = 3", pos="center", size="scriptsize", color="muted")
    c.path([(X0, 0), (X0 + SX * 16.6, 0)], color="ink", width=0.4, arrow="->")
    c.path([(X0, 0), (X0, SY * 16.8)], color="ink", width=0.4, arrow="->")
    for n in (1, 4, 8, 12, 16):
        c.tick((X0 + SX * n, 0), (0, 1))
        c.label((X0 + SX * n, 0), str(n), pos="below", size="scriptsize")
    for k in (0, 4, 8, 12, 16):
        c.tick((X0, SY * k), (1, 0))
        c.label((X0, SY * k), f"2^{{{k}}}", pos="left", size="scriptsize")
    c.label((X0 + SX * 16.6, 0), "n", pos="right", size="footnotesize")
    c.polyline([pt(n, 2 ** n - 1) for n in NS], color="accent", width=0.8)
    c.label(pt(14, 2 ** 14 - 1), r"2^n - 1", pos="above left", size="scriptsize", color="accent")
    for n in NS:
        if COUNT[n]:
            c.point(pt(n, COUNT[n]), r=1.8)
    c.label(pt(11, COUNT[11]), r"\#\{x : C_D(x) < n\}", pos="left", size="scriptsize")
