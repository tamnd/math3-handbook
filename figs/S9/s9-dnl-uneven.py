"""S9, Chapter 5, fig:dnl-uneven. A double number line and a drawing that is not one. (a) 2 h for every 10 km: 0 under
0 and equal steps, so 4 h line up with 20 km. (b) The same numbers with 0 not under 0 and with uneven gaps: the pairs
on one vertical line are not in one ratio."""

from mhb.figlib import FULL, figure
from _s9 import double_line

H = [0, 2, 4, 6]
KM = [0, 10, 20, 30]


def raw_line(c, xs, labels, y, name):
    c.path([(0, y), (6.6, y)], color="ink", width=0.6, arrow="->")
    c.text((-0.25, y), name, pos="left", size="normalsize")
    for x, lab in zip(xs, labels):
        c.path([(x, y - 0.12), (x, y + 0.12)], color="ink", width=0.6)
        c.label((x, y), lab, pos="above" if y > 0 else "below", gap=4.5)


@figure("s9-dnl-uneven", size=(FULL, 1.3), panels=2, share=True, alt="Left: a double number line of hours and kilometres with equal steps. Right: the same numbers with the kilometre ticks at uneven places and 0 not under 0.")
def uneven(a, b):
    double_line(a, H, KM, length=6.0, names=("h", "km"), marked=(2,))
    a.caption = "a double number line"
    raw_line(b, [0, 2, 4, 6], ["0", "2", "4", "6"], 0.65, "h")
    raw_line(b, [0.9, 2.5, 3.4, 6.2], ["0", "10", "20", "30"], -0.65, "km")
    b.caption = "not a double number line"
