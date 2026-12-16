"""S24, Chapter 9, fig:sec-table-picture (02-sec-shrinking.md).

The secant slopes m(h) = 2 + h of y = x^2 at (1, 1) against the step h, for h = 1/n and h = -1/n with n = 1, ..., 10.
They lie on the line m = 2 + h and close in on the height 2 from both sides; at h = 0 there is no secant (hollow).
"""
from mhb.figlib import WIDE, figure


def m(h):
    return ((1 + h) ** 2 - 1) / h


HS = [s / n for n in range(1, 11) for s in (1, -1)]
assert all(abs(m(h) - (2 + h)) < 1e-12 for h in HS)
assert abs(m(0.1) - 2.1) < 1e-12 and abs(m(-0.1) - 1.9) < 1e-12

ALT = ("Axes with the step h from -1 to 1 and the slope m from 0 to 3. Dots on a thin rising line at h = plus and "
       "minus 1, 1/2, 1/3 and so on to 1/10, with heights 2 + h. On the right they come down towards 2, on the left "
       "they climb up towards 2, and at h = 0 the line has a hollow circle at the height 2.")


@figure("s24-sec-table-picture", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def table_picture(c):
    c.axes(-1.15, 1.15, 0, 3.2, xlabel="h", ylabel="m", xticks=[-1, -0.5, 0.5, 1], yticks=[1, 3])
    c.segment((-1.1, 0.9), (1.1, 3.1), color="muted", dash="dashed", width=0.6)
    c.segment((-1.1, 2), (1.1, 2), color="light", width=0.6)
    for h in HS:
        c.point((h, m(h)), color="accent", r=1.6)
    c.point((0, 2), color="ink", hollow=True, r=2.0)
    c.label((-1.1, 2), "m = 2", pos="above right", size="footnotesize", color="muted")
