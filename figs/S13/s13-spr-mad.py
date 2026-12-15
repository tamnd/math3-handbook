"""S13, Chapter 4, fig:spr-mad. The distance of each value from the mean, for two small groups with the mean 6.
The mean of the distances is 1.2 for group A and 2.8 for group B."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s13 import axis, mean, nf
from mid_data import centre_mark
from spr_data import MAD_A, MAD_B


def mad(xs):
    m = mean(xs)
    return sum(abs(Fraction(x) - m) for x in xs) / len(xs)


@figure("s13-spr-mad", size=(FULL, 2.6), alt="Two plots on scales from 0 to 12. Group A has the values 4, 5, 6, 7, 8 and group B the values 2, 3, 6, 9, 10, each drawn as a dot on its own level. From each dot a horizontal segment runs to the mean 6, with its length written on it: 2, 1, 0, 1, 2 for A and 4, 3, 0, 3, 4 for B.")
def madfig(c):
    assert mean(MAD_A) == mean(MAD_B) == 6 and mad(MAD_A) == Fraction(6, 5) and mad(MAD_B) == Fraction(14, 5)
    for data, y, name in ((MAD_A, 1.45, "group A"), (MAD_B, 0.0, "group B")):
        X = axis(c, 0, 12, ux=0.3, at=(0.9, y))
        m = mean(data)
        centre_mark(c, X, m, 1.05, f"mean ${nf(m)}$", pos="above", y=y)
        for i, v in enumerate(data):
            h = y + 0.16 + i * 0.17
            if v != m:
                c.path([(X(v), h), (X(m), h)], color="muted", width=1.0)
                c.label(((X(v) + X(m)) / 2, h), nf(abs(v - m)), pos="above", size="tiny", gap=0.5)
            c.point((X(v), h), color="accent", r=2.0)
        c.text((0.5, y + 0.1), name, pos="left", size="footnotesize")
        c.text((X(12) + 0.15, y + 0.5), f"mean distance ${nf(mad(data))}$", pos="right", size="scriptsize")
