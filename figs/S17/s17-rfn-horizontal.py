"""S17, Chapter 11, fig:rfn-horizontal (03-rfn-horizontal.md).

(a) 2x/(x^2 + 1). (b) 2x^2/(x^2 + 1), asymptote y = 2. (c) x^3/(x^2 + 1), no horizontal asymptote.
"""
from mhb.figlib import FULL, figure

fa = lambda x: 2 * x / (x * x + 1)
fb = lambda x: 2 * x * x / (x * x + 1)
fc = lambda x: x ** 3 / (x * x + 1)
assert fa(1) == 1 and fa(-1) == -1 and fb(1) == 1
assert all(fb(x) < 2 for x in range(-10, 11))


@figure("s17-rfn-horizontal", size=(FULL, 2.3), panels=3, share=False, aspect="auto", alt="Left: a graph through the origin with a top at (1, 1) and a bottom at (-1, -1) that comes back to the x-axis at both ends. Middle: a graph touching the origin that rises towards the dotted line y = 2 at both ends. Right: a graph through the origin that keeps rising to the right and falling to the left.")
def horizontal(a, b, c):
    a.axes(-6, 6, -2, 3, xticks=[-4, 4], yticks=[1], halo=True)
    a.function(fa, -6, 6, n=300, color="accent")
    a.caption = "lower degree on top"
    b.axes(-6, 6, -1, 3, xticks=[-4, 4], yticks=[1, 2], halo=True)
    b.segment((-6, 2), (6, 2), dash="dotted")
    b.function(fb, -6, 6, n=300, color="accent")
    b.caption = "equal degrees"
    c.axes(-4, 4, -4, 4, xticks=[-2, 2], yticks=[-2, 2], halo=True)
    c.function(fc, -4, 4, n=300, ymax=4, color="accent")
    c.caption = "higher degree on top"
