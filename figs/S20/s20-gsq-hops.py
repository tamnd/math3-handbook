"""S20, Chapter 4, fig:gsq-hops (03-gsq-ratio-sign.md).

The sequence 16, -8, 4, -2, 1, -1/2, 1/4 with r = -1/2 on a number line from -10 to 18. Each hop is an arc to the
other side of 0; the arcs go above and below the line in turn so that they do not cross. Each hop is half as long
as the hop before it in size, and three times the term in length (|a_n - a_(n+1)| = 1.5 |a_n|).
"""
from mhb.figlib import FULL, figure

T = [16 * (-0.5) ** k for k in range(7)]
assert T[:5] == [16, -8, 4, -2, 1]
assert all(abs(abs(a - b) - 1.5 * abs(a)) < 1e-12 for a, b in zip(T, T[1:]))


def arc(c, x0, x1, up):
    h = (0.25 + 0.05 * abs(x1 - x0)) * (1 if up else -1)
    pts = [(x0 + t / 30 * (x1 - x0), h * 4 * (t / 30) * (1 - t / 30)) for t in range(31)]
    c.path(pts, color="accent", arrow="->", width=0.8)


@figure("s20-gsq-hops", size=(FULL, 1.6), aspect="auto", alt="A number line from minus 10 to 18. Dots at 16, minus 8, 4, minus 2, 1, minus one half and one quarter. Arcs join them in this order, in turn above and below the line, each crossing 0 and each about half as long as the one before.")
def hops(c):
    n0 = len(c.items)
    c.number_line(-10, 18, 1, every=2, size="scriptsize")
    for it in c.items[n0:]:  # the hops below the line start and end on these numbers: draw them on a white box
        if it["kind"] == "label" and it["text"] in ("$-2$", "$0$"):
            it["halo"] = True
    for i, (x0, x1) in enumerate(zip(T, T[1:])):
        arc(c, x0, x1, i % 2 == 0)
    for i, x in enumerate(T):
        c.point((x, 0), color="ink" if i else "accent", r=2.0)
    c.label((16, 0.25), "a_1 = 16", pos="above", size="footnotesize")
    c.label((-8, -0.25), "a_2 = -8", pos="below", size="footnotesize")
