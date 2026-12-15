"""S18, Chapter 2, fig:rtx-root-root (03-rtx-root-rules.md).

Machines in a row. (a) 81 -> square root -> 9 -> square root -> 3, and 81 -> fourth root -> 3.
(b) 64 -> cube root -> 4 -> square root -> 2, and 64 -> sixth root -> 2.
"""
from mhb.figlib import FULL, figure, tint

assert 9 ** 2 == 81 and 3 ** 2 == 9 and 3 ** 4 == 81
assert 4 ** 3 == 64 and 2 ** 2 == 4 and 2 ** 6 == 64

ROWS = {
    "a": [(["81", "9", "3"], [r"\sqrt{\phantom{x}}", r"\sqrt{\phantom{x}}"]), (["81", "3"], [r"\sqrt[4]{\phantom{x}}"])],
    "b": [(["64", "4", "2"], [r"\sqrt[3]{\phantom{x}}", r"\sqrt{\phantom{x}}"]), (["64", "2"], [r"\sqrt[6]{\phantom{x}}"])],
}
L = 5.0  # the length of a row


def row(c, y, nums, machines):
    k = len(machines)
    xs = [i * L / k for i in range(k + 1)]
    for x, t in zip(xs, nums):
        c.label((x, y), t, pos="center")
    for i, m in enumerate(machines):
        mid = (xs[i] + xs[i + 1]) / 2
        w = 0.55
        c.rounded_rect(mid - w, y - 0.28, mid + w, y + 0.28, 0.1, fill=tint("accent", 0.8), color="accent")
        c.label((mid, y), m, pos="center")
        c.arrow((xs[i] + 0.3, y), (mid - w - 0.05, y), color="muted")
        c.arrow((mid + w + 0.05, y), (xs[i + 1] - 0.3, y), color="muted")


@figure("s18-rtx-root-root", size=(FULL, 1.6), panels=2, share=True, aspect="equal", alt="Left: 81 goes through a square root machine to 9, then through a second square root machine to 3; below, 81 goes through one fourth root machine to 3. Right: 64 goes through a cube root machine to 4 and a square root machine to 2; below, 64 goes through one sixth root machine to 2.")
def root_root(a, b):
    for c, key in ((a, "a"), (b, "b")):
        (n1, m1), (n2, m2) = ROWS[key]
        row(c, 0.9, n1, m1)
        row(c, 0, n2, m2)
    a.caption = "two square roots make a fourth root"
    b.caption = "a cube root, then a square root, make a sixth root"
