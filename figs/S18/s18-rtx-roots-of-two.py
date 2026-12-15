"""S18, Chapter 2, fig:rtx-roots-of-two (04-rtx-unit-fractions.md).

Bars of height 2^(1/n) for n = 1, ..., 12. Each bar is lower than the one before, and all are above the line y = 1.
"""
from mhb.figlib import FULL, figure, tint

N = 12
H = [2 ** (1 / n) for n in range(1, N + 1)]
assert all(H[i] > H[i + 1] > 1 for i in range(N - 1))
assert abs(H[11] - 1.0595) < 1e-4


@figure("s18-rtx-roots-of-two", size=(FULL, 2.3), aspect="auto", alt="Twelve bars for n from 1 to 12 with heights 2 to the power 1 over n. The first bar has height 2, the second about 1.41, the third about 1.26, and the bars keep getting lower while staying above the dashed line at height 1.")
def roots_of_two(c):
    c.axes(0, 12.8, 0, 2.3, xticks=list(range(1, N + 1)), yticks=[1, 2], xlabel="n", ylabel="")
    for n, h in enumerate(H, start=1):
        c.polygon([(n - 0.3, 0), (n + 0.3, 0), (n + 0.3, h), (n - 0.3, h)], fill=tint("accent", 0.6), color="accent")
    c.segment((0, 1), (12.6, 1), color="ink", dash="dashed")
    c.label((1, 2), "2", pos="above", size="footnotesize")
    c.label((2, H[1]), r"\sqrt{2}", pos="above", size="footnotesize")
    c.label((3, H[2]), r"\sqrt[3]{2}", pos="above", size="footnotesize")
    c.label((12, H[11]), r"\sqrt[12]{2}", pos="above", size="footnotesize")
