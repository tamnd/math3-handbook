"""S10, Chapter 10, fig:pwr-tree. The order of the steps in 3^2 + 2 x (5 - 7): the bracket first, then the
power, then the product, and the sum last. Each box holds one step and its value, and the lines show which values
go into which step."""

from mhb.figlib import FULL, figure, tint

BW, BH = 1.95, 0.42
BOX = {
    "sum": (2.45, 2.2, r"9 + (-4) = 5", "step 4"),
    "pow": (0.95, 1.2, r"3^{2} = 9", "step 2"),
    "mul": (3.95, 1.2, r"2 \times (-2) = -4", "step 3"),
    "br": (3.95, 0.2, r"5 - 7 = -2", "step 1"),
}
EDGES = [("pow", "sum"), ("mul", "sum"), ("br", "mul")]


@figure("s10-pwr-tree", size=(FULL * 0.85, 2.3), alt="A tree of four boxes. At the bottom right, step 1: 5 minus 7 equals minus 2. Above it, step 3: 2 times minus 2 equals minus 4. At the left, step 2: 3 squared equals 9. At the top, step 4: 9 plus minus 4 equals 5.")
def tree(c):
    br = 5 - 7
    pw = 3 ** 2
    mu = 2 * br
    assert (br, pw, mu, pw + mu) == (-2, 9, -4, 5) == (-2, 9, -4, 3 ** 2 + 2 * (5 - 7))
    for a, b in EDGES:
        xa, ya = BOX[a][:2]
        xb, yb = BOX[b][:2]
        c.path([(xa, ya + BH / 2), (xb, yb - BH / 2)], color="muted", width=0.7)
    for x, y, s, tag in BOX.values():
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, r=0.1, color="accent", width=0.9,
                       fill=tint("accent", 0.85))
        c.label((x, y), s, pos="center", size="small")
        c.text((x - BW / 2 - 0.05, y), tag, pos="left", size="footnotesize")
