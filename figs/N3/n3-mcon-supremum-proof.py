"""N3, Chapter 6, fig:mcon-supremum-proof.

The two cases of the proof that an interval is connected. Suppose that open sets U and V split [a, b], with a in U
and b in V. The set S of the t with [a, t] inside U has the supremum s. In the top row s lies in U; then an
interval about s lies in U, and S goes past s. In the bottom row s lies in V; then an interval about s lies in V
and meets S, which lies in U.

The method: two number lines with marked points; the program checks that a < s - eps and s + eps < b.
"""

from mhb.figlib import FULL, figure

A, B, S, EPS = 0.0, 5.0, 2.8, 0.55
assert A < S - EPS and S + EPS < B
ROWS = (1.15, 0.0)
ALT = ("Two number lines from a to b. On each, a thick segment from a to the point s marks the set S. On the top "
       "line a bracket about s in the colour of U reaches past s. On the bottom line a bracket about s in the colour "
       "of V overlaps the segment S.")


@figure("n3-mcon-supremum-proof", size=(FULL * 0.85, 1.9), alt=ALT)
def sup(c):
    c.view(-0.5, 6.6, -0.45, 1.65)
    for y, col, word in ((ROWS[0], "series1", r"s \in U"), (ROWS[1], "series2", r"s \in V")):
        c.segment((A, y), (B, y), color="muted", width=0.6)
        c.segment((A, y), (S, y), color="series1", width=2.2)
        c.path([(S - EPS, y + 0.14), (S - EPS, y + 0.25), (S + EPS, y + 0.25), (S + EPS, y + 0.14)],
               color=col, width=1.0)
        for x, name in ((A, "a"), (S, "s"), (B, "b")):
            c.point((x, y), r=1.3)
            c.label((x, y), name, pos="below", size="footnotesize")
        c.label((S, y + 0.25), r"(s - \varepsilon, s + \varepsilon)", pos="above", size="scriptsize", color=col)
        c.label((B + 0.25, y), word, pos="right", size="footnotesize", color=col)
        c.label(((A + S) / 2, y), "S", pos="above", size="scriptsize", color="series1")
