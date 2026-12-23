"""P8, Chapter 10, fig:chn-modulus. The modulus of continuity of one path of Brownian motion.

The path has 2^17 steps and a fixed seed. For the window d = 2^(-j) the largest |B_s - B_t| with |s - t| <= d is the
largest range of the path in a window, and the program finds it from the maxima and minima over windows of doubled
length. It checks this for short windows by all pairs, and that the ratio to sqrt(2 d log(1/d)) is between 0.8 and 1.3.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

LEVEL = 17
STEPS = 2**LEVEL
rng = np.random.default_rng(24)
PATH = np.concatenate([[0.0], np.cumsum(rng.standard_normal(STEPS)) / math.sqrt(STEPS)])

high, low, found = PATH, PATH, {}
for i in range(LEVEL):
    w = 2**i  # high[k] is the maximum over the w points from k on, and a window of length w/STEPS has w + 1 points
    found[i] = float((np.maximum(high[:-1], high[1:]) - np.minimum(low[:-1], low[1:])).max())
    high, low = np.maximum(high[:-w], high[w:]), np.minimum(low[:-w], low[w:])
for i in (0, 1, 2, 3):
    assert math.isclose(found[i], max(float(np.abs(PATH[g:] - PATH[:-g]).max()) for g in range(1, 2**i + 1)))
DOTS = [(2.0 ** (i - LEVEL), found[i]) for i in range(4, LEVEL)]
RATIO = [m / math.sqrt(2 * d * math.log(1 / d)) for d, m in DOTS]
assert 0.8 < min(RATIO) and max(RATIO) < 1.3
assert all(m > math.sqrt(d) for d, m in DOTS)

ALT = ("(a) A rough path. (b) Dots on two logarithmic axes rise with a slope of about one half. They follow the solid "
       "curve and are well above the dashed line for small delta.")


@figure("p8-chn-modulus", size=(0.95 * FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def modulus(a, b):
    lo, hi = float(PATH.min()), float(PATH.max())
    a.axes(0, 1, min(lo, 0) - 0.05, hi + 0.1, xlabel="t", ylabel="B_t", xticks=[1], yticks=[],
           origin=(0, min(lo, 0) - 0.05), over=0.07)
    a.curve([(k / STEPS, float(PATH[k])) for k in range(0, STEPS + 1, 128)], color="accent", width=0.6)
    a.caption = "one path"
    lg = math.log10
    x0, x1 = -4.2, -0.3
    b.axes(x0, 0, -2.2, 0.25, xlabel="\\delta", ylabel="", xticks=[-4, -2], xticklabels=["10^{-4}", "10^{-2}"],
           yticks=[-2, -1, 0], yticklabels=["0.01", "0.1", "1"], origin=(x0, -2.2), over=0.12)
    b.curve([(x, 0.5 * lg(2 * 10**x * -x * math.log(10))) for x in np.linspace(x0, x1, 80).tolist()], color="ink",
            width=1.0)
    b.segment((x0, x0 / 2), (x1, x1 / 2), color="ink", width=0.8, dash="dashed")
    for d, m in DOTS:
        b.point((lg(d), lg(m)), color="accent", r=1.6)
    b.label((-1.8, -0.9), "\\sqrt\\delta", pos="below right", size="footnotesize")
    b.caption = "largest change"
