"""S10, Chapter 1, fig:bz-changes. Changes on a vertical scale: from -4 up to 2 is a rise of 6 steps, 4 to reach 0
and 2 more; from 3 down to -5 is a fall of 8 steps, 3 to reach 0 and 5 more."""

from mhb.figlib import FULL, figure
from s10kit_bz import vline, vmove

U = 0.2
RISE = (-4, 2)
FALL = (3, -5)


@figure("s10-bz-changes", size=(FULL, 2.4), panels=2, share=True, alt="Two vertical scales from -6 to 6. On the first an arrow goes up from -4 to 2, marked +6. On the second a dashed arrow goes down from 3 to -5, marked -8.")
def changes(a, b):
    for c, (s, e) in ((a, RISE), (b, FALL)):
        Y = vline(c, -6, 6, unit=U, x=0, side="left")
        assert abs(e - s) == abs(s) + abs(e)        # the change passes through 0
        for v in (s, e):
            c.point((0, Y(v)), color="accent", r=2.2)
        d = e - s
        vmove(c, Y, 0, s, e, label=("+" if d > 0 else "") + str(d), bulge=0.45)
    a.caption = "from $-4$ up to $2$"
    b.caption = "from $3$ down to $-5$"
