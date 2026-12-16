"""S22, Chapter 8, fig:sdi-simulate (02-sdi-simulation.md).

1000 simulated samples from a population with the proportion p = 0.4: (a) samples of size 25, (b) samples of size
100. The histogram of the 1000 sample proportions, in intervals of width 0.04 from 0.04 m - 0.02 to 0.04 m + 0.02.
"""
import math
from collections import Counter

from mhb.figlib import FULL, figure
from s22_infer_draw import bars, mean_sd, successes

P, REPS = 0.4, 1000
SAMPLES = {25: [k / 25 for k in successes(25, 25, P, REPS)], 100: [k / 100 for k in successes(100, 100, P, REPS)]}
M25, S25 = mean_sd(SAMPLES[25])
M100, S100 = mean_sd(SAMPLES[100])
assert round(M25, 3) == 0.396 and round(S25, 3) == 0.095
assert round(M100, 3) == 0.400 and round(S100, 3) == 0.049


def binned(xs):
    """Counts in the intervals [0.04 m - 0.02, 0.04 m + 0.02), by the whole number m: the sample proportion k / n is
    in the interval of m when 4 m - 2 <= 100 k / n < 4 m + 2."""
    return Counter(math.floor((round(100 * x) + 2) / 4) for x in xs)


@figure("s22-sdi-simulate", size=(FULL, 2.0), panels=2, share=True, aspect="auto", alt="Two histograms of 1000 sample proportions each, on the same scale from 0 to 0.8. (a) For samples of size 25 the bars spread from about 0.1 to 0.7, with the highest bar near 0.4 of about 180 samples. (b) For samples of size 100 the bars spread from about 0.25 to 0.55 and rise to about 300 samples near 0.4; the histogram is about half as wide.")
def simulate(a, b):
    for c, n in ((a, 25), (b, 100)):
        cnt = binned(SAMPLES[n])
        assert sum(cnt.values()) == REPS
        c.axes(0, 0.8, 0, 330, xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[100, 200, 300], xlabel=r"\hat{p}",
               ylabel="", zero="0")
        bars(c, [(j * 0.04, v) for j, v in cnt.items()], 0.04)
        c.caption = f"$n = {n}$"
