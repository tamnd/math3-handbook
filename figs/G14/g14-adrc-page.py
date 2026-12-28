"""G14, Chapter 10, fig:adrc-page. The first page of the Hodge-to-de Rham spectral sequence of a proper surface."""

from mhb.figlib import FULL, figure

DX, DY = 2.9, 1.35
A = 0.86                              # half the width of the place for one term
TERMS = [(p, q) for p in range(3) for q in range(3)]


def arrows(r):
    """All d_r : (p, q) -> (p + r, q - r + 1) between terms of the page."""
    return [((p, q), (p + r, q - r + 1)) for p, q in TERMS if (p + r, q - r + 1) in TERMS]


assert [len(arrows(r)) for r in (1, 2, 3, 4)] == [6, 2, 0, 0]
assert all(sum(b) == sum(a) + 1 for r in (1, 2) for a, b in arrows(r))

ALT = ("Nine groups H^q(Omega^p) in a square, with p from 0 to 2 to the right and q from 0 to 2 upwards. Six arrows d_1 go one "
       "step to the right. Two dashed arrows d_2 go from p = 0, q = 1 to p = 2, q = 0 and from p = 0, q = 2 to p = 2, "
       "q = 1. Dotted diagonals carry the numbers n = 0 to 4 for the groups H^n.")


@figure("g14-adrc-page", size=(FULL, 2.6), alt=ALT)
def page(c):
    for p, q in TERMS:
        x, y = p * DX, q * DY
        c.label((x, y), rf"H^{q}(\Omega^{p})", pos="center", size="small")
        if p < 2 and q > 0:
            c.segment((x + 0.38 * DX, y - 0.38 * DY), (x + 0.62 * DX, y - 0.62 * DY), color="muted", width=0.7, dash="dotted")
    for (p, q), (s, t) in arrows(1):
        c.arrow((p * DX + A, q * DY), (s * DX - A, t * DY), color="series1", width=1.0)
        c.label(((p + s) / 2 * DX, q * DY + 0.02), "d_1", pos="above", size="footnotesize", color="series1")
    for (p, q), (s, t) in arrows(2):
        a = (p * DX + 0.6, q * DY - 0.3)
        b = (s * DX - 0.75, t * DY + 0.3)
        c.arrow(a, b, color="series2", width=1.0, dash="dashed")
        m = (DX * (p + 0.62 * (s - p)), DY * (q + 0.62 * (t - q)))
        c.label((m[0], m[1] + 0.03), "d_2", pos="above right", size="footnotesize", color="series2")
    for n in range(5):
        p, q = (n, 0) if n <= 2 else (2, n - 2)
        x, y = p * DX, q * DY
        c.segment((x + 0.24 * DX, y - 0.24 * DY), (x + 0.4 * DX, y - 0.4 * DY), color="muted", width=0.7, dash="dotted")
        c.label((x + 0.4 * DX, y - 0.4 * DY), f"n = {n}", pos="below right", size="footnotesize", color="muted")
