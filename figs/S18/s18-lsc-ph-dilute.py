"""S18, Chapter 11, fig:lsc-ph-dilute (03-lsc-ph.md).

Hydrochloric acid of 0.1 mol/L diluted k times by a factor 10. With the ions of water, [H+] = c/2 + sqrt(c^2/4 + 10^-14)
for the concentration c = 0.1 * 10^-k of the acid. The pH is 1 + k up to k = 5, then it stays under 7. Dotted: the
line 1 + k.
"""
import math

from mhb.figlib import FULL, figure


def ph(k):
    c = 0.1 * 10 ** -k
    return -math.log10(c / 2 + math.sqrt(c * c / 4 + 1e-14))


PH = [ph(k) for k in range(10)]
assert all(abs(PH[k] - (1 + k)) < 0.01 for k in range(6))
assert abs(PH[6] - 6.79) < 0.01 and all(p < 7 for p in PH) and PH[9] > 6.999


@figure("s18-lsc-ph-dilute", size=(FULL, 1.5), aspect="auto", alt="Points of pH against the number k of tenfold dilutions, from 0 to 9. The points rise in equal steps 1, 2, 3, 4, 5, 6 along a dotted line, then bend and stay under the dashed line pH = 7: 6.79, 6.98, 7.00 and 7.00.")
def fig(c):
    c.axes(0, 9, 0, 10, xlabel="k", ylabel="\\mathrm{pH}", xticks=range(10), yticks=[2, 4, 6, 7, 8, 10], over=0.4)
    c.segment((0, 1), (9, 10), color="muted", dash="dotted", width=0.6)
    c.segment((0, 7), (9, 7), color="muted", dash="dashed", width=0.6)
    for k, p in enumerate(PH):
        c.point((k, p), color="accent")
    c.label((6, PH[6]), f"{PH[6]:.2f}", pos="below right", size="scriptsize")
    c.view(-0.8, 10, -1.0, 10.8)
