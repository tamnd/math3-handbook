"""S9, Chapter 10, fig:scl-opening. Mai's bedroom at 1 : 50: the room is 8 cm by 6 cm on the plan, 4 m by 3 m in
the room; the bed is 4 cm by 2 cm, 2 m by 1 m."""

from mhb.figlib import FULL, figure, tint
from s9kit_scl import rect

N = 50


@figure("s9-scl-opening", size=(FULL, 2.6), alt="A plan of a room 8 cm by 6 cm with a bed 4 cm by 2 cm in one corner. Beside it: 1 cm on the plan is 50 cm in the room, so the room is 4 m by 3 m and the bed is 2 m by 1 m.")
def opening(c):
    assert 8 * N == 400 and 6 * N == 300 and 4 * N == 200 and 2 * N == 100
    rect(c, 0, 0, 8, 6, "8 cm", "6 cm", width=1.2)
    rect(c, 4, 4, 4, 2, fill=tint("accent", 0.7))
    c.text((6, 5), "bed", pos="center", size="small")
    c.text((6, 3.6), "4 cm by 2 cm", pos="center", size="footnotesize")
    c.polygon([(0, 2.6), (0, 3.9), (0.25, 3.9), (0.25, 2.6)], fill="white", color="ink", width=0.5)
    c.text((0.35, 3.25), "window", pos="right", size="footnotesize")
    c.path([(2.5, 0), (3.5, 0)], color="white", width=2.4)
    c.arc((2.5, 0), 1.0, 0, 90, color="muted", width=0.5, dash="dashed")
    c.path([(2.5, 0), (2.5, 1.0)], color="ink", width=0.8)
    c.text((3.0, 0.15), "door", pos="above right", size="footnotesize")
    x = 9.6
    c.text((x, 5.4), "scale $1 : 50$", pos="right", size="normalsize")
    c.text((x, 4.5), "1 cm on the plan is 50 cm in the room", pos="right", size="small")
    c.text((x, 3.4), "room: $8 \\times 50 = 400$ cm, $6 \\times 50 = 300$ cm", pos="right", size="small")
    c.text((x, 2.7), "so 4 m by 3 m", pos="right", size="small", color="accent")
    c.text((x, 1.6), "bed: $4 \\times 50 = 200$ cm, $2 \\times 50 = 100$ cm", pos="right", size="small")
    c.text((x, 0.9), "so 2 m by 1 m", pos="right", size="small", color="accent")
