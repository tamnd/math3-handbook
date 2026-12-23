"""T3, Chapter 11, fig:anbv-ranges. The conductors r on a logarithmic scale and the tool for each range. The place of the
power of log x is chosen by hand, the places 1/3 and 1/2 of the exponents are true."""

from mhb.figlib import FULL, figure

END, LOGS, THIRD, HALF = 0.62, 0.13, 1 / 3, 1 / 2
assert 0 < LOGS < THIRD < HALF < END
ALT = ("A line with marks at 1, a power of log x, x to the 1/3 and the root of x. Over the first part stands Siegel and "
       "Walfisz, over the second and the third part the mean value, with the lengths U = x to the 1/3 and U = x to the 2/3 over r. "
       "The part beyond the root of x is dashed and has the words no gain.")


@figure("t3-anbv-ranges", size=(FULL, 1.25), aspect="auto", alt=ALT)
def ranges(c):
    c.view(-0.02, 0.66, -1.3, 2.3)
    for a, b, color, first, second in (
            (0, LOGS, "series2", r"\text{Siegel, Walfisz}", r"\text{each } \chi"),
            (LOGS, THIRD, "series1", r"\text{mean value}", "U = x^{1/3}"),
            (THIRD, HALF, "series3", r"\text{mean value}", "U = x^{2/3}/r")):
        c.region([(a, 0), (b, 0), (b, 0.3), (a, 0.3)], color=color, k=0.8)
        c.segment((a, 0), (b, 0), color=color, width=2.0)
        c.label(((a + b) / 2, 1.75), first, pos="center", size="footnotesize", gap=0)
        c.label(((a + b) / 2, 0.85), second, pos="center", size="footnotesize", gap=0)
    c.arrow((HALF, 0), (END, 0), color="ink", width=0.5)
    c.label(((HALF + END) / 2, 0.85), r"\text{no gain}", pos="center", size="footnotesize", gap=0)
    c.label((END, 0), "r", pos="right", size="footnotesize")
    for u, name in ((0, "1"), (LOGS, r"(\log x)^{A + 5}"), (THIRD, "x^{1/3}"), (HALF, "x^{1/2}")):
        c.tick((u, 0), (0, 1), length=6)
        c.label((u, 0), name, pos="below", size="footnotesize", gap=5)
