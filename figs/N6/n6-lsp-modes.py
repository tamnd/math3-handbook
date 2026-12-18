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

U, AE, LP, M = (0.0, 2.2), (-3.3, 0.0), (3.3, 0.0), (0.0, -2.2)
NAMES = {U: r"\text{uniformly}", AE: r"\text{a.e.}", LP: r"\text{in } L^p", M: r"\text{in measure}"}
HALF = {U: (0.62, 0.32), AE: (0.42, 0.32), LP: (0.48, 0.32), M: (0.72, 0.32)}
PAD = 0.07

ALT = ("A diamond of four boxes: uniformly at the top, a.e. on the left, in L^p on the right and in measure at the "
       "bottom. Solid arrows: uniformly to a.e.; uniformly to L^p if the measure is finite; a.e. to L^p if dominated; "
       "L^p to in measure; a.e. to in measure if the measure is finite; in measure to a.e. for a subsequence. Crossed "
       "arrows with counterexamples: uniformly to L^p, the plateaus; a.e. to L^p, the spikes; L^p to a.e., the "
       "typewriter; a.e. to in measure, the bumps.")


def leave(c, h, a, d):
    """The largest t with a + t d inside the box of centre c and half sizes h (a lies inside it)."""
    ts = []
    for k in range(2):
        if d[k] > 0:
            ts.append((c[k] + h[k] - a[k]) / d[k])
        elif d[k] < 0:
            ts.append((c[k] - h[k] - a[k]) / d[k])
    return min(ts)


def arrow(c, p, q, s, label="", t=0.5, crossed=False, tc=None):
    """An arrow from box p to box q, moved s to the left of the line pq, with its label on it at the fraction t."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = (dx * dx + dy * dy) ** 0.5
    nx, ny = -dy / n * s, dx / n * s
    a, b = (p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny)
    for z, ctr in ((a, p), (b, q)):
        assert abs(z[0] - ctr[0]) < HALF[ctr][0] and abs(z[1] - ctr[1]) < HALF[ctr][1]
    d = (b[0] - a[0], b[1] - a[1])
    L = (d[0] ** 2 + d[1] ** 2) ** 0.5
    t0 = leave(p, HALF[p], a, d) + PAD / L
    t1 = 1 - leave(q, HALF[q], b, (-d[0], -d[1])) - PAD / L

    def at(u):
        return (a[0] + u * d[0], a[1] + u * d[1])

    colour = "accent" if crossed else "ink"
    c.arrow(at(t0), at(t1), color=colour, width=0.8)
    if crossed:
        m = at(t0 + (tc if tc is not None else t) * (t1 - t0))
        ux, uy = d[0] / L, d[1] / L
        vx, vy = 0.5 * ux - 0.87 * uy, 0.87 * ux + 0.5 * uy      # the direction turned by 60 degrees
        c.segment((m[0] - 0.13 * vx, m[1] - 0.13 * vy), (m[0] + 0.13 * vx, m[1] + 0.13 * vy), color="accent",
                  width=1.0)
    if label:
        c.label(at(t0 + t * (t1 - t0)), label, pos="center", size="scriptsize", color=colour, halo=True)


@figure("n6-lsp-modes", size=(FULL * 0.95, 3.2), aspect="equal", alt=ALT)
def modes(c):
    for p, t in NAMES.items():
        w, h = HALF[p]
        c.rounded_rect(p[0] - w, p[1] - h, p[0] + w, p[1] + h, 0.12, color="ink", width=0.6)
        c.label(p, t, pos="center", size="footnotesize")
    arrow(c, U, AE, 0.0)
    arrow(c, U, LP, 0.36, r"\text{plateaus}", t=0.68, crossed=True, tc=0.3)
    arrow(c, U, LP, 0.0, r"\mu(X) < \infty", t=0.32)
    arrow(c, AE, LP, 0.22, r"\text{dominated}", t=0.5)
    arrow(c, AE, LP, 0.0, r"\text{spikes}", t=0.25, crossed=True, tc=0.6)
    arrow(c, LP, AE, 0.22, r"\text{typewriter}", t=0.25, crossed=True, tc=0.6)
    arrow(c, LP, M, 0.0)
    arrow(c, AE, M, 0.36, r"\text{bumps}", t=0.68, crossed=True, tc=0.3)
    arrow(c, AE, M, 0.0, r"\mu(X) < \infty", t=0.32)
    arrow(c, M, AE, 0.36, r"\text{subsequence}", t=0.32)
