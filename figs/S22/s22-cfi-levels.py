"""S22, Chapter 9, fig:cfi-levels (03-cfi-meaning.md).

The standard normal curve with the middle area 0.90, 0.95 and 0.99 shaded. The bounds z* are found by bisection
from Phi(z) = 0.5 (1 + erf(z / sqrt 2)): 1.645, 1.960 and 2.576. A higher level needs a larger z*.
"""
from mhb.figlib import FULL, figure
from s22_infer_draw import curve_area, npdf, zstar

LEVELS = [0.90, 0.95, 0.99]
ZS = [zstar(c) for c in LEVELS]
assert [round(z, 3) for z in ZS] == [1.645, 1.960, 2.576]


@figure("s22-cfi-levels", size=(FULL, 1.7), panels=3, share=True, aspect="auto", alt="Three copies of the standard normal curve from -3.5 to 3.5. In each, the middle region is shaded: (a) 90% between -1.645 and 1.645, (b) 95% between -1.96 and 1.96, (c) 99% between -2.576 and 2.576. The shaded region grows wider from left to right.")
def levels(a, b, c):
    for k, lev, z in zip((a, b, c), LEVELS, ZS):
        k.axes(-3.5, 3.5, 0, 0.5, xticks=[-z, 0, z], xticklabels=[f"-{z:.3f}".rstrip("0"), "0", f"{z:.3f}".rstrip("0")],
               yticks=(), xlabel="z", ylabel="", origin=(-3.5, 0), zero="", over=0.3)
        curve_area(k, npdf, -z, z, k=0.7)
        k.function(npdf, -3.5, 3.5, n=200, color="ink", width=0.9)
        k.text((0, 0.15), f"{round(lev * 100)}\\%", size="footnotesize")
        k.caption = f"level {round(lev * 100)}\\%"
