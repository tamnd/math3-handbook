"""G6, Chapter 10, fig:fuch-x011. A fundamental domain of Gamma_0(11): F and the sets S T^k(F) for -5 <= k <= 5.

The program checks that the second rows of the 12 matrices are the 12 points of the projective line over F_11, so that the matrices
represent the cosets.
"""

from mhb.figlib import FULL, figure

from fuchkit import ONE, S, T, image, mul, power, xy

M = [mul(S, power(T, k)) for k in range(-5, 6)]


def point(m):
    c, d = m[2] % 11, m[3] % 11
    u = pow(c or d, -1, 11)
    return (c * u % 11, d * u % 11)


assert len({point(m) for m in M + [ONE]}) == 12

ALT = ("The upper half-plane over the real line. The region F above the unit circle is dark. Below it hang eleven lighter regions "
       "that all have a cusp at 0, one in the middle and five on each side, thinner and thinner towards the real line.")


@figure("g6-fuch-x011", size=(FULL * 0.95, 3.0), alt=ALT)
def plot(c):
    c.view(-1.05, 1.05, -0.14, 1.5)
    f = image(ONE, 1.6, 16)
    c.region(xy(f), color="accent", k=0.5)
    for m in M:
        c.region(xy(image(m, 400, 110)), color="accent", k=0.82)
    for m in M:
        c.path(xy(image(m, 400, 110)), color="ink", width=0.55, closed=True)
    c.path(xy(f), color="ink", width=1.1)
    c.segment((-1.05, 0), (1.05, 0), color="ink", width=1.0)
    for x, s in ((-1, "-1"), (-0.5, r"-\frac{1}{2}"), (0, "0"), (0.5, r"\frac{1}{2}"), (1, "1")):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), s, pos="below", size="footnotesize", gap=4)
    c.label((0, 1.25), "F", pos="center")
    c.label((0, 0.75), "S(F)", pos="center", size="footnotesize")
    c.label((-0.4, 0.53), "ST(F)", pos="center", size="scriptsize")
    c.label((0.385, 0.53), "ST^{-1}(F)", pos="center", size="scriptsize")
