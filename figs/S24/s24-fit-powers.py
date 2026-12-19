"""S24, Chapter 11, fig:fit-powers (03-fit-power-laws.md).

The power functions y = x^k for k = -1, 1/2, 1, 2 and 3. (a) On ordinary axes they are curves through (1, 1). (b) In a
log-log plot, with log x across and log y up, each one is a line through the origin with the slope k, since
log(x^k) = k log x.
"""
import math

from mhb.figlib import WIDE, figure

KS = ((-1, "x^{-1}", "series5"), (0.5, "x^{1/2}", "series3"), (1, "x", "series1"), (2, "x^2", "series2"),
      (3, "x^3", "series4"))
assert all(abs(math.log10(4.0 ** k) - k * math.log10(4.0)) < 1e-12 for k, _, _ in KS)

ALT = ("Two panels. Left: on ordinary axes with x from 0 to 3, the graphs of x to the minus 1, square root of x, x, "
       "x squared and x cubed, all through the point (1, 1). Right: the same functions with log x from minus 0.5 to "
       "0.5 across and log y up; each graph is a straight line through the origin, with slopes minus 1, one half, 1, "
       "2 and 3.")


@figure("s24-fit-powers", size=(WIDE, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def powers(a, b):
    a.axes(0, 3.1, 0, 4.2, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[1, 2, 3, 4], over=0.2)
    for k, name, col in KS:
        lo = 0.25 if k == -1 else 0.0
        hi = min(3.0, 4.0 ** (1 / k)) if k > 0 else 3.0
        a.curve([(lo + (hi - lo) * i / 120, (lo + (hi - lo) * i / 120) ** k) for i in range(121)], color=col,
                width=0.8)
    a.point((1, 1), r=1.6)
    a.caption = "ordinary axes"
    b.axes(-0.55, 0.78, -0.75, 0.75, xlabel="\\log x", ylabel="\\log y", xticks=[-0.5, 0.5], yticks=[-0.5, 0.5],
           over=0.06, zero="", yticklabels=["", "0.5"])
    b.label((0, -0.5), "-0.5", pos="right", size="footnotesize", gap=2.6)   # the steep lines pass on the left
    for k, name, col in KS:
        x0, x1 = max(-0.5, -0.7 / abs(k)), min(0.5, 0.7 / abs(k))
        b.curve([(x0, k * x0), (x1, k * x1)], color=col, width=0.8)
        # x^3 goes on the left of its line end, away from the x^2 line just to its right.
        b.label((x1, k * x1), name, pos="left" if k == 3 else "right", size="footnotesize", color=col)
    b.caption = "log-log plot"
