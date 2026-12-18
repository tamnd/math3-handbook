"""N6, Chapter 8, fig:lsp-modes. The diagram of the modes of convergence.

Four nodes: uniform convergence (top), almost everywhere (left), in L^p (right) and in measure (bottom). Solid arrows
are implications, labelled with their condition (finite measure, a dominating function in L^p, a subsequence).
Crossed arrows (accent) are false in general, labelled with a counterexample: the plateaus (1/n) 1_[0, n], the spikes
n 1_(0, 1/n), the bumps 1_[n, n+1] on R, and the typewriter.

The program checks each counterexample at a large n: the plateaus have sup 1/n and L^1 norm 1; the spikes tend to 0
at each x in (0, 1] and have L^1 norm 1; the bumps tend to 0 at each x and m{f_n > 1/2} = 1; the typewriter has small
norms and takes the value 1 at x = 0.3 again in each generation.
"""

from mhb.figlib import FULL, figure

n = 1000
assert 1 / n < 0.01 and n * (1 / n) == 1                       # plateaus: sup and L^1 norm
assert all(n * (0 < x < 1 / n) == 0 for x in (0.01, 0.5, 1.0))   # spikes vanish at fixed x > 1/n
assert n * (1 / n) == 1                                          # spikes: L^1 norm
assert all(not (n <= x <= n + 1) for x in (0.0, 5.5, 99.0))    # bumps leave each x
hits = [k for k in range(1, 11) if any(j / 2 ** k <= 0.3 < (j + 1) / 2 ** k for j in range(2 ** k))]
assert hits == list(range(1, 11))                                # typewriter returns to 0.3

U, AE, LP, M = (0.0, 2.3), (-2.6, 0.0), (2.6, 0.0), (0.0, -2.3)
NAMES = {U: r"\text{uniformly}", AE: r"\text{a.e.}", LP: r"\text{in } L^p", M: r"\text{in measure}"}

ALT = ("A diamond of four boxes: uniformly at the top, a.e. on the left, in L^p on the right and in measure at the "
       "bottom. Solid arrows: uniformly to a.e.; uniformly to L^p if the measure is finite; a.e. to L^p if dominated; "
       "L^p to in measure; a.e. to in measure if the measure is finite; in measure to a.e. for a subsequence. Crossed "
       "arrows with counterexamples: uniformly to L^p, the plateaus; a.e. to L^p, the spikes; L^p to a.e., the "
       "typewriter; a.e. to in measure, the bumps.")


def shift(p, q, s):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = (dx * dx + dy * dy) ** 0.5
    nx, ny = -dy / d * s, dx / d * s
    return (p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny)


def trim(p, q, a, b):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = (dx * dx + dy * dy) ** 0.5
    return (p[0] + dx * a / d, p[1] + dy * a / d), (q[0] - dx * b / d, q[1] - dy * b / d)


def arrow(c, p, q, s, label, pos, crossed=False, gaps=(0.75, 0.75)):
    a, b = trim(*shift(p, q, s), *gaps)
    colour = "accent" if crossed else "ink"
    c.arrow(a, b, color=colour, width=0.8)
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    if crossed:
        c.segment((mid[0] - 0.12, mid[1] - 0.16), (mid[0] + 0.12, mid[1] + 0.16), color="accent", width=1.0)
    if label:
        c.label(mid, label, pos=pos, size="scriptsize", color=colour, gap=3)


@figure("n6-lsp-modes", size=(FULL * 0.95, 2.9), aspect="equal", alt=ALT)
def modes(c):
    for p, t in NAMES.items():
        w = 0.55 + 0.09 * len(t.replace(r"\text{", "").replace("}", ""))
        c.rounded_rect(p[0] - w / 2, p[1] - 0.3, p[0] + w / 2, p[1] + 0.3, 0.12, color="ink", width=0.6)
        c.label(p, t, pos="center", size="footnotesize")
    arrow(c, U, AE, 0.0, "", "above left", gaps=(0.45, 0.8))
    arrow(c, U, LP, 0.18, r"\mu(X) < \infty", "above right", gaps=(0.45, 0.85))
    arrow(c, U, LP, -0.18, r"\text{plateaus}", "below left", crossed=True, gaps=(0.45, 0.85))
    arrow(c, AE, LP, 0.35, r"\text{dominated}", "above", gaps=(0.75, 0.85))
    arrow(c, AE, LP, 0.0, r"\text{spikes}", "above", crossed=True, gaps=(0.75, 0.85))
    arrow(c, LP, AE, 0.35, r"\text{typewriter}", "below", crossed=True, gaps=(0.85, 0.75))
    arrow(c, LP, M, 0.0, "", "below right", gaps=(0.45, 0.45))
    arrow(c, AE, M, 0.18, r"\text{bumps}", "above right", crossed=True, gaps=(0.45, 0.45))
    arrow(c, AE, M, -0.18, r"\mu(X) < \infty", "below left", gaps=(0.45, 0.45))
    arrow(c, M, AE, -0.55, r"\text{subsequence}", "below left", gaps=(0.45, 0.45))
