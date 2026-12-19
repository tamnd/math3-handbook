"""S24, Chapter 1, fig:twf-powers (01-twf-powers.md, prop:twf-order).

Left: y = x, y = x^2 and y = x^3 for -1.5 <= x <= 1.6. All three pass through (0, 0) and (1, 1); x and x^3 also
pass through (-1, -1), x^2 through (-1, 1). Right: a closer look at 0 <= x <= 1.4. Between 0 and 1 the order is
x^3 < x^2 < x; beyond 1 it turns round to x < x^2 < x^3. The dashed line marks x = 1, where the order changes.
"""
from mhb.figlib import FULL, figure

for x in (0.2, 0.5, 0.9):
    assert x ** 3 < x ** 2 < x
for x in (1.1, 1.3, 2.0):
    assert x < x ** 2 < x ** 3
assert (-1) ** 3 == -1 and (-1) ** 2 == 1

ALT = ("Two panels. Left: the line y = x, the parabola y = x squared and the cubic y = x cubed on one set of axes. "
       "All three meet at the origin and at (1, 1); the line and the cubic also meet at (-1, -1), and the parabola "
       "passes through (-1, 1). Right: a close-up from x = 0 to 1.4. Between 0 and 1 the cubic is lowest and the "
       "line highest; after the dashed line x = 1 the order is reversed and the cubic is highest.")


@figure("s24-twf-powers", size=(FULL, 2.6), panels=2, share=False, aspect="auto", alt=ALT)
def powers(a, b):
    a.view(-1.9, 2.1, -2.0, 2.5)
    a.axes(-1.6, 1.7, -1.8, 2.2, xticks=[-1, 1], yticks=[-1, 1, 2], zero="")
    a.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)   # the curves leave the origin to the left
    a.function(lambda x: x, -1.6, 1.7, color="muted", width=1.0)
    a.function(lambda x: x * x, -1.48, 1.48, color="ink", width=1.0)
    a.function(lambda x: x ** 3, -1.2, 1.29, color="accent")
    a.point((1, 1))
    a.point((-1, -1))
    a.point((-1, 1))
    a.label((1.62, 1.62), "y = x", pos="below right", size="footnotesize", color="muted")
    a.label((-1.45, 2.1), "y = x^2", pos="left", size="footnotesize")
    a.label((1.25, 2.0), "y = x^3", pos="left", size="footnotesize", color="accent")
    a.caption = "$-1.5 \\le x \\le 1.6$"
    b.view(-0.15, 1.75, -0.2, 2.3)
    b.axes(0, 1.45, 0, 2.0, xticks=[0.5, 1], yticks=[0.5, 1, 1.5, 2])
    b.segment((1, 0), (1, 2.0), color="muted", dash="dashed", width=0.5)
    b.function(lambda x: x, 0, 1.45, color="muted", width=1.0)
    b.function(lambda x: x * x, 0, 1.41, color="ink", width=1.0)
    b.function(lambda x: x ** 3, 0, 1.26, color="accent")
    b.label((1.45, 1.45), "x", pos="right", size="footnotesize", color="muted")
    b.label((1.41, 1.99), "x^2", pos="right", size="footnotesize")
    b.label((1.26, 2.0), "x^3", pos="left", size="footnotesize", color="accent")
    b.label((0.5, 0.5), "x", pos="above left", size="scriptsize", color="muted")
    b.label((0.75, 0.421875), "x^3", pos="below right", size="scriptsize", color="accent")
    b.caption = "$0 \\le x \\le 1.4$"
