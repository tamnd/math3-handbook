"""C1, Chapter 11, fig:lmm-bdf-roots. For the backward differentiation formulas BDF1 to BDF8, the largest modulus
of a root of rho other than the root 1, against the number of steps k. The program computes the coefficients
exactly, finds the roots, and checks that the largest modulus is below 1 for k <= 6 (0.863 for k = 6) and above 1
for k = 7 and 8."""

from _lmm import bdf, roots
from mhb.figlib import WIDE, figure

KS = list(range(1, 9))
MAXR = []
for k in KS:
    r = [z for z in roots(bdf(k)) if abs(z - 1) > 1e-9]
    MAXR.append(max((abs(z) for z in r), default=0.0))
assert all(m < 1 for m in MAXR[:6]) and all(m > 1 for m in MAXR[6:]), MAXR
assert abs(MAXR[5] - 0.8634) < 1e-3, MAXR[5]

ALT = ("A plot of the largest modulus of the other roots of rho against k from 1 to 8. The dots rise: 0 for BDF1, "
       "0.33, 0.43, 0.56, 0.71, 0.86 for BDF2 to BDF6, then 1.02 for BDF7 and above that for BDF8. A dashed line at "
       "height 1 marks the unit circle; the dots of k = 7 and 8 lie above it and are drawn in the accent colour.")


@figure("c1-lmm-bdf-roots", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 8.6, 0, 1.3, xlabel="k", ylabel="\\max \\lvert \\zeta \\rvert", xticks=KS, yticks=[0.5, 1],
           origin=(0, 0), zero="", over=0.05)
    c.segment((0, 1), (8.6, 1), color="muted", width=0.6, dash="dashed")
    for k, m in zip(KS, MAXR):
        c.point((k, m), r=1.6, color="accent" if m > 1 else "ink")
    c.label((KS[-1], MAXR[-1]), f"{MAXR[-1]:.2f}", pos="above", size="footnotesize", color="accent", gap=3)
