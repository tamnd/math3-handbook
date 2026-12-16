"""F2, Chapter 10, fig:pa-goodstein. The first 12 terms of the Goodstein sequences from 3, 4, 5 and 6, on a log scale.
The sequence from 3 reaches 0 after 5 steps; the others still grow, and the sequence from 6 passes 2 million by
step 11.

The program computes the sequences with the hereditary base bump, as in examples/F2/arith/goodstein.go, and checks
the values quoted in the text.
"""

import math

from mhb.figlib import FULL, figure


def bump(n, b):
    """Write n in hereditary base b, replace every b by b + 1, and evaluate."""
    out, e = 0, 0
    while n:
        d = n % b
        if d:
            out += d * (b + 1) ** bump(e, b)
        n //= b
        e += 1
    return out


def goodstein(m, steps):
    seq, b = [m], 2
    while len(seq) < steps and seq[-1] > 0:
        seq.append(bump(seq[-1], b) - 1)
        b += 1
    return seq


STEPS = 12
SEQS = {m: goodstein(m, STEPS) for m in (3, 4, 5, 6)}
assert SEQS[3] == [3, 3, 3, 2, 1, 0]
assert SEQS[4] == [4, 26, 41, 60, 83, 109, 139, 173, 211, 253, 299, 348]
assert SEQS[5][:4] == [5, 27, 255, 467]
assert SEQS[6][-1] == 2011162 and SEQS[6][-1] > 2 * 10 ** 6

ALT = ("A plot with step 0 to 11 on the horizontal axis and the value on a log scale, from 1 to 10 million, on the "
       "vertical axis, with 0 drawn on the horizontal axis. Four broken lines show the Goodstein sequences from 3, "
       "4, 5 and 6. The line from 3 stays at "
       "3, then falls to 2, 1 and 0 by step 5. The line from 4 climbs to 348, the line from 5 to 7126, and the line "
       "from 6, in accent, climbs to about 2 million at step 11.")

H_IN = 2.2
YMAX = 7


@figure("f2-pa-goodstein", size=(FULL, H_IN), alt=ALT)
def goodstein_plot(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, y0, x1, y1 = 1.4, 1.05, W - 1.3, H - 0.2
    sx, sy = (x1 - x0) / (STEPS - 1), (y1 - y0) / YMAX

    def P(i, v):
        return (x0 + i * sx, y0 + math.log10(v) * sy if v > 0 else yb)

    yb = y0 - 0.45
    c.segment((x0, yb), (x1, yb), color="muted", width=0.5)
    c.segment((x0, yb), (x0, y1), color="muted", width=0.5)
    c.label((x0, yb), r"0", pos="left", size="scriptsize", color="muted")
    for i in range(STEPS):
        c.tick((x0 + i * sx, yb), length=2.0, color="muted")
        c.label((x0 + i * sx, yb), rf"{i}", pos="below", size="scriptsize", color="muted")
    for k in range(0, YMAX + 1, 2):
        c.tick((x0, y0 + k * sy), direction=(1, 0), length=2.0, color="muted")
        c.label((x0, y0 + k * sy), rf"10^{{{k}}}", pos="left", size="scriptsize", color="muted")
    c.text((x1 + 0.3, yb), "step", pos="right", size="scriptsize", color="muted")
    for m, seq in SEQS.items():
        col = "accent" if m == 6 else ("muted" if m == 3 else "ink")
        pts = [P(i, v) for i, v in enumerate(seq)]
        c.path(pts, color=col, width=0.8)
        for p in pts:
            c.point(p, color=col, r=1.2)
        c.label(pts[-1], rf"m = {m}", pos="above right" if m == 3 else "right", size="scriptsize", color=col)
