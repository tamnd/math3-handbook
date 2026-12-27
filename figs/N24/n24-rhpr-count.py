"""N24, Chapter 8, fig:rhpr-count. The free constants and the conditions for the indices -4, ..., 4.

For the unit circle and G(t) = t^kappa the program counts both numbers again with linear algebra: the coefficient of t^n in
Phi^+ - t^kappa Phi^- = g, with Phi^+ = sum of u_n t^n over n >= 0 and Phi^- = sum of v_n t^n over n <= top.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 12


def count(kappa, top):
    """The dimension of the null space and of the missing right sides, for frequencies between -N and N."""
    rows = range(-N, N + 1)
    cols = [{n: 1} for n in range(0, N + 1)]                                        # u_n t^n
    cols += [{n + kappa: -1} for n in range(-N - kappa, top + 1) if n + kappa <= N]  # v_n t^{n + kappa}
    a = np.array([[col.get(m, 0) for col in cols] for m in rows], float)
    rank = np.linalg.matrix_rank(a)
    return len(cols) - rank, len(rows) - rank


KAPPAS = range(-4, 5)
BOUNDED = [count(k, 0) for k in KAPPAS]
ZERO = [count(k, -1) for k in KAPPAS]
assert [tuple(map(int, x)) for x in BOUNDED] == [(max(k + 1, 0), max(-k - 1, 0)) for k in KAPPAS]
assert [tuple(map(int, x)) for x in ZERO] == [(max(k, 0), max(-k, 0)) for k in KAPPAS]

ALT = ("Two bar charts over kappa from -4 to 4. Bars upward show free constants, bars downward show conditions. Left, bounded at "
       "infinity: conditions 3, 2, 1 for kappa = -4, -3, -2, nothing for -1, and then 1, 2, 3, 4, 5 constants. Right, zero at "
       "infinity: conditions 4, 3, 2, 1 for kappa = -4 to -1, nothing for 0, and then 1, 2, 3, 4 constants.")


@figure("n24-rhpr-count", size=(FULL * 0.95, 2.2), panels=2, aspect="auto", alt=ALT)
def bars(left, right):
    for c, data, words in ((left, BOUNDED, r"bounded at $\infty$"), (right, ZERO, r"$\Phi(\infty) = 0$")):
        c.view(-4.7, 5.4, -4.9, 5.8)
        c.arrow((-4.6, 0), (5.0, 0), color="ink", width=0.7)
        c.label((5.0, 0), r"\kappa", pos="right", size="footnotesize", gap=2)
        for k, (free, conditions) in zip(KAPPAS, data):
            for h, color in ((free, "series1"), (-conditions, "series2")):
                if h:
                    c.polygon([(k - 0.32, 0), (k + 0.32, 0), (k + 0.32, h), (k - 0.32, h)], fill=color, color=color, width=0.4)
                    c.label((k, h), str(abs(int(h))), pos="above" if h > 0 else "below", size="scriptsize", gap=2)
            if not free and not conditions:
                c.point((k, 0), color="ink", r=2.0)
            down = free > 0 or not conditions
            c.label((k, 0), str(k), pos="below" if down else "above", size="scriptsize", gap=3)
        c.text((-4.6, 4.4), "constants", pos="right", size="scriptsize", color="series1", gap=0)
        c.text((4.6, -3.6), "conditions", pos="left", size="scriptsize", color="series2", gap=0)
        c.caption = words
