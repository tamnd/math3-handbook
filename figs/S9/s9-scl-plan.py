"""S9, Chapter 10, fig:scl-plan. A classroom 9 m by 6 m at 1 : 100: 9 cm by 6 cm, a door of 1 cm and a board of
3 cm."""

from mhb.figlib import FULL, figure, tint
from s9kit_scl import rect

N = 100


@figure("s9-scl-plan", size=(FULL, 2.4), alt="A plan of a classroom 9 cm by 6 cm. A board 3 cm long is on the top wall and a door 1 cm wide is in the bottom wall. Beside it: at 1 to 100, 1 cm on the plan is 1 m, so the room is 9 m by 6 m.")
def plan(c):
    assert 9 * N == 900 and 6 * N == 600
    rect(c, 0, 0, 9, 6, "9 cm", "6 cm", width=1.2)
    c.path([(3, 5.88), (6, 5.88)], color="accent", width=3.0)
    c.text((4.5, 5.6), "board 3 cm", pos="below", size="footnotesize", color="accent")
    c.path([(7, 0), (8, 0)], color="white", width=2.4)
    c.arc((7, 0), 1.0, 0, 90, color="muted", width=0.5, dash="dashed")
    c.path([(7, 0), (7, 1.0)], color="ink", width=0.8)
    c.text((7.5, 1.1), "door 1 cm", pos="above", size="footnotesize")
    for i in range(3):
        for j in range(2):
            x, y = 1.3 + 2.2 * i, 2.0 + 1.5 * j
            c.polygon([(x, y), (x + 1.4, y), (x + 1.4, y + 0.6), (x, y + 0.6)], fill=tint("accent", 0.8),
                      color="ink", width=0.5)
    c.text((4.5, 1.4), "tables", pos="center", size="footnotesize")
    x = 10.2
    c.text((x, 5.0), "scale $1 : 100$", pos="right", size="normalsize")
    c.text((x, 4.1), "1 cm on the plan is 100 cm, which is 1 m", pos="right", size="small")
    c.text((x, 3.0), "room: 9 m by 6 m", pos="right", size="small", color="accent")
    c.text((x, 2.3), "board: 3 m, door: 1 m", pos="right", size="small", color="accent")
