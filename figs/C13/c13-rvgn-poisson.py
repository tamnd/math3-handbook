"""C13, Chapter 2, fig:rvgn-poisson. A Poisson process of rate rho = 2 on [0, T] = [0, 3], from SplitMix64 with the
seed 92, mirroring PoissonGaps and PoissonUniform of examples/C13/rng/shuffle.go (an exponential value is
-log(1 - U) with the uniform double U). (a) The counting path N_t of the points from exponential gaps of mean 1/2.
(b) The same generator then runs the uniform sampler 10^4 times: a Poisson(6) count by exponential gaps of mean 1
below 6, then that many points 3 U; bars give the share of each count, dots the Poisson(6) probabilities.
Checked: the five points 0.4768, 1.7670, 2.0207, 2.5517, 2.9365 of Example ex:rvgn-poisson-points; the mean count
lies within 4.5 standard errors (sqrt(6/10^4)) of 6; every point of the uniform sampler lies in [0, 3]."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

import math  # noqa: E402

MASK = (1 << 64) - 1
RHO, T, RUNS = 2.0, 3.0, 10 ** 4


class SplitMix64:
    def __init__(self, seed):
        self.s = seed & MASK

    def uniform(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        return ((z ^ (z >> 31)) >> 11) * 2.0 ** -53

    def exponential(self):
        return -math.log(1 - self.uniform())


G = SplitMix64(92)
PTS = []
t = G.exponential() / RHO
while t <= T:
    PTS.append(t)
    t += G.exponential() / RHO
assert [round(p, 4) for p in PTS] == [0.4768, 1.7670, 2.0207, 2.5517, 2.9365]

COUNTS = []
for _ in range(RUNS):
    n, s = 0, G.exponential()
    while s <= RHO * T:
        n += 1
        s += G.exponential()
    xs = sorted(T * G.uniform() for _ in range(n))
    assert all(0 <= x <= T for x in xs)
    COUNTS.append(n)
MEAN = sum(COUNTS) / RUNS
assert abs(MEAN - 6) < 4.5 * math.sqrt(6 / RUNS)
KMAX = 15
SHARE = [COUNTS.count(k) / RUNS for k in range(KMAX + 1)]
PMF = [math.exp(-6) * 6 ** k / math.factorial(k) for k in range(KMAX + 1)]
assert max(abs(a - b) for a, b in zip(SHARE, PMF)) < 0.02

ALT = ("Two panels. Left: a staircase that starts at 0 and climbs by one at each of the times 0.48, 1.77, "
       "2.02, 2.55 and 2.94, ending at 5 at time 3; the times are marked on the axis. Right: bars for the counts "
       "0 to 15 with the highest bars at 5 and 6, and dots for the Poisson probabilities on top of the bars.")


Y = 50.0  # vertical scale of panel (b): one unit of probability is 50 units of drawing


@figure("c13-rvgn-poisson", size=(4.8, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def draw(a, b):
    a.axes(0, T, 0, 5.5, xlabel="t", ylabel="N_t", xticks=[0, 1, 2, 3], yticks=[1, 2, 3, 4, 5], over=0.15)
    times = [0.0] + PTS + [T]
    for j in range(len(times) - 1):
        a.segment((times[j], j), (times[j + 1], j), color="series1", width=style.CURVE)
        if j > 0:
            a.point((times[j], j), color="series1", r=1.4)
            a.point((times[j], j - 1), color="series1", r=1.4, hollow=True)
    for p in PTS:
        a.tick((p, 0), (0, 1), length=4.0, color="series2")
    b.axes(-0.5, KMAX + 0.5, 0, 10, xlabel="k", ylabel="", xticks=[0, 5, 10, 15], yticks=[5, 10],
           yticklabels=["0.1", "0.2"], over=0.4,
           origin=(-0.5, 0), zero="")
    for k, h in enumerate(SHARE):
        box = [(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, Y * h), (k - 0.35, Y * h)]
        b.region(box, color="series1", k=0.55)
        b.polygon(box, color="ink", width=0.3)
    for k, p in enumerate(PMF):
        b.point((k, Y * p), color="series2", r=1.4)
