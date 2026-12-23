"""N13, Chapter 10, fig:hos-spherical. Circles through 0 with different centers, and the function 1/(|x| log(1/|x|)) for |x| < 1/2.

The program checks that each circle contains 0, and that the integral of f^2 over the ring e <= |x| < 1/2 is
2 pi (1/log 2 - 1/log(1/e)), which is bounded, while the integral of f along a line through 0 grows like log log(1/e).
"""

import math

from mhb.figlib import FULL, figure

CENTERS = [(0.9, 0.35), (-0.55, 0.75), (0.25, -0.6), (-1.0, -0.3)]
for a, b in CENTERS:
    r = math.hypot(a, b)
    assert abs(math.hypot(0 - a, 0 - b) - r) < 1e-12


def f(s):
    return 1 / (abs(s) * math.log(1 / abs(s)))


def ring(e, n=20000):
    lo, h = math.log(e), (math.log(0.5) - math.log(e)) / 20000
    return 2 * math.pi * h * sum(f(math.exp(lo + (i + 0.5) * h)) ** 2 * math.exp(2 * (lo + (i + 0.5) * h)) for i in range(n))


for e in (1e-3, 1e-6):
    assert abs(ring(e) - 2 * math.pi * (1 / math.log(2) - 1 / math.log(1 / e))) < 1e-3

TOP = 14
S0 = next(i / 10000 for i in range(100, 5000) if f(i / 10000) <= TOP)
ALT = ("Left: four circles of different sizes. All of them go through one marked point 0, and their centers are marked too. Right: the "
       "graph of a function on the interval from -1/2 to 1/2. It rises to infinity at 0 from both sides.")


@figure("n13-hos-spherical", size=(FULL * 0.9, 2.4), panels=2, share=False, aspect="auto", ratios=(1.15, 1), alt=ALT)
def spherical(left, right):
    left.aspect = "equal"
    left.view(-2.2, 2.0, -1.45, 1.8)
    for a, b in CENTERS:
        left.circle((a, b), math.hypot(a, b), color="accent", width=0.9)
        left.point((a, b), color="muted", r=1.2)
    left.point((0, 0), "0", pos="above right", halo=True)
    left.caption = r"circles of radius $|x|$ around $x$"
    right.axes(-0.5, 0.5, 0, TOP, xlabel="", ylabel="", xticks=[-0.5, 0.5], xticklabels=[r"-\tfrac12", r"\tfrac12"], yticks=[5, 10],
               zero="0", over=0.05)
    for sign in (-1, 1):
        right.curve([(sign * (S0 + (0.5 - S0) * (i / 200) ** 2), f(S0 + (0.5 - S0) * (i / 200) ** 2)) for i in range(201)], color="accent",
                    width=1.4)
    right.caption = r"$|x|^{-1}/\log(1/|x|)$"
