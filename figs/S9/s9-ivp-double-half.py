"""S9, Chapter 11, fig:ivp-double-half. Why doubling one quantity halves the other: (a) a rectangle of 4 by 6 is cut
into a top half and a bottom half, each 4 by 3; (b) the top half moves to the right, and the rectangle is now 8 by
3. The area, 24, does not change."""

from mhb.figlib import FULL, figure, tint
from s9kit_ivp import area_rect

W, H, U = 4, 6, 0.3


@figure("s9-ivp-double-half", size=(FULL, 2.0), panels=2, ratios=(1, 1.6), share=True, alt="A rectangle of 4 by 6 squares cut into two halves of 4 by 3, and the two halves put side by side to make 8 by 3.")
def double_half(a, b):
    assert H % 2 == 0
    area_rect(a, W, H // 2, unit=U, wname=f"{W}", hname="")
    area_rect(a, W, H // 2, at=(0, H // 2 * U), unit=U, fill=tint("accent", 0.55))
    a.path([(0, H // 2 * U), (W * U + 0.35, H // 2 * U)], color="ink", width=1.2, dash="dashed")
    a.label((0, H * U * 0.75), f"{H}", pos="left", size="small", gap=4)
    a.caption = r"$4 \times 6 = 24$"
    area_rect(b, W, H // 2, unit=U)
    area_rect(b, W, H // 2, at=(W * U, 0), unit=U, fill=tint("accent", 0.55))
    b.label((W * U, 0), f"{2 * W}", pos="below", size="small", gap=3)
    b.label((0, H // 2 * U / 2), f"{H // 2}", pos="left", size="small", gap=4)
    assert (2 * W) * (H // 2) == W * H
    b.caption = r"$8 \times 3 = 24$"
