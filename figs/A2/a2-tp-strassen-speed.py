"""A2, Chapter 11, fig:tp-strassen-speed. Measured time of the school product and of Strassen's product in Go.

The data are the output of `STRASSEN_TIMES=1 GOMAXPROCS=1 go test -run TestCrossover -v ./A2/strassen/` (Go 1.26) on
server2, one core of an AMD EPYC processor, a shared machine with load near 3, on 2026-12-15. Each time is the best of
three runs, in seconds; Strassen uses the cutoff 64, below which it calls Plain. (a) Both times on a log scale against
n. (b) The ratio of the time of Plain to the time of Strassen: above 1, Strassen is faster. The method: the program
checks that Strassen is slower up to n = 1024 and faster from n = 1536 on, as the text says.
"""

import math

from mhb.figlib import FULL, figure, style

DATA = [  # n, plain (s), Strassen (s)
    (128, 0.0025, 0.0042),
    (256, 0.0242, 0.0247),
    (384, 0.1261, 0.2148),
    (512, 0.2066, 0.4080),
    (768, 1.1948, 1.6116),
    (1024, 3.4033, 3.8085),
    (1536, 14.4940, 11.7124),
    (2048, 36.9782, 24.5105),
]
RATIO = [(n, p / s) for n, p, s in DATA]
assert all(r < 1 for n, r in RATIO if n <= 1024) and all(r > 1 for n, r in RATIO if n >= 1536)
assert 1.45 < RATIO[-1][1] < 1.55

ALT = ("Two plots against the size n from 128 to 2048. Left: the time in seconds on a log scale, from about 0.003 s to "
       "37 s, for the school product (grey) and Strassen's product (coloured); the coloured curve lies above the grey "
       "one up to n = 1024 and below it from n = 1536 on. Right: the ratio of the two times, below 1 for small n and "
       "rising to 1.5 at n = 2048.")

X = {n: math.log2(n) for n, _, _ in DATA}
NT = [128, 256, 512, 1024, 2048]


@figure("a2-tp-strassen-speed", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def strassen_speed(a, b):
    a.axes(7, 11.2, -3, 2, xlabel="n", ylabel="", xticks=[X[n] for n in NT], xticklabels=[str(n) for n in NT],
           yticks=[-3, -2, -1, 0, 1, 2], yticklabels=["0.001", "0.01", "0.1", "1", "10", "100"], grid=True,
           origin=(7, -3), zero="", over=0.15)
    a.text((7, 2.35), "time (s)", pos="right", size="footnotesize")
    plain = [(X[n], math.log10(p)) for n, p, _ in DATA]
    fast = [(X[n], math.log10(s)) for n, _, s in DATA]
    a.polyline(plain, color="muted", width=style.VECTOR)
    a.polyline(fast, color="accent", width=style.CURVE)
    for p, q in zip(plain, fast, strict=True):
        a.point(p, color="muted", r=1.5)
        a.point(q, color="accent", r=1.5)
    a.text((10.3, 1.4), "school", pos="left", size="footnotesize", color="muted")
    a.text((10.1, 0.1), "Strassen", pos="right", size="footnotesize", color="accent")
    a.caption = "time of one product"
    b.axes(7, 11.2, 0.4, 1.6, xlabel="n", ylabel="", xticks=[X[n] for n in NT], xticklabels=[str(n) for n in NT],
           yticks=[0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6], yticklabels=["0.4", "0.6", "0.8", "1", "1.2", "1.4", "1.6"],
           grid=True, origin=(7, 0.4), zero="", over=0.15)
    b.segment((7, 1.0), (11.2, 1.0), color="ink", width=style.CTRL, dash="dashed")
    pts = [(X[n], r) for n, r in RATIO]
    b.polyline(pts, color="accent", width=style.CURVE)
    for p in pts:
        b.point(p, color="accent", r=1.5)
    b.text((7, 1.75), "school time / Strassen time", pos="right", size="footnotesize")
    b.caption = "the ratio; above 1 Strassen wins"
