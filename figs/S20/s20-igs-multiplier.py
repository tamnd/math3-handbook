"""S20, Chapter 11, fig:igs-multiplier (05-igs-money.md).

Rounds of spending for X = 100 000 and c = 0.8, in thousands. (a) Bars of the rounds 100 * 0.8^k for k = 0 to 9.
(b) The same ten rounds stacked in one column, dark and light in turn, with the dashed limit 500 = 100 / (1 - 0.8).
The asserts check that the ten rounds add to 500 (1 - 0.8^10), about 446.
"""
from mhb.figlib import FULL, figure

R = [100 * 0.8 ** k for k in range(10)]
TOTAL10 = sum(R)
assert abs(TOTAL10 - 500 * (1 - 0.8 ** 10)) < 1e-9 and abs(TOTAL10 - 446.3) < 0.1


@figure("s20-igs-multiplier", size=(FULL * 0.9, 2.0), panels=2, share=False, aspect="auto", ratios=(1.6, 1), alt="Left: ten bars for the rounds of spending, 100, 80, 64 and so on, in thousands, each 0.8 times the one before. Right: the same ten rounds stacked in one column, which reaches about 446 thousand, below a dashed line at 500 thousand.")
def multiplier(c1, c2):
    c1.axes(0, 10.6, 0, 110, xlabel="\\text{round}", ylabel="", xticks=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            yticks=[20, 40, 60, 80, 100])
    for k, v in enumerate(R, start=1):
        c1.region([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, v), (k - 0.35, v)], color="accent", k=0.55)
    c2.axes(0, 3, 0, 540, xlabel="", ylabel="", xticks=(), yticks=[100, 200, 300, 400, 500])
    y = 0.0
    for k, v in enumerate(R):
        c2.region([(1, y), (2, y), (2, y + v), (1, y + v)], color="accent", k=0.45 if k % 2 == 0 else 0.8,
                  edge="ink", width=0.4)
        y += v
    c2.path([(0, 500), (3, 500)], color="muted", dash="dashed", width=0.8)
    c2.label((2, y), "446", pos="right", size="footnotesize")
