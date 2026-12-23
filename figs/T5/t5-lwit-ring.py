"""T5, Chapter 9, fig:lwit-ring. The ideals V^n W(A) as nested boxes with their quotients."""

from mhb.figlib import FULL, figure, tint

NAMES = ["W(A)", "VW(A)", "V^2W(A)", "V^3W(A)"]
QUOTIENTS = [f"W_{n}(A)" for n in range(1, len(NAMES))]
assert len(QUOTIENTS) == 3

ALT = ("Four nested boxes for W(A), VW(A), V^2 W(A) and V^3 W(A), each inside the one before and on its right side. "
       "The strip between two boxes has the name A. Below, three brackets start at the left side and end where the "
       "boxes for n = 1, 2, 3 start. They have the names W_1(A), W_2(A) and W_3(A).")

STEP = 2.7


@figure("t5-lwit-ring", size=(FULL, 2.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.3, 14.3, -3.1, 4.4)
    for n, name in enumerate(NAMES):
        x0, dy = STEP * n, 0.42 * n
        c.rounded_rect(x0, dy, 14 - 0.15 * n, 4.2 - 0.62 * n - (0.1 if n else 0), 0.15, color="accent", width=1.0,
                       fill=tint("accent", 0.94 - 0.13 * n))
        c.label((x0 + 0.2, 3.75 - 0.72 * n), name, pos="right", size="footnotesize")
        if n < 3:
            c.label((x0 + STEP / 2, 1.05), "A", pos="center", size="small", color="accent")
    for n, name in enumerate(QUOTIENTS, 1):
        y, x1 = -0.75 * n + 0.1, STEP * n
        c.segment((0, y), (x1, y), color="ink", width=0.9)
        for x in (0, x1):
            c.segment((x, y - 0.14), (x, y + 0.14), color="ink", width=0.9)
        c.label((x1 + 0.15, y), name, pos="right", size="footnotesize")
