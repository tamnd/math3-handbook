"""S24, Chapter 9, fig:sec-slope-function (05-sec-slope-function.md).

Above, the graph of f(x) = x^3 - 3x for -2.1 <= x <= 2.1, with level tangents at the peak (-1, 2) and the valley
(1, -2). Below, at the same scale of x, its slope function 3x^2 - 3: positive where f rises, negative where f falls,
0 at x = -1 and x = 1, and lowest (-3) at 0.
"""
from mhb.figlib import WIDE, figure


def f(x):
    return x ** 3 - 3 * x


def s(x):
    return 3 * x * x - 3


for a in (-1.7, -1.0, 0.0, 0.4, 1.0, 1.9):
    assert abs((f(a + 1e-7) - f(a)) / 1e-7 - s(a)) < 1e-5
assert f(-1) == 2 and f(1) == -2 and s(-1) == 0 and s(1) == 0 and s(0) == -3

ALT = ("Two panels, one above the other, with the same x-axis from -2 to 2. Above: the cubic y = x cubed minus 3x, "
       "rising to a peak at (-1, 2), falling to a valley at (1, -2), and rising again, with short level tangents at "
       "the peak and the valley. Below: the parabola y = 3x squared minus 3, positive outside -1 and 1, negative "
       "between them, with its lowest point -3 at 0. In the upper panel, dotted upright segments at x = -1 and x = 1 "
       "join the x-axis to the peak and the valley.")


@figure("s24-sec-slope-function", size=(WIDE, 3.5), panels=2, cols=1, aspect="auto", alt=ALT)
def slope_function(a, b):
    a.axes(-2.2, 2.2, -2.6, 2.6, xticks=[-2, -1, 1, 2], yticks=[-2, 2], xticklabels=["-2", "-1", "", "2"])
    a.label((1, 0), "1", pos="above", size="footnotesize")   # off the dotted line
    a.function(f, -2.1, 2.1)
    for x0 in (-1, 1):
        a.segment((x0 - 0.45, f(x0)), (x0 + 0.45, f(x0)), color="ink", dash="dashed", width=0.9)
        a.segment((x0, 0), (x0, f(x0)), color="muted", dash="dotted", width=0.6)
        a.point((x0, f(x0)), color="ink", r=1.5)
    a.label((2.1, f(2.1)), "y = x^3 - 3x", pos="left", color="accent", size="footnotesize")
    b.axes(-2.2, 2.2, -3.4, 10.5, xticks=[-2, -1, 1, 2], yticks=[3, 6])
    b.function(s, -2.1, 2.1, color="ink")
    for x0 in (-1, 1):
        b.point((x0, 0), color="ink", r=1.5)
    b.text((-1.5, 1.0), "f rises", pos="left", size="footnotesize", color="muted")
    b.text((0.6, 1.0), "f falls", pos="center", size="footnotesize", color="muted")
    b.text((1.5, 1.0), "f rises", pos="right", size="footnotesize", color="muted")
    b.label((2.0, s(2.0)), "y = 3x^2 - 3", pos="left", size="footnotesize")
