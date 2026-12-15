"""S14, Chapter 8, fig:elm-boat. A river with a current of c km/h; a boat of speed b km/h in still water goes
downstream at b + c and upstream at b - c."""

from mhb.figlib import FILL, FULL, figure, tint

W = 6.0
H = 1.6


def boat(c, x, y, right=True):
    s = 1 if right else -1
    hull = [(x - 0.45 * s, y + 0.12), (x + 0.45 * s, y + 0.12), (x + 0.3 * s, y - 0.1), (x - 0.35 * s, y - 0.1)]
    c.polygon(hull, fill=tint("accent", 0.5), color=None, layer=FILL)
    c.path(hull, color="ink", width=0.8, closed=True)


@figure("s14-elm-boat", size=(FULL * 0.7, 1.7), alt="A river drawn as a long band, with small arrows to the right in the water for the current c. A boat in the upper half moves to the right, with a long arrow labelled b + c, downstream. A boat in the lower half moves to the left, with a shorter arrow labelled b - c, upstream.")
def river(c):
    b, cur = 10, 2
    assert b + cur == 24 // 2 and b - cur == 24 // 3
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], fill=tint("accent", 0.9), color=None, layer=FILL)
    c.path([(0, 0), (W, 0)], color="ink", width=0.8)
    c.path([(0, H), (W, H)], color="ink", width=0.8)
    for x in (0.6, 1.8, 3.0):   # the current
        c.path([(x, H / 2), (x + 0.6, H / 2)], color="muted", width=0.7, arrow="->")
    c.text((3.8, H / 2), "current c", pos="right", size="scriptsize", color="muted")
    boat(c, 1.0, 1.15)
    c.path([(1.6, 1.15), (1.6 + 0.25 * (b + cur), 1.15)], color="accent", width=1.3, arrow="->")
    c.label((1.6 + 0.125 * (b + cur), 1.15), "b + c", pos="above", size="small", gap=3)
    c.text((1.6 + 0.25 * (b + cur), 1.15), "downstream", pos="right", size="scriptsize")
    boat(c, 5.0, 0.4, right=False)
    c.path([(4.4, 0.4), (4.4 - 0.25 * (b - cur), 0.4)], color="accent", width=1.3, arrow="->")
    c.label((4.4 - 0.125 * (b - cur), 0.4), "b - c", pos="below", size="small", gap=3)
    c.text((4.4 - 0.25 * (b - cur), 0.4), "upstream", pos="left", size="scriptsize")
