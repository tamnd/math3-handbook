"""S20, Chapter 2, fig:ari-cups (05-ari-uses.md).

Stacks of 1, 2, 3 and 6 paper cups. One cup is 12 cm tall and each cup on the stack adds 1.5 cm, because the cups
sit inside each other. The heights 12, 13.5, 15 and 19.5 cm are terms of an arithmetic sequence.
"""
from mhb.figlib import FULL, figure

H0, D = 12, 1.5
stacks = [1, 2, 3, 6]
heights = [H0 + (n - 1) * D for n in stacks]
assert heights == [12, 13.5, 15, 19.5]
BW, TW = 5.0, 7.5   # bottom and top width of a cup


@figure("s20-ari-cups", size=(FULL * 0.8, 2.1), alt="Four stacks of paper cups that sit inside each other: 1 cup of height 12 cm, 2 cups of height 13.5 cm, 3 cups of height 15 cm and 6 cups of height 19.5 cm. Each extra cup raises the stack by 1.5 cm.")
def cups(c):
    x0 = 0.0
    for n, h in zip(stacks, heights):
        for k in range(n):
            b = k * D
            cup = [(x0 - BW / 2, b), (x0 + BW / 2, b), (x0 + TW / 2, b + H0), (x0 - TW / 2, b + H0)]
            c.region(cup, color="accent", k=0.88 - 0.04 * k, edge="ink")
        c.label((x0, 0), f"{n}", pos="below", size="footnotesize")
        c.brace((x0 + TW / 2 + 0.4, h), (x0 + TW / 2 + 0.4, 0), f"{h:g}", size="scriptsize")
        x0 += TW + 4.2
    c.text((x0 - 3.0, -1.6), "cups", pos="center", size="footnotesize")
