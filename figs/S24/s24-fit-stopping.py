"""S24, Chapter 11, fig:fit-stopping (01-fit-differences.md).

The stopping distances d of a car at the speeds v = 20, 40, ..., 120 km/h: 8, 20, 36, 56, 80 and 108 metres. (a) The
points lie on the parabola d = 0.3 v + 0.005 v^2. (b) The first differences 12, 16, 20, 24 and 28, drawn at the middle
of each step, lie on a line: they grow by 4 at each step, so the second differences are constant.
"""
from mhb.figlib import WIDE, figure

V = [20, 40, 60, 80, 100, 120]
D = [8, 20, 36, 56, 80, 108]
assert all(abs(0.3 * v + 0.005 * v * v - d) < 1e-9 for v, d in zip(V, D))
DIFF = [D[i + 1] - D[i] for i in range(5)]
assert DIFF == [12, 16, 20, 24, 28] and all(DIFF[i + 1] - DIFF[i] == 4 for i in range(4))

ALT = ("Two panels. Left: the stopping distance d against the speed v from 0 to 120, six dots from 8 to 108 on a curve "
       "that bends upwards. Right: the first differences 12, 16, 20, 24 and 28 drawn at v = 30, 50, 70, 90 and 110; "
       "they lie on a straight line.")


@figure("s24-fit-stopping", size=(WIDE, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def stopping(a, b):
    a.axes(0, 128, 0, 115, xlabel="v", ylabel="d", xticks=[40, 80, 120], yticks=[50, 100], over=4)
    a.curve([(v, 0.3 * v + 0.005 * v * v) for v in range(0, 125, 2)], width=0.8)
    for v, d in zip(V, D):
        a.point((v, d), r=1.9)
    a.caption = "distance"
    b.axes(0, 128, 0, 32, xlabel="v", ylabel="", xticks=[40, 80, 120], yticks=[10, 20, 30], over=4)
    b.curve([(20, 10), (120, 30)], width=0.8)
    for k, dd in enumerate(DIFF):
        b.point((30 + 20 * k, dd), r=1.9)
        b.label((30 + 20 * k, dd), str(dd), pos="above left", size="footnotesize")
    b.caption = "first differences"
