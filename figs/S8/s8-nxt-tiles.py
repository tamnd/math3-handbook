"""S8, Chapter 1, fig:nxt-game and fig:nxt-practice.

fig:nxt-game: a round of "What is at place 50?": 6 tiles of the core dark, light, white are shown, and a book hides
the rest of the row; tile 50 is tile 2 of the core.
fig:nxt-practice: (a) 8 shapes with the core triangle, circle, circle, square; (b) 12 tiles with the core dark,
light, white, and a card over tiles 6, 7 and 8.

Method: the kinds come from the cores by the place in the core; the code checks tile 50 and the hidden tiles.
"""
from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid

from s8kit_nxt import check, shape, tile

CORE = "DLW"


def kind(m: int, core: str = CORE) -> str:
    r = m % len(core)
    return core[r - 1] if r else core[-1]


check("tile 50", kind(50), CORE[1])
check("hidden tiles", "".join(kind(m) for m in (6, 7, 8)), "WDL")


ALT_NXT_GAME = ("A row of 6 tiles numbered 1 to 6: dark, light, white, dark, light, white. After them, a closed "
                "book covers the rest of the row. On the far right is 50 with a question mark.")


@figure("s8-nxt-game", size=(FULL, 1.2), alt=ALT_NXT_GAME)
def game(c):
    kid(c)
    s = 0.62
    for m in range(1, 7):
        tile(c, (m - 1) * s, 0, kind(m))
    x0 = 6 * s + 0.1
    # a book standing in front of the rest of the row
    c.rounded_rect(x0, -0.35, x0 + 3.6, 1.05, 0.06, color="ink", width=0.8, fill=tint("muted", 0.85))
    c.segment((x0 + 0.25, -0.35), (x0 + 0.25, 1.05), color="ink", width=0.5)
    c.text((x0 + 1.9, 0.35), "book", size="normalsize")
    for m in range(1, 7):
        c.label(((m - 1) * s + 0.28, 0), str(m), pos="below", size="normalsize", gap=3)
    c.label((x0 + 4.3, 0.28), "50 ?", pos="center", math=False, size="large")


SHAPES = "TCCS"


ALT_NXT_PRACTICE = ("(a) Shapes: triangle, circle, circle, square, triangle, circle, circle, square, then three "
                    "dots. (b) Tiles under a card: dark, light, white, dark, light, then a grey card covering 3 "
                    "tiles, then white, dark, light, white.")


@figure("s8-nxt-practice", size=(FULL, 1.1), panels=2, ratios=(1, 1.2), alt=ALT_NXT_PRACTICE)
def practice(a, b):
    kid(a)
    for i in range(8):
        shape(a, (i * 0.62, 0), SHAPES[i % 4], s=0.48)
    a.label((8 * 0.62 - 0.1, 0), "\\dots", pos="center")
    a.caption = "shapes"
    kid(b)
    s = 0.55
    for m in range(1, 13):
        tile(b, (m - 1) * s, 0, kind(m), s=s)
    b.rounded_rect(5 * s - 0.08, -0.12, 8 * s + 0.03, s + 0.07, 0.05, color="ink", width=0.8,
                   fill=tint("muted", 0.8))
    b.caption = "tiles under a card"
