"""S22, Chapter 2, fig:dst-mixture.

The 298 waiting times of the Old Faithful data (Azzalini and Bowman 1990) that follow an earlier eruption, split by
the duration of the eruption before: 104 after an eruption shorter than 3 minutes (mean wait 55.6 minutes) and 194
after a longer one (mean wait 81.2 minutes). Each bar of the histogram of all 298 on a density scale is cut into the
part of each group; the two parts add up to the bar.
"""
from mhb.figlib import FULL, figure, tint

from s22_dst_draw import DUR, WAIT

E = list(range(40, 115, 5))
PAIRS = [(DUR[i - 1], WAIT[i]) for i in range(1, len(WAIT))]
SHORT = [w for d, w in PAIRS if d < 3]
LONG = [w for d, w in PAIRS if d >= 3]
assert (len(SHORT), len(LONG)) == (104, 194)
assert round(sum(SHORT) / 104, 1) == 55.6 and round(sum(LONG) / 194, 1) == 81.2


def per(data):
    return [100 * sum(1 for x in data if E[i] <= x < E[i + 1]) / 298 / 5 for i in range(len(E) - 1)]


HS, HL = per(SHORT), per(LONG)
assert abs(sum(5 * (s + t) for s, t in zip(HS, HL)) - 100) < 1e-9


@figure("s22-dst-mixture", size=(FULL, 2.2), aspect="auto", alt="A histogram of 298 waiting times of a geyser, each bar split in two shades. The lighter part, the waits after a short eruption, makes up the peak near 50 to 55 minutes. The darker part, the waits after a long eruption, makes up the peak near 75 to 80 minutes. The two parts overlap only from 65 to 80 minutes.")
def mixture(c):
    c.axes(38, 112, 0, 4.0, xlabel="", ylabel="", xticks=list(range(40, 111, 10)),
           yticks=[1, 2, 3], origin=(38, 0), zero="")
    for i in range(len(E) - 1):
        a, b, s, t = E[i], E[i + 1], HS[i], HL[i]
        if s:
            c.polygon([(a, 0), (b, 0), (b, s), (a, s)], fill=tint("accent", 0.85), color="ink", width=0.5)
        if t:
            c.polygon([(a, s), (b, s), (b, s + t), (a, s + t)], fill=tint("accent", 0.45), color="ink", width=0.5)
    c.text((52.5, 2.75), "after a short eruption", pos="above", size="footnotesize")
    c.text((88, 3.5), "after a long eruption", pos="right", size="footnotesize")
    c.text((38, 4.35), r"\% per minute", pos="above right", size="footnotesize")
    c.text((112.3, 0.15), "minutes", pos="above left", size="footnotesize")
