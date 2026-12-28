"""G14, Chapter 1, fig:shfc-leray. The page E_2 of the spectral sequence of Leray: the low corner, and one nonzero row.

The program checks the degrees of the differential, and that on the right each differential meets a zero.
"""

from mhb.figlib import FULL, figure


def target(p, q, r=2):
    return (p + r, q - r + 1)


assert target(0, 1) == (2, 0)
ROW = {(p, 0) for p in range(5)}
assert all(not ((p, q) in ROW and target(p, q, r) in ROW) for p in range(5) for q in range(4) for r in range(2, 5))

ALT = ("Left: two rows of three groups. The lower row has H^p of Y with values in the direct image of F, for p = 0, 1, "
       "2, and the upper row H^p of Y with values in the first higher direct image. A colored arrow d_2 goes from the "
       "upper left group to the lower right group. Right: a grid with dots in the row q = 0 and zeros in the rows "
       "q = 1 and q = 2, and gray arrows from the zeros of the row q = 1 to dots two places to the right.")
DX, DY = 2.45, 1.75


@figure("g14-shfc-leray", size=(FULL, 1.75), alt=ALT)
def leray(c):
    for p in range(3):
        for q in range(2):
            sheaf = r"f_\ast\mathcal{F}" if q == 0 else r"R^1f_\ast\mathcal{F}"
            on = (p, q) in ((0, 1), (2, 0))
            c.label((p * DX, q * DY), f"H^{p}(Y, {sheaf})", pos="center", size="scriptsize", color="ink" if on else "muted")
    a, b = (0.55, DY - 0.28), (2 * DX - 0.6, 0.28)
    c.arrow(a, b, color="accent", width=1.3)
    c.label(((a[0] + b[0]) / 2 + 0.15, (a[1] + b[1]) / 2 + 0.05), "d_2", pos="above right", color="accent")
    x0, u, v = 8.1, 1.05, 0.95
    for p in range(5):
        c.label((x0 + p * u, -0.35), str(p), pos="below", size="scriptsize", color="muted")
        for q in range(3):
            z = (x0 + p * u, q * v)
            if (p, q) in ROW:
                c.point(z, color="accent", r=2.6)
            else:
                c.label(z, "0", pos="center", size="footnotesize")
        r, s = target(p, 1)
        if r < 5:
            c.arrow((x0 + p * u + 0.25, v - 0.13), (x0 + r * u - 0.22, 0.12), color="muted", width=0.7)
    for q in range(3):
        c.label((x0 - 0.45, q * v), f"q = {q}", pos="left", size="scriptsize", color="muted")
    c.label((x0 + 4.7 * u, -0.35), "p", pos="below", size="scriptsize", color="muted")
