"""S18, Chapter 7, fig:logd-digits (03-logd-common-natural.md).

The number of digits of n against log n: a staircase that jumps by 1 at log n = 1, 2, 3, 4 (n = 10, ..., 10 000).
"""
from mhb.figlib import FULL, figure


def digits(n):
    return len(str(n))


assert [digits(10 ** k - 1) for k in range(1, 5)] == [1, 2, 3, 4]
assert [digits(10 ** k) for k in range(5)] == [1, 2, 3, 4, 5]


@figure("s18-logd-digits", size=(FULL * 0.8, 1.8), aspect="auto", alt="A staircase. The horizontal axis is log n from 0 to 5, the vertical axis is the number of digits from 0 to 5. The value is 1 from 0 up to 1, 2 from 1 up to 2, and so on, with a filled dot at the left end of each step and a hollow dot at the right end. Above the jumps the numbers n = 10, 100, 1000 and 10 000 are written.")
def fig(c):
    c.axes(0, 5.2, 0, 5.6, xlabel=r"\log n", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 3, 4, 5])
    c.text((0, 5.95), "digits", pos="above", size="footnotesize")
    for k in range(5):
        c.segment((k, k + 1), (k + 1, k + 1), color="accent", width=1.4)
        c.point((k, k + 1), color="accent")
        c.point((k + 1, k + 1), color="accent", hollow=True)
        if k >= 1:
            c.segment((k, 0), (k, k + 1), color="light", dash="dotted")
            c.label((k, k + 1), f"n = {10 ** k:,}".replace(",", r"\,"), pos="above left", size="scriptsize",
                    color="muted")
