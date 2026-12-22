"""D5, Chapter 12, fig:expc-flip. The number of unsatisfied checks after each flip, for two runs on G_1000.

TRACE[e] is the first run with e random errors. TestSuccess of examples/D5/expander prints these lists.
"""

from mhb.figlib import FULL, figure

TRACE = {
    25: [
        87, 86, 85, 84, 83, 80, 79, 78, 77, 76, 75, 74, 71, 70, 69, 68, 67, 64, 63, 62, 59, 58, 57, 56, 55, 50,
        49, 48, 47, 46, 43, 40, 37, 36, 35, 34, 33, 30, 29, 28, 27, 26, 25, 22, 21, 18, 15, 14, 11, 8, 5, 0],
    50: [
        180, 179, 176, 175, 174, 171, 168, 167, 166, 161, 158, 157, 154, 153, 148, 147, 142, 139, 136, 135, 134,
        133, 128, 127, 124, 123, 122, 121, 120, 119, 118, 117, 114, 111, 110, 109, 104, 103, 100, 99, 98, 97,
        96, 95, 92, 91, 90, 89, 88, 87, 86, 85, 84, 83, 82, 81, 80, 79, 78, 77, 76, 75, 74, 73, 72, 71, 70, 69,
        68, 67, 66, 65, 64, 63, 62, 61, 60, 59, 58, 57, 56, 55, 54, 53, 52, 51, 50],
}
assert TRACE[25][0] == 87 and TRACE[25][-1] == 0 and len(TRACE[25]) - 1 == 51
assert TRACE[50][0] == 180 and TRACE[50][-1] == 50
assert all(a > b for t in TRACE.values() for a, b in zip(t, t[1:]))

ALT = ("Two falling chains of points over the number of flips. The lower one starts at 87 and ends at 0 after 51 flips. The "
       "upper one starts at 180 and ends at 50 after 86 flips.")
assert len(TRACE[50]) - 1 == 86


@figure("d5-expc-flip", size=(FULL, 2.5), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 95, 0, 185, xlabel="", ylabel="", xticks=[0, 20, 40, 60, 80], yticks=[0, 50, 100, 150], over=0)
    for (e, t), col in zip(TRACE.items(), ("series1", "series2")):
        c.curve(list(enumerate(t)), color=col, width=1.0)
        c.point((len(t) - 1, t[-1]), r=2.2, color=col, hollow=e == 50)
    c.text((24, 42), "25 errors", pos="left", size="footnotesize", color="series1")
    c.text((40, 135), "50 errors", pos="right", size="footnotesize", color="series2")
    c.text((95, 3), "flips", pos="above left", size="footnotesize", color="muted")
    c.text((3, 188), "unsatisfied checks", pos="right", size="footnotesize", color="muted")
