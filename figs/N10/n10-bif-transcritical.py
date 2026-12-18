"""N10, Chapter 5, fig:bif-transcritical. The transcritical bifurcation of x' = mu x - x^2.

The equilibria are x = 0, with eigenvalue mu, and x = mu, with eigenvalue -mu (prop:bif-transcritical). The program
draws the two lines, solid where they attract and dashed where they repel, and at a few values of mu the direction
of the flow on the phase line, which it reads off from the sign of mu x - x^2 at the midpoints between and beyond
the equilibria.
"""

from mhb.figlib import figure, style

M = 1.0


def f(x, mu):
    return mu * x - x * x


# the eigenvalue f_x = mu - 2x at the two equilibria
for mu in (-0.6, -0.2, 0.2, 0.6):
    assert abs((mu - 2 * 0) - mu) < 1e-15 and abs((mu - 2 * mu) + mu) < 1e-15
    assert f(0, mu) == 0 and abs(f(mu, mu)) < 1e-15

COLS = (-0.75, -0.4, 0.4, 0.75)


def arrows(mu):
    """Arrows on the phase line at mu: (start, end) pairs, pointing the way the flow goes."""
    lo, hi = sorted((0.0, mu))
    out = []
    for a, b in ((-M, lo), (lo, hi), (hi, M)):
        m = (a + b) / 2
        s = 1 if f(m, mu) > 0 else -1
        h = min(0.12, (b - a) / 3)
        out.append(((mu, m - s * h), (mu, m + s * h)))
    return out


# the flow goes away from the lower equilibrium, which repels, and towards the upper one, which attracts
for mu in COLS:
    rep, att = min(0.0, mu), max(0.0, mu)
    below, middle, above = arrows(mu)
    assert below[1][1] < below[0][1] < rep      # below both: away from the repelling one
    for p, q in (middle, above):                # next to the attracting one: towards it
        assert abs(q[1] - att) < abs(p[1] - att)

ALT = ("Two lines in the plane of the parameter mu (across) and x (up): the horizontal axis and the diagonal x = mu, "
       "crossing at the origin. Left of the origin the axis is solid and the diagonal dashed; right of it the "
       "diagonal is solid and the axis dashed. Short vertical arrows at four values of mu point towards the solid "
       "line and away from the dashed one.")


@figure("n10-bif-transcritical", size=(3.3, 2.5), aspect="auto", alt=ALT)
def transcritical(c):
    c.view(-M - 0.05, M + 0.2, -M - 0.05, M + 0.2)
    c.axes(-M, M, -M, M, xlabel=r"\mu", ylabel="x", xticks=(), yticks=(), zero="", over=0.1)
    c.path([(-M, 0), (0, 0)], color="accent", width=style.CURVE)
    c.path([(0, 0), (M, 0)], color="ink", width=style.VECTOR, dash="dashed")
    c.path([(0, 0), (M, M)], color="accent", width=style.CURVE)
    c.path([(-M, -M), (0, 0)], color="ink", width=style.VECTOR, dash="dashed")
    for mu in COLS:
        for p, q in arrows(mu):
            c.arrow(p, q, color="muted", width=style.CONSTR)
    c.point((0, 0), r=1.6, hollow=True)
