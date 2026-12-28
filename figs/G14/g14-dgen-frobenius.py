"""G14, Chapter 11, fig:dgen-frobenius. The twist and the relative Frobenius morphism."""

from mhb.figlib import FULL, figure

DX, TOP, LOW, FUN = 3.4, 1.5, 0.0, 2.45
# W^* sends y to y', and F^* sends y' to y^p. A monomial a*z^m is the pair (power of a, power of z).
P = 3
twist = {(1, 1): (P, 1)}                  # (a z)' = a^p z'
frobenius = {(P, 1): (P, P)}              # F^* is linear over k and sends z' to z^p
assert frobenius[twist[(1, 1)]] == (P, P)  # the composite is the p-th power

ALT = ("Three schemes in a row: X, then X', then X again. The arrow F goes from X to X' and the arrow W from X' to X. Below X' and "
       "below the right X stands Spec k. The arrow between these two has the label c to c^p, and vertical arrows complete "
       "the square. A slanted arrow goes from the left X to Spec k below X'. Above, functions go from right to left: y to y' to y^p.")


@figure("g14-dgen-frobenius", size=(FULL, 2.3), alt=ALT)
def frobenius_square(c):
    for x, s, f in ((0, "X", "y^p"), (DX, "X'", "y'"), (2 * DX, "X", "y")):
        c.label((x, TOP), s, pos="center")
        c.label((x, FUN), f, pos="center", size="small", color="muted")
    for x in (DX, 2 * DX):
        c.label((x, LOW), r"\operatorname{Spec} k", pos="center")
        c.arrow((x, TOP - 0.28), (x, LOW + 0.28), color="ink", width=0.9)
    c.arrow((0.35, TOP), (DX - 0.38, TOP), color="series1", width=1.3)
    c.label((DX / 2, TOP + 0.03), "F", pos="above", size="small", color="series1")
    c.arrow((DX + 0.38, TOP), (2 * DX - 0.35, TOP), color="ink", width=0.9)
    c.label((1.5 * DX, TOP + 0.03), "W", pos="above", size="small")
    c.arrow((DX + 0.62, LOW), (2 * DX - 0.62, LOW), color="ink", width=0.9)
    c.label((1.5 * DX, LOW - 0.03), r"c \mapsto c^p", pos="below", size="footnotesize")
    c.arrow((0.28, TOP - 0.24), (DX - 0.7, LOW + 0.2), color="ink", width=0.9)
    for a, s in ((0, r"F^\ast"), (DX, r"W^\ast")):
        c.arrow((a + DX - 0.35, FUN), (a + 0.4, FUN), color="muted", width=0.8, dash="dashed")
        c.label((a + DX / 2, FUN + 0.03), s, pos="above", size="footnotesize", color="muted")
