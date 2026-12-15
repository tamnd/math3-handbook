"""S18, Chapter 5, fig:cmpd-ladder (01-cmpd-yearly.md).

(a) 1000 * 1.05^t for t = 0..3. (b) 1000 * 1.05^(-t) for t = 0..2: 1000, 952.38, 907.03.
"""
from mhb.figlib import FULL, figure

fwd = [1000 * 1.05 ** t for t in range(4)]
back = [1000 / 1.05 ** t for t in range(3)]
assert [round(v, 2) for v in fwd] == [1000, 1050, 1102.5, 1157.63]
assert [round(v, 2) for v in back] == [1000, 952.38, 907.03]


def money(v):
    return f"{v:.2f}".replace(".00", "")


@figure("s18-cmpd-ladder", size=(FULL * 0.95, 1.5), panels=2, alt="Left: four amounts in a row, 1000, 1050, 1102.50 and 1157.63, joined by arrows marked times 1.05, for now and 1, 2 and 3 years later. Right: three amounts, 1000 now, 952.38 one year earlier and 907.03 two years earlier, joined by arrows marked divided by 1.05 that point back in time.")
def ladder(a, b):
    for t, v in enumerate(fwd):
        a.point((t, 0), color="series1")
        a.label((t, 0), money(v), pos="above", size="footnotesize")
        a.label((t, 0), f"t = {t}", pos="below", size="footnotesize")
    for t in range(3):
        a.arrow((t + 0.15, -0.55), (t + 0.85, -0.55), color="series1")
        a.label((t + 0.5, -0.55), r"\times 1.05", pos="below", size="footnotesize", color="series1")
    a.view(-0.4, 3.4, -1.3, 0.6)
    a.caption = "forward"
    for t, v in enumerate(back):
        x = 2 - t
        b.point((x, 0), color="series2")
        b.label((x, 0), money(v), pos="above", size="footnotesize")
        b.label((x, 0), f"t = {-t}", pos="below", size="footnotesize")
    for x in range(2):
        b.arrow((x + 0.85, -0.55), (x + 0.15, -0.55), color="series2")
        b.label((x + 0.5, -0.55), r"\div 1.05", pos="below", size="footnotesize", color="series2")
    b.view(-0.4, 2.4, -1.3, 0.6)
    b.caption = "back"
