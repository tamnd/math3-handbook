"""S18, Chapter 6, fig:enum-steps (01-enum-more-often.md).

The amount of one coin during the year at 100 %, with the interest added n = 1, 2, 4, 12 times: a step graph that
multiplies by 1 + 1/n at each time k/n.
"""
from mhb.figlib import FULL, figure

NS = [1, 2, 4, 12]
final = {n: (1 + 1 / n) ** n for n in NS}
assert [round(final[n], 3) for n in NS] == [2.0, 2.25, 2.441, 2.613]
DASH = ["solid", "dashed", "dotted", "dash dot"]


def steps(n):
    v, out = 1.0, [(0, 1.0)]
    for k in range(1, n + 1):
        out.append((k / n, v))
        v *= 1 + 1 / n
        out.append((k / n, v))
    return out


assert abs(steps(12)[-1][1] - final[12]) < 1e-12


@figure("s18-enum-steps", size=(FULL * 0.85, 2.4), aspect="auto", alt="Four step graphs over one year, all starting at 1. With one payment the amount stays at 1 and jumps to 2 at the end. With 2, 4 and 12 payments the steps are smaller and more frequent, and the graphs end at 2.25, 2.441 and 2.613.")
def fig(c):
    c.axes(0, 1.12, 0, 2.8, xlabel=r"t", ylabel=r"\text{amount}", xticks=[0.25, 0.5, 0.75, 1],
           xticklabels=["0.25", "0.5", "0.75", "1"], yticks=[1, 2])
    for i, n in enumerate(NS):
        c.path(steps(n), color=f"series{i + 1}", dash=DASH[i], width=1.0)
        c.label((1, final[n]), (f"n = {n}\\text{{:}}\\ " + f"{final[n]:.3f}".rstrip("0").rstrip(".")), pos="right",
                size="scriptsize", color=f"series{i + 1}")
