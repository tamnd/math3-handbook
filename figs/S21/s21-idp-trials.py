"""S21, Chapter 9, fig:idp-trials (03-idp-repeat.md).

A tree for three independent shots, goal G with probability p and miss M with probability q = 1 - p. Eight paths;
the three with exactly one goal (GMM, MGM, MMG) are marked, each with probability p q^2.
"""
from itertools import product

from mhb.figlib import FULL, figure

paths = ["".join(t) for t in product("GM", repeat=3)]
one = [w for w in paths if w.count("G") == 1]
assert len(paths) == 8 and one == ["GMM", "MGM", "MMG"]
DX = 2.2


def y_of(prefix):
    """Vertical position of a node, by its prefix: G above, M below, halving the spread at each level."""
    y, h = 0.0, 2.0
    for ch in prefix:
        y += h if ch == "G" else -h
        h /= 2
    return y


def word(w):
    k, m = w.count("G"), w.count("M")
    s = ("p" if k == 1 else f"p^{k}" if k else "") + ("q" if m == 1 else f"q^{m}" if m else "")
    return s


@figure("s21-idp-trials", size=(FULL * 0.75, 2.6), alt="A tree that grows to the right in three levels. Each node splits into G with probability p, upward, and M with probability q, downward. The eight leaves show the paths from GGG to MMM with their probabilities, such as p cubed and p q squared. The three leaves GMM, MGM and MMG are marked.")
def trials(c):
    c.point((0, 0))
    for level in range(1, 4):
        for pre in product("GM", repeat=level):
            pre = "".join(pre)
            a = (DX * (level - 1), y_of(pre[:-1]))
            b = (DX * level, y_of(pre))
            mine = any(w.startswith(pre) for w in one)
            c.segment(a, b, color="series1" if mine else "ink", width=1.0 if mine else 0.6)
            c.point(b)
            c.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), "p" if pre[-1] == "G" else "q",
                    pos="above" if pre[-1] == "G" else "below", size="scriptsize")
    for w in paths:
        mark = w in one
        c.label((3 * DX, y_of(w)), r"\mathrm{" + w + r"}\colon\ " + word(w), pos="right", size="footnotesize",
                color="series1" if mark else "ink")
    for level, t in enumerate(["shot 1", "shot 2", "shot 3"], start=1):
        c.text((DX * (level - 0.5), -4.1), t, pos="center", size="footnotesize")
