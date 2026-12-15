"""S15, Chapter 1, fig:exp-signs.

The points (n, (-2)^n) for n = 1 to 5: -2, 4, -8, 16, -32. The heights are drawn at the scale 1 unit = 8, so the
picture fits; the tick labels give the true values. Even exponents give points above the axis, odd ones below.
"""
from mhb.figlib import WIDE, figure, style

VALUES = [(-2) ** n for n in range(1, 6)]
assert VALUES == [-2, 4, -8, 16, -32]
assert all((v > 0) == (n % 2 == 0) for n, v in enumerate(VALUES, start=1))
K = 8.0   # one unit of height stands for 8


@figure("s15-exp-signs", size=(WIDE, 2.9), alt="Five points: for n = 1, 3 and 5 they lie below the horizontal axis at -2, -8 and -32; for n = 2 and 4 they lie above it at 4 and 16.")
def signs(c):
    c.axes(0, 5.6, -4.2, 2.4, xlabel="n", ylabel="", xticks=range(1, 6),
           yticks=[-4, -2, 2], yticklabels=["-32", "-16", "16"], grid=True)
    for n, v in enumerate(VALUES, start=1):
        y = v / K
        c.segment((n, 0), (n, y), color="muted", width=style.CONSTR, dash="dashed")
        c.point((n, y), f"{v}", pos="right" if v < 0 else "above right", color="accent", r=2.2,
                size="footnotesize")
    c.label((0.2, 2.75), "(-2)^n", pos="right", size="footnotesize")
