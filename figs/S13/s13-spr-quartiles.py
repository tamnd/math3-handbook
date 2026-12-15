"""S13, Chapter 4, fig:spr-quartiles. The quartiles of data in order: (a) 11 values, the median is left out of both
halves; (b) 10 values, the halves have 5 values each. The lower quartile is the median of the lower half, and the
upper quartile the median of the upper half."""

from mhb.figlib import FULL, figure
from _s13 import five, nf, table
from spr_data import EVEN10, ODD11

CW = 0.38


@figure("s13-spr-quartiles", size=(FULL, 2.0), alt="Two rows of numbers in order. (a) 3, 5, 6, 8, 9, 10, 12, 13, 15, 18, 20: the median 10 is shaded dark, and the values 6 and 15 are shaded as the lower and the upper quartile. (b) 2, 4, 5, 7, 8, 10, 11, 13, 14, 17: the median is 9, between 8 and 10; the lower quartile is 5 and the upper quartile is 13.")
def quart(c):
    for i, (data, name) in enumerate([(ODD11, "(a)"), (EVEN10, "(b)")]):
        s = sorted(data)
        n = len(s)
        lo, q1, md, q3, hi = five(s)
        y = 1.55 - i * 0.95
        if n % 2:
            shade = {(0, n // 2), (0, (n // 2) // 2), (0, n // 2 + 1 + (n // 2) // 2)}
        else:
            h = n // 2
            shade = {(0, h // 2), (0, h + h // 2)}
        table(c, [[str(v) for v in s]], at=(0.45, y), cw=CW, rh=0.3, head=False, shade=shade, size="small")
        c.text((0.35, y - 0.15), name, pos="left", size="footnotesize")
        xs = lambda j: 0.45 + (j + 0.5) * CW
        qpos = {"Q1": (n // 2) // 2, "Q3": (n + 1) // 2 + (n // 2) // 2}
        for key, words, v in (("Q1", "lower quartile", q1), ("Q3", "upper quartile", q3)):
            c.text((xs(qpos[key]), y - 0.3), f"{words} ${nf(v)}$", pos="below", size="scriptsize", gap=1.5)
        mx = xs(n // 2) if n % 2 else 0.45 + (n // 2) * CW
        c.text((mx, y), f"median ${nf(md)}$", pos="above", size="scriptsize", gap=1.5)
        if n % 2 == 0:
            c.path([(mx, y + 0.02), (mx, y - 0.32)], color="accent", width=1.4)
    assert five(ODD11)[1:4] == (6, 10, 15) and five(EVEN10)[1:4] == (5, 9, 13)
