"""C9, Chapter 1, fig:secd-negligible. Three functions of n on a logarithmic scale.

The curves are log2 of 2^-n, of 2^-sqrt(n) and of n^-10. The program asserts where the two negligible functions
fall under n^-10 for good: at n = 59 and at n = 20520. The scale of n is logarithmic too.
"""

from math import log2, sqrt

from mhb.figlib import figure, style


def last(f, top):
    """One more than the last n below top with f(n) <= 10 log2 n."""
    return max(n for n in range(2, top) if f(n) <= 10 * log2(n)) + 1


assert last(lambda n: n, 10 ** 4) == 59
assert last(sqrt, 10 ** 6) == 20520

XS = [k / 20 for k in range(0, 341)]            # log2 n from 0 to 17
CUT = -300

ALT = ("Three falling curves over n from 1 to more than one hundred thousand, both scales logarithmic. The line n to "
       "the minus 10 falls evenly. The curve 2 to the minus n falls under it at n = 59 and drops out of the picture. "
       "The curve 2 to the minus square root of n stays above it for a long time and crosses it at n = 20520.")


@figure("c9-secd-negligible", size=(4.8, 2.6), aspect="auto", alt=ALT)
def negligible(c):
    c.axes(0, 17.5, CUT, 16, xlabel="n", ylabel="", xticks=(0, 4, 8, 12, 16),
           xticklabels=("1", "2^4", "2^8", "2^{12}", "2^{16}"), yticks=(-300, -200, -100, 0),
           yticklabels=("2^{-300}", "2^{-200}", "2^{-100}", "1"), origin=(0, CUT), zero="", over=0.0)
    c.path([(x, -10 * x) for x in XS], color="series1", width=style.CURVE)
    c.path([(x, -(2 ** x)) for x in XS if 2 ** x <= -CUT], color="series2", width=style.CURVE, dash="dashed")
    c.path([(x, -(2 ** (x / 2))) for x in XS if 2 ** (x / 2) <= -CUT], color="series3", width=style.CURVE,
           dash="dotted")
    c.point((log2(59), -10 * log2(59)), color="ink")
    c.point((log2(20520), -10 * log2(20520)), color="ink")
    c.label((log2(59), -10 * log2(59)), "59", pos="below left", size="footnotesize")
    c.label((log2(20520), -10 * log2(20520)), "20520", pos="above right", size="footnotesize")
    c.label((10.6, -106), "n^{-10}", pos="below left", color="series1", size="footnotesize")
    c.label((7.75, -215), "2^{-n}", pos="left", color="series2", size="footnotesize")
    c.label((11.0, -45), r"2^{-\sqrt{n}}", pos="above", color="series3", size="footnotesize", gap=5)
