"""S10, Chapter 8, fig:gcl-buses. Bus A leaves every 4 minutes and bus B every 6 minutes, both at minute 0. Their
times meet at the common multiples 12, 24 and 36, the multiples of lcm(4, 6) = 12."""

from math import lcm

from mhb.figlib import FULL, figure
from _s10 import nf, signed_line

U = 0.135
A, B, END = 4, 6, 36


def hop(c, X, a, b, up):
    s = 1 if up else -1
    pts = []
    for k in range(17):
        t = k / 16
        pts.append((X(a) + (X(b) - X(a)) * t, s * (0.12 + 0.35 * 4 * t * (1 - t))))
    c.path(pts, color="accent" if up else "ink", width=0.7, dash=None if up else "dashed")


@figure("s10-gcl-buses", size=(FULL, 1.8), alt="A number line of minutes from 0 to 36. Solid arcs above the line jump by 4: 0, 4, 8, and so on. Dashed arcs under the line jump by 6: 0, 6, 12, and so on. The arcs meet at 0, 12, 24 and 36, which are circled.")
def buses(c):
    L = lcm(A, B)
    meet = [t for t in range(0, END + 1) if t % A == 0 and t % B == 0]
    # the numbers at the meeting points are written last, with a halo, over the arcs that leave them
    X = signed_line(c, 0, END, unit=U, every=4, labels={t: "" for t in meet})
    for t in range(0, END, A):
        hop(c, X, t, t + A, True)
    for t in range(0, END, B):
        hop(c, X, t, t + B, False)
    assert L == 12 and meet == [0, 12, 24, 36]
    for t in meet:
        c.circle((X(t), 0), 0.13, color="accent", width=1.0)
    for t in meet:
        c.label((X(t), 0), nf(t), pos="below", size="footnotesize", gap=3.2, halo=True)
    c.text((X(END) + 0.3, 0.35), "every 4", pos="right", size="footnotesize")
    c.text((X(END) + 0.3, -0.35), "every 6", pos="right", size="footnotesize")
