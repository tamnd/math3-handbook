"""T5, Chapter 12, fig:lhmk-decision. The decision by the rank, as a tree."""

from mhb.figlib import FULL, figure

BRANCHES = [("n = 2", [r"at each prime", r"$-d(Q)$ is a square"], "zero exactly if true"),
            ("n = 3", [r"at each prime", r"$\varepsilon_p = (-1, -d)_p$"], "one place is free"),
            ("n = 4", [r"at each prime", r"$d(Q) \neq 1$ or $\varepsilon_p = (-1, -1)_p$"], "zero exactly if true"),
            (r"n \geq 5", ["no condition"], "always a zero")]

ALT = ("A tree. The first box asks if all coefficients have the same sign. The branch yes leads to the answer no zero, at "
       "the real place. The branch no leads to four boxes for the ranks 2, 3, 4 and at least 5. Rank 2 asks for -d(Q) a "
       "square, rank 3 for one sign at each prime, rank 4 for a sign only where d(Q) is a square, and rank 5 or more has "
       "no condition.")


def box(c, x, y, w, h, fill=False):
    pts = [(x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h)]
    if fill:
        c.region(pts, color="accent", edge="ink", width=0.7)
    else:
        c.polygon(pts, color="ink", width=0.7)


@figure("t5-lhmk-decision", size=(FULL, 2.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.2, 16.2, -1.4, 7.0)
    box(c, 6.2, 6.2, 2.7, 0.5)
    c.text((6.2, 6.2), "Do all $a_i$ have the same sign?", pos="center", size="footnotesize", gap=0)
    c.arrow((8.95, 6.2), (11.3, 6.2), color="ink")
    c.text((10.1, 6.55), "yes", pos="center", size="scriptsize", color="muted", gap=0)
    box(c, 13.4, 6.2, 2.0, 0.5)
    c.text((13.4, 6.2), r"no zero at $v = \infty$", pos="center", size="footnotesize", gap=0)
    c.segment((6.2, 5.7), (6.2, 4.9), color="ink")
    c.text((6.45, 5.3), "no", pos="right", size="scriptsize", color="muted", gap=0)
    xs = [1.8, 5.8, 10.1, 14.4]
    ws = [1.65, 1.65, 2.15, 1.6]
    c.segment((xs[0], 4.9), (xs[-1], 4.9), color="ink")
    for x, w, (rank, lines, last) in zip(xs, ws, BRANCHES):
        c.arrow((x, 4.9), (x, 3.75), color="ink")
        c.label((x + 0.15, 4.35), rank, pos="right", size="footnotesize", gap=0)
        box(c, x, 2.8, w, 0.95, fill=len(lines) == 1)
        for k, line in enumerate(lines):
            c.text((x, 2.8 + (len(lines) - 1) * 0.38 - 0.76 * k), line, pos="center", size="scriptsize", gap=0)
        c.text((x, 1.2), last, pos="center", size="scriptsize", color="muted", gap=0)
    c.brace((12.2, 0.6), (0.2, 0.6))
    c.text((6.2, -0.4), r"check $p = 2$ and the primes $p \mid a_1 \cdots a_n$", pos="center", size="footnotesize", gap=0)
