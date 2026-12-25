"""F9, Chapter 8, fig:east-silver. Two almost disjoint functions below the staircase of the cardinals kappa_alpha."""

from mhb.figlib import FULL, figure, tint

N = 20                                              # sample places alpha below theta
KAPPA = [0.6 + 0.16 * a for a in range(N)]
F = [0.25, 0.5, 0.3, 0.75, 0.55, 1.1, 0.8, 1.35, 0.7, 1.6, 1.9, 1.5, 0.95, 2.3, 1.8, 2.6, 0.6, 2.2, 2.9, 1.0]
G = [0.45, 0.5, 0.65, 0.75, 0.9, 1.1, 0.4, 0.95, 1.3, 1.6, 0.8, 2.0, 1.55, 1.2, 2.45, 1.4, 1.85, 2.75, 1.15, 2.1]
S = [8, 12, 16, 19]                                 # places of the stationary set
BETA = 4
EQUAL = [a for a in range(N) if F[a] == G[a]]
CUT = max(EQUAL) + 1
assert all(F[a] < KAPPA[a] and G[a] < KAPPA[a] for a in range(N))
assert EQUAL == [1, 3, 5, 9] and CUT == 10
assert all(F[a] < KAPPA[BETA] and BETA < a for a in S) and any(F[a] > KAPPA[BETA] for a in range(CUT, N))

ALT = ("Twenty steps of a grey staircase that goes up to the right. Its height at the place alpha is kappa_alpha. Black "
       "dots for a function f and rings for a function g are below the stairs. At four places on the left, the second, "
       "the fourth, the sixth and the tenth, the dot is in the ring. A dashed vertical line stands after the last of "
       "them, and to the right of it f and g differ at each place. A horizontal dotted line has the height kappa_beta. At "
       "four marked places of the set T, under the axis, the dot of f is below this line.")
DX = 0.42


@figure("f9-east-silver", size=(FULL * 0.9, 2.5), alt=ALT)
def silver(c):
    for a in range(N):
        c.polygon([(a * DX, 0), ((a + 1) * DX, 0), ((a + 1) * DX, KAPPA[a]), (a * DX, KAPPA[a])], color="light", width=0.4,
                  fill=tint("muted", 0.85))
    c.arrow((0, 0), (N * DX + 0.45, 0), width=0.6)
    c.label((N * DX + 0.45, 0), r"\theta", pos="right", size="footnotesize", gap=3)
    c.label((15 * DX, KAPPA[15]), r"\kappa_\alpha", pos="above left", size="footnotesize", gap=3)
    c.segment((0, KAPPA[BETA]), (N * DX, KAPPA[BETA]), color="accent", width=0.9, dash="dotted")
    c.label((0, KAPPA[BETA]), r"\kappa_\beta", pos="left", size="footnotesize", gap=3, color="accent")
    c.segment((CUT * DX, 0), (CUT * DX, 3.5), color="ink", width=0.8, dash="dashed")
    c.text((CUT * DX, 3.4), r"no more $f(\alpha) = g(\alpha)$", pos="left", size="footnotesize", gap=4)
    for a in range(N):
        x = (a + 0.5) * DX
        c.point((x, G[a]), r=2.7, hollow=True, color="muted")
        c.point((x, F[a]), r=1.5, color="accent" if a in S else "ink")
    for a in S:
        x = (a + 0.5) * DX
        c.segment((x - 0.16, -0.12), (x + 0.16, -0.12), color="accent", width=2.0)
    c.label((S[0] * DX, -0.12), "T", pos="left", size="footnotesize", gap=3, color="accent")
