"""S13, Chapter 7, fig:prb-not. The six faces of a die. The event A, a 5 or a 6, is the two shaded faces; the event
not A is the other four faces."""

from mhb.figlib import FULL, figure, tint
from _s13 import die

A = {5, 6}


@figure("s13-prb-not", size=(FULL, 1.2), alt="Six die faces in a row, from 1 to 6. The faces 5 and 6 are shaded and have a frame with the words A: 2 faces. The faces 1 to 4 have a dashed frame with the words not A: 4 faces.")
def not_a(c):
    xs = {k: 0.45 + (k - 1) * 0.75 + (0.25 if k >= 5 else 0) for k in range(1, 7)}
    for k in range(1, 7):
        die(c, (xs[k], 0.0), k, s=0.5, k=0.7 if k in A else 1.0)
    rest = set(range(1, 7)) - A
    assert len(A) + len(rest) == 6 and not (A & rest)
    lo, hi = min(rest), max(rest)
    c.rounded_rect(xs[lo] - 0.35, -0.35, xs[hi] + 0.35, 0.35, 0.08, color="ink", width=0.7, dash="dashed")
    c.rounded_rect(xs[5] - 0.35, -0.35, xs[6] + 0.35, 0.35, 0.08, color="accent", width=1.0)
    c.label(((xs[lo] + xs[hi]) / 2, 0.35), r"\text{not A: } 4 \text{ faces}", pos="above", size="footnotesize", gap=2)
    c.label(((xs[5] + xs[6]) / 2, 0.35), r"\text{A: } 2 \text{ faces}", pos="above", size="footnotesize", gap=2)
