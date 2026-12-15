"""S18, Chapter 6, fig:enum-graphs (04-enum-natural-exp.md).

(a) y = 2^x, e^x, 3^x for x in [-2, 2]. (b) A zoom near (0, 1), x in [-0.3, 0.3], with the lines through (0, 1) of
slopes ln 2, 1 and ln 3 (dashed).
"""
import math

from mhb.figlib import FULL, figure

BASES = [(2, "2^x"), (math.e, "e^x"), (3, "3^x")]
assert round(math.log(2), 2) == 0.69 and round(math.log(3), 2) == 1.10
assert 2 ** 1.5 < math.e ** 1.5 < 3 ** 1.5 and 3 ** -1.5 < math.e ** -1.5 < 2 ** -1.5
# in the zoom, each curve stays within 0.07 of its line
assert all(abs(b ** x - (1 + math.log(b) * x)) < 0.07 for b, _ in BASES for x in (-0.3, 0.3))


@figure("s18-enum-graphs", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt="Left: the curves y = 2 to the x, e to the x and 3 to the x for x from -2 to 2. All three pass through (0, 1); for positive x the curve for e lies between the other two, and for negative x the order turns round. Right: a close view near (0, 1), where each curve almost lies on a dashed straight line, with slopes about 0.69, 1 and 1.10.")
def fig(a, b):
    a.axes(-2, 2.1, 0, 8.5, xlabel=r"x", ylabel=r"y", xticks=[-2, -1, 1, 2], yticks=[2, 4, 6, 8])
    for i, (base, name) in enumerate(BASES):
        x1 = min(2.0, math.log(8.5) / math.log(base))
        a.function(lambda x, base=base: base ** x, -2, x1, color=f"series{i + 1}")
        a.label((x1, base ** x1), name, pos="left" if i == 2 else "right", color=f"series{i + 1}", size="footnotesize")
    a.point((0, 1))
    a.caption = "three exponential functions"
    b.axes(-0.3, 0.32, 0.6, 1.4, xlabel=r"x", ylabel=r"y", origin=(-0.3, 0.6), zero="",
           xticks=[-0.3, -0.15, 0, 0.15, 0.3], xticklabels=["-0.3", "", "0", "", "0.3"], yticks=[0.8, 1, 1.2, 1.4])
    for i, (base, name) in enumerate(BASES):
        s = math.log(base)
        b.function(lambda x, s=s: 1 + s * x, -0.3, 0.3, color="muted", dash="dashed")
        b.function(lambda x, base=base: base ** x, -0.3, 0.3, color=f"series{i + 1}")
        b.label((0.3, base ** 0.3), name, pos=["right", "below right", "above right"][i], color=f"series{i + 1}",
                size="footnotesize")
    b.point((0, 1))
    b.caption = r"near $(0, 1)$"
