"""S18, Chapter 9, fig:xeq-savings (02-xeq-take-logs.md).

5 * 1.08^t for 0 <= t <= 22 and the line 20; they meet at t = log 4 / log 1.08 ~ 18.01.
"""
import math

from mhb.figlib import FULL, figure

T = math.log(4) / math.log(1.08)
assert abs(T - 18.01) < 0.005 and abs(5 * 1.08 ** T - 20) < 1e-9
assert 5 * 1.08 ** 18 < 20 < 5 * 1.08 ** 19


@figure("s18-xeq-savings", size=(FULL * 0.65, 2.0), aspect="auto", alt="A slowly rising curve, the deposit 5 times 1.08 to the t, from 5 at t = 0. It meets the dashed line at height 20 at t about 18.01 years.")
def savings(c):
    c.axes(0, 23, 0, 26, xlabel="t", xticks=[5, 10, 15, 20], yticks=[5, 10, 20])
    c.function(lambda t: 5 * 1.08 ** t, 0, 22.5, n=201, color="accent")
    c.segment((0, 20), (23, 20), color="muted", dash="dashed")
    c.point((T, 20), color="ink", label="18.01", pos="above left")
    c.segment((T, 0), (T, 20), color="light", dash="dotted")
    c.label((10, 5 * 1.08 ** 10), r"5 \cdot 1.08^t", pos="above left", color="accent")
