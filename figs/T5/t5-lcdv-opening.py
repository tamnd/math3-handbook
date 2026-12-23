"""T5, Chapter 4, fig:lcdv-opening. The discs 1 + 5^n Z_5 as nested frames, with the numbers 6^(5^n).

The program computes the exact order of 6^(5^n) - 1 at 5 and puts each number between two frames.
"""

from mhb.figlib import FULL, figure, tint

TOP = 5


def order(x):
    v = 0
    while x % 5 == 0:
        x, v = x // 5, v + 1
    return v


LEVEL = [order(6 ** 5 ** n - 1) for n in range(4)]
assert LEVEL == [1, 2, 3, 4]
NAMES = {level: "6" + (rf"^{{{5 ** n}}}" if n else "") for n, level in enumerate(LEVEL)}

ALT = ("Six nested frames for the discs of level 0 to 5 around 1, the largest one outside. The number 1 is in the "
       "innermost frame. The number 6 is between the frames of level 1 and 2, its fifth power between 2 and 3, its "
       "25th power between 3 and 4, and its 125th power between 4 and 5.")


@figure("t5-lcdv-opening", size=(FULL, 1.75), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.7, 12.0, -1.55, 1.55)
    right = [2.0 * (TOP - n) + 1.7 for n in range(TOP + 1)]
    for n in range(TOP + 1):
        d = 0.12 * (TOP - n)
        c.rounded_rect(-d, -0.8 - d, right[n], 0.8 + d, 0.15, color="accent", width=0.9,
                       fill=tint("accent", 0.95 - 0.09 * n))
    for n in range(TOP + 1):
        x = right[n] - 0.98 if n < TOP else 0.85
        name = r"\mathbb{Z}_5" if n == 0 else r"1 + 5" + (rf"^{n}" if n > 1 else "") + r"\mathbb{Z}_5"
        c.label((x, 0.45), name, pos="center", size="scriptsize", color="muted")
        if n in NAMES or n == TOP:
            c.point((x, -0.05), color="ink", r=2.2)
            c.label((x, -0.12), NAMES.get(n, "1"), pos="below", size="footnotesize")
