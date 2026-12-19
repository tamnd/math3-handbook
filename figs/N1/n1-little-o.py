"""N1, Chapter 9, fig:tay-little-o. The powers h, h^2 and h^3 near 0.

(a) h, h^2, h^3 on [-1, 1]. (b) the same on [-0.1, 0.1], where h^2 and h^3 are almost 0 compared with h.
The program checks that h^2/h and h^3/h are at most 0.1 on the small interval.
"""

from mhb.figlib import FULL, figure, style

for k in range(1, 101):
    h = k / 1000
    assert h**2 / h <= 0.1 + 1e-15 and h**3 / h <= 0.01 + 1e-15


def draw(p, r):
    p.function(lambda h: h, -r, r, color="ink", width=style.CURVE)
    p.function(lambda h: h**2, -r, r, color="accent", width=style.CURVE)
    p.function(lambda h: h**3, -r, r, color="muted", width=style.CURVE)
    p.label((r, r), "h", pos="right", size="footnotesize")
    if r == 1.0:
        p.label((-r, r**2), "h^2", pos="left", size="footnotesize", color="accent")
        p.label((-r, -(r**3)), "h^3", pos="left", size="footnotesize", color="muted")
    else:
        p.label((r, r**2), r"h^2,\ h^3", pos="above right", size="footnotesize", color="accent")
    p.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)


@figure("n1-little-o", size=(FULL, 2.3), panels=2, cols=2, share=False, aspect="auto", alt="Left, on the interval from -1 to 1, a line through the origin, a parabola and a cubic, all three of a similar size. Right, the same three curves on the interval from -0.1 to 0.1: the line rises across the picture, while the parabola and the cubic lie almost on the axis.")
def little_o(a, b):
    a.axes(-1.4, 1.4, -1.2, 1.2, xlabel="h", ylabel="", xticks=[-1, 1], yticks=[-1, 1], zero="")
    draw(a, 1.0)
    b.axes(-0.12, 0.17, -0.12, 0.12, xlabel="h", ylabel="", xticks=[-0.1, 0.1], yticks=[-0.1, 0.1], xticklabels=["-0.1", "0.1"], yticklabels=["-0.1", "0.1"], zero="")
    draw(b, 0.1)
    a.caption = r"$-1 \le h \le 1$"
    b.caption = r"$-0.1 \le h \le 0.1$"
