"""S15, Chapter 8, fig:qf-methods (04-qf-choosing.md).

A flow chart for ax^2 + bx + c = 0: four questions in a column (b = 0? c = 0? factors quickly? b even?). A yes leads
right to a fast method; a no leads down to the next question; the last no leads to the quadratic formula.
"""
from mhb.figlib import FULL, figure, style

ROWS = [
    ("$b = 0$?", r"x^2 = -\frac{c}{a}"),
    ("$c = 0$?", r"x(ax + b) = 0"),
    ("factors quickly?", "zero-product property"),
    ("$b$ even?", r"x = \frac{-b' \pm \sqrt{D'}}{a}"),
]
assert len(ROWS) == 4
DY, QW, MW, H, MX = 0.95, 2.4, 3.0, 0.5, 3.2


def box(c, x, y, w, h, k):
    c.region([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], color="accent", k=k, edge=None)
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color="accent", width=style.VECTOR)


@figure("s15-qf-methods", size=(FULL, 3.6), alt="A flow chart. At the top a box holds ax squared + bx + c = 0. Below it a column of four question boxes: b = 0?, c = 0?, factors quickly?, b even?. From each question an arrow marked yes leads right to a method: x squared = -c/a; x(ax + b) = 0; the zero-product property; the reduced formula. Arrows marked no lead down to the next question, and from the last one to the quadratic formula at the bottom.")
def methods(c):
    box(c, 0, DY, 3.0, H, 0.75)
    c.label((0, DY), "ax^2 + bx + c = 0", pos="center", size="small")
    c.path([(0, DY - H / 2), (0, H / 2)], arrow="->")
    for i, (q, m) in enumerate(ROWS):
        y = -i * DY
        box(c, 0, y, QW, H, 0.93)
        c.text((0, y), q, size="footnotesize")
        box(c, MX, y, MW, H, 0.85)
        if m.startswith("zero"):
            c.text((MX, y), m, size="footnotesize")
        else:
            c.label((MX, y), m, pos="center", size="footnotesize")
        c.path([(QW / 2, y), (MX - MW / 2, y)], arrow="->")
        c.text(((QW / 2 + MX - MW / 2) / 2, y), "yes", pos="above", size="scriptsize", color="muted")
        c.path([(0, y - H / 2), (0, y - DY + H / 2)], arrow="->")
        c.text((0.08, y - DY / 2), "no", pos="right", size="scriptsize", color="muted")
    y = -len(ROWS) * DY - 0.15
    box(c, 0, y, 3.4, H + 0.3, 0.75)
    c.label((0, y), r"x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a}", pos="center", size="footnotesize")
