"""S8, front matter, fig:s8-ready. Pictures for the test "Are you ready?": (a) a bar graph of the pets of a class,
dog 8, cat 6, fish 3, bird 5; (b) a line graph of the height of a plant, 1, 3, 5, 9 and 11 cm on days 0, 2, 4, 6
and 8; (c) a rectangle 6 squares long and 4 squares wide on square paper.

Method: the answers of questions 7, 8 and 13 are computed here from the same numbers and checked.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s8kit_front import FILL, check

PETS = {"dog": 8, "cat": 6, "fish": 3, "bird": 5}
DAYS = [0, 2, 4, 6, 8]
HEIGHT = [1, 3, 5, 9, 11]
W, H = 6, 4


def axes_up(c, x1, ymax, ystep, sy, size="normalsize"):
    for y in range(0, ymax + 1, ystep):
        c.segment((0, y * sy), (x1, y * sy), color="light", width=0.4)
        c.label((0, y * sy), str(y), pos="left", size=size, gap=3)
    c.arrow((0, 0), (0, ymax * sy + 0.45), width=0.6)
    c.segment((0, 0), (x1, 0), color="ink", width=0.6)


ALT = ("Three panels. (a) A bar graph, scale 0 to 10: dog 8, cat 6, fish 3, bird 5. (b) A line graph of height in "
       "cm, 0 to 12, against day, 0 to 8: dots at day 0, 1 cm; day 2, 3 cm; day 4, 5 cm; day 6, 9 cm; day 8, 11 cm. "
       "(c) A shaded rectangle on squared paper, 6 squares long and 4 squares high.")


@figure("s8-ready-pictures", size=(FULL, 2.2), panels=3, ratios=(1.1, 1.15, 1.0), share=False, alt=ALT)
def ready(bars, line, rect):
    kid(bars)
    sy = 0.3
    axes_up(bars, 4.2, 10, 2, sy)
    for i, (name, n) in enumerate(PETS.items()):
        x = 0.55 + i * 0.95
        bars.polygon([(x, 0), (x + 0.6, 0), (x + 0.6, n * sy), (x, n * sy)], color="ink", width=0.6, fill=FILL)
        bars.text((x + 0.3, -0.05), name, pos="below", size="normalsize")
    check("cats", PETS["cat"], 6)
    check("dogs more than fish", PETS["dog"] - PETS["fish"], 5)
    bars.caption = "pets of class 5A"

    kid(line)
    sx, sy = 0.45, 0.24
    for d in range(0, 9):
        line.segment((d * sx, 0), (d * sx, 12 * sy), color="light", width=0.4)
    axes_up(line, 8 * sx + 0.1, 12, 2, sy)
    line.arrow((0, 0), (8 * sx + 0.45, 0), width=0.6)
    for d in DAYS:
        line.label((d * sx, 0), str(d), pos="below", size="normalsize", gap=3)
    pts = [(d * sx, h * sy) for d, h in zip(DAYS, HEIGHT)]
    line.path(pts, color="accent", width=1.2)
    for p in pts:
        line.point(p, color="accent", r=2.3)
    line.text((4 * sx, -0.45), "day", pos="below", size="normalsize")
    line.text((0.1, 12 * sy + 0.45), "cm", pos="right", size="normalsize")
    grow = [b - a for a, b in zip(HEIGHT, HEIGHT[1:])]
    check("day 6", HEIGHT[DAYS.index(6)], 9)
    check("most growth", (DAYS[grow.index(max(grow))], max(grow)), (4, 4))
    line.caption = "height of a plant"

    kid(rect)
    u = 0.42
    for x in range(W + 3):
        rect.segment((x * u - u, -u), (x * u - u, (H + 1) * u), color="light", width=0.4)
    for y in range(-1, H + 2):
        rect.segment((-u, y * u), ((W + 1) * u, y * u), color="light", width=0.4)
    rect.polygon([(0, 0), (W * u, 0), (W * u, H * u), (0, H * u)], color="ink", width=1.0, fill=FILL)
    for x in range(1, W):
        rect.segment((x * u, 0), (x * u, H * u), color="ink", width=0.35)
    for y in range(1, H):
        rect.segment((0, y * u), (W * u, y * u), color="ink", width=0.35)
    check("perimeter", 2 * (W + H), 20)
    check("area", W * H, 24)
    rect.caption = "a rectangle"
