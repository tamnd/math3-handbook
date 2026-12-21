"""C3, Chapter 12, fig:cgm-outliers. CG on diagonal matrices of order 100 with b = (1, ..., 1)/10, with full
reorthogonalization of the residuals so that the curves are those of exact arithmetic. The spectra are: 100 points
equally spaced in [1, 10]; the same with the largest replaced by 1000; the same with the smallest replaced by 0.01;
and four clusters of 25 points, equally spaced within 1 percent about 1, 2, 5 and 10. The dashed line is the bound
2/(sigma^k + sigma^-k) for kappa = 10. The program checks that the energy norms of the errors fall below 1e-8 at steps
29, 29, 35 and 16, that the curve with the large outlier stays under the bound 2/(sigma^(k-1) + sigma^-(k-1)) of
thm:cgm-outlier, that in plain floating point the large outlier delays the step to 33, and that the factor
(10 - 0.01)/0.01 = 999 of a small outlier costs the bound for kappa = 10 about 11 steps."""

import math

import numpy as np

from _arn import ylog_axes
from _cgm import bound, cg, first_below, sigma
from mhb.figlib import WIDE, figure

BASE = np.linspace(1, 10, 100)
SPECTRA = {
    "interval": BASE,
    "large": np.r_[BASE[:-1], 1000.0],
    "small": np.r_[0.01, BASE[1:]],
    "clusters": np.concatenate([c * (1 + 0.01 * np.linspace(-1, 1, 25)) for c in (1, 2, 5, 10)]),
}
B = np.full(100, 0.1)


def run(d, full=True):
    err = cg(lambda x: d * x, B, 60, B / d, full)[0]
    return err / err[0]


RUNS = {name: run(d) for name, d in SPECTRA.items()}
assert [first_below(h, 1e-8) for h in RUNS.values()] == [29, 29, 35, 16]
assert all(v <= bound(10, k - 1) for k, v in enumerate(RUNS["large"]) if k >= 1 and v > 1e-13)
assert first_below(run(SPECTRA["large"], full=False), 1e-8) == 33
assert math.ceil(math.log(999) / math.log(1 / sigma(10))) == 11  # the steps that the factor 999 costs the bound

ALT = ("A plot on a log scale of the energy norm of the error of CG against the step k from 0 to 40 for four "
       "spectra, with a dashed bound line. The curves for the interval from 1 to 10 and for the same interval "
       "with a large outlier fall close together along the bound and reach 10^{-8} at step 29. The curve with a small outlier starts "
       "slowly and reaches it at step 35. The curve for four tight clusters drops fastest, by step 16.")


@figure("c3-cgm-outliers", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def outliers(c):
    ylog_axes(c, 0, 41, -10, 0.3, "k", "", [0, 10, 20, 30, 40], [-10, -8, -6, -4, -2, 0], over=0.3)
    c.polyline([(k, math.log10(bound(10, k))) for k in range(41) if bound(10, k) > 1e-10], color="muted",
               width=0.6, dash="dashed")
    style = {"interval": ("ink", "solid"), "large": ("accent", "dashed"), "small": ("muted", "solid"),
             "clusters": ("accent", "solid")}
    for name, h in RUNS.items():
        col, dash = style[name]
        c.polyline([(k, math.log10(v)) for k, v in enumerate(h) if v > 1e-10 and k <= 40], color=col, width=1.0,
                   dash=dash)
    c.label((12, math.log10(RUNS["clusters"][12])), "clusters", pos="left", size="footnotesize", color="accent",
            gap=4, math=False)
    c.label((20, math.log10(RUNS["small"][20])), "small outlier", pos="above right", size="footnotesize",
            color="muted", math=False)
    y = (math.log10(RUNS["interval"][31]) + math.log10(RUNS["interval"][32])) / 2
    c.label((31.5, y), "interval, large outlier", pos="below left", size="footnotesize", gap=1, math=False)
