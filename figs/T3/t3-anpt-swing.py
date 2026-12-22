import cmath
from math import log, log10, sqrt

from _anpt import primes
from mhb.figlib import FULL, figure

TAU, N = 5.0, 10 ** 4


def wave(x):
    """A(x)/x for the function A(x) = x - 2 Re x^(1 + i tau)/(1 + i tau)."""
    return 1 - 2 * (cmath.exp(1j * TAU * log(x)) / (1 + 1j * TAU)).real


H = 2 / sqrt(1 + TAU ** 2)
assert abs(H - 0.3922) < 1e-4
W = [(4 * k / 800, wave(10 ** (4 * k / 800))) for k in range(801)]
assert abs(max(v for _, v in W) - 1 - H) < 1e-3 and abs(min(v for _, v in W) - 1 + H) < 1e-3
late = [v for x, v in W if x > 3]
assert max(late) - min(late) > 1.99 * H           # the swing is as large at the end
jumps = {}
for p in primes(N):
    q = p
    while q <= N:
        jumps[q] = log(p)
        q *= p
psi, PSI = 0.0, []
for n in range(1, N + 1):
    if n in jumps:
        PSI.append((log10(n), psi / n))
        psi += jumps[n]
        PSI.append((log10(n), psi / n))
PSI.append((4, psi / N))
assert abs(psi - 10013.3967) < 1e-3
assert max(abs(v - 1) for x, v in PSI if x > 3) < 0.03
SHOWN = [p for i, p in enumerate(PSI) if p[0] < 2.6 or i % 11 == 0 or i == len(PSI) - 1]
ALT = ("Two curves against x on a logarithmic axis from 1 to ten thousand. The accent curve is a wave around the height "
       "1 between 0.61 and 1.39, and its swing is as large at the right end as at the left. The thin curve is psi of x "
       "over x. It is rough at first and then stays close to 1.")


@figure("t3-anpt-swing", size=(FULL * 0.9, 2.3), aspect="auto", alt=ALT)
def swing(c):
    c.axes(0, 4, 0, 1.5, xlabel="x", ylabel="", xticks=range(5), over=0.1, zero="",
           xticklabels=["1", "10", "10^2", "10^3", "10^4"], yticks=[0.5, 1, 1.5])
    c.segment((0, 1), (4, 1), color="muted", width=0.6)
    c.curve(W, width=1.2)
    c.curve(SHOWN, color="ink", width=0.5)
    c.label((1.02, 0.45), r"\psi(x)/x", pos="right", size="footnotesize")
    c.label((3.05, 1.37), r"A(x)/x", pos="above", size="footnotesize")
