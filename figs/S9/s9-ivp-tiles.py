"""S9, Chapter 11, fig:ivp-tiles. A floor of 120 cm by 180 cm covered with square tiles of side 20 cm, 30 cm and
60 cm. The bigger the tile, the fewer tiles: 54, 24 and 6. The area of a tile times the number of tiles is always the
area of the floor."""

from mhb.figlib import FULL, figure, tint

FLOOR = (120, 180)
SIDES = [20, 30, 60]
S = 0.012     # canvas cm for 1 cm of floor


@figure("s9-ivp-tiles", size=(FULL, 2.3), panels=3, share=True, alt="Three copies of a floor of 120 by 180 cm: with 54 small tiles, 24 middle tiles and 6 big tiles.")
def tiles(*cs):
    W, H = FLOOR
    for c, side in zip(cs, SIDES):
        assert W % side == 0 and H % side == 0
        nw, nh = W // side, H // side
        assert nw * nh * side * side == W * H
        c.polygon([(0, 0), (W * S, 0), (W * S, H * S), (0, H * S)], color="ink", width=0.8,
                  fill=tint("accent", 0.82))
        for i in range(1, nw):
            c.path([(i * side * S, 0), (i * side * S, H * S)], color="ink", width=0.4)
        for j in range(1, nh):
            c.path([(0, j * side * S), (W * S, j * side * S)], color="ink", width=0.4)
        c.caption = f"{side} cm tiles: {nw} × {nh} = {nw * nh}"
