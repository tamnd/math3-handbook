"""D6, Chapter 4, fig:schf-involution. The sign-reversing exchange in the proof of the alternant Pieri rule.

For mu = (2, 1, 0) and beta = (0, 0, 3) the program computes gamma = mu + delta + beta, finds the greatest bad
index, exchanges gamma_i and gamma_(i+1), and checks that this gives beta' = (0, 1, 2) with gamma' = (4, 3, 2), that
the same index is the greatest bad index of beta', and that the exchange applied to beta' gives beta back.
"""

from mhb.figlib import FULL, figure, style, tint

MU = (2, 1, 0)
N = len(MU)
DELTA = tuple(N - 1 - i for i in range(N))


def gamma(beta):
    return tuple(m + d + b for m, d, b in zip(MU, DELTA, beta))


def bad(beta):
    g = gamma(beta)
    return [i for i in range(N - 1) if g[i + 1] >= MU[i] + N - 1 - i]


def flip(beta):
    i = max(bad(beta))
    g = list(gamma(beta))
    g[i], g[i + 1] = g[i + 1], g[i]
    return tuple(x - m - d for x, m, d in zip(g, MU, DELTA))


BETA = (0, 0, 3)
BETA2 = flip(BETA)
assert gamma(BETA) == (4, 2, 3) and BETA2 == (0, 1, 2) and gamma(BETA2) == (4, 3, 2)
assert max(bad(BETA)) == max(bad(BETA2)) == 1 and flip(BETA2) == BETA
assert all(MU[2] + b[2] > MU[1] for b in (BETA, BETA2))

B = 0.3
SHIFT = 3 * B + 1.3

ALT = ("Two pictures of three rows of cells, joined by a double arrow. Left: row 1 has 2 white cells, row 2 has 1 "
       "white cell, row 3 has 3 shaded cells; below it beta = (0, 0, 3) and gamma = (4, 2, 3). Right: row 1 has 2 "
       "white cells, row 2 has 1 white and 1 shaded cell, row 3 has 2 shaded cells; below it beta' = (0, 1, 2) and "
       "gamma' = (4, 3, 2). In both pictures a dashed vertical line at the end of row 2 of mu runs through rows 2 "
       "and 3, and row 3 reaches past it.")


@figure("d6-schf-involution", size=(FULL, 1.75), alt=ALT)
def involution(c):
    for beta, x0, names in ((BETA, 0.0, (r"\beta", r"\gamma")), (BETA2, SHIFT, (r"\beta'", r"\gamma'"))):
        for r in range(N):
            for j in range(MU[r] + beta[r]):
                x, y = x0 + j * B, -r * B
                c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6,
                          fill=tint("accent", 0.6) if j >= MU[r] else None)
        xd = x0 + MU[1] * B
        c.segment((xd, -B), (xd, -3 * B - 0.12), color="accent", width=style.VECTOR, dash="dashed")
        g = gamma(beta)
        c.label((x0 + 1.5 * B, -3 * B - 0.32), names[0] + " = (" + ", ".join(map(str, beta)) + ")", pos="center",
                size="small")
        c.label((x0 + 1.5 * B, -3 * B - 0.62), names[1] + " = (" + ", ".join(map(str, g)) + ")", pos="center",
                size="small")
    c.arrow((3 * B + 0.2, -1.5 * B), (SHIFT - 0.2, -1.5 * B), both=True, width=style.VECTOR)
