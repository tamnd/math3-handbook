"""S14, Chapter 10, fig:mdl-pieces. The electricity bill: y = 2x up to 100 kilowatt hours and y = 3x - 100 after,
joining at (100, 200), with the dashed continuation of the first piece."""

from mhb.figlib import FULL, figure
from _s14 import dot, plane

BOX = (0, 200, 0, 520)


@figure("s14-mdl-pieces", size=(FULL * 0.65, 2.8), alt="A coordinate plane with kilowatt hours across, from 0 to 200, and the bill up, from 0 to 520. A solid line rises from the origin to the point (100, 200), and a steeper solid line continues from there to (200, 500). A dashed line continues the first piece from (100, 200) to (200, 400), below the steeper piece. Labels give y = 2x on the first piece and y = 3x - 100 on the second.")
def pieces(c):
    f = lambda x: 2 * x if x <= 100 else 3 * x - 100
    assert f(100) == 200 == 3 * 100 - 100 and f(160) == 380 and f(130) == 290
    P = plane(c, *BOX, ux=0.016, uy=0.0045, xstep=20, ystep=40, xevery=2, yevery=2, names=("kWh", "bill"))
    c.path([P((100, 200)), P((200, 400))], color="muted", width=1.0, dash="dashed")
    c.path([P((0, 0)), P((100, 200))], color="accent", width=1.8)
    c.path([P((100, 200)), P((200, 500))], color="accent", width=1.8)
    dot(c, P, (100, 200), label="(100, 200)", pos="above left", color="ink")
    c.label(P((50, 100)), "y = 2x", pos="below right", size="small", gap=4)
    c.label(P((160, 380)), "y = 3x - 100", pos="above left", size="small", gap=4)
