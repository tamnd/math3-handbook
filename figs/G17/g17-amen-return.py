"""G17, Chapter 7, fig:amen-return.

The roots p_2n(1)^(1/2n) of the return chances for Z^2, the Heisenberg group, the lamplighter group and F_2, from exact
counts. A word of length 2n with the value 1 is two words of length n with inverse values.
"""

import math

from mhb.figlib import FULL, figure

N = 20


def counts(one, gens, times):
    words, out = {one: 1}, []
    for _ in range(N):
        new = {}
        for x, c in words.items():
            for s in gens:
                y = times(x, s)
                new[y] = new.get(y, 0) + c
        words = new
        out.append(sum(c * c for c in words.values()))
    return out


def lamp(x, s):
    on, p = x
    return (on ^ (1 << (p + N)), p) if s == 0 else (on, p + s)


def tree():
    level, out = [1] + [0] * (2 * N + 1), []
    for k in range(1, 2 * N + 1):
        level = [(level[j - 1] * (4 if j == 1 else 3) if j else 0) + (level[j + 1] if j <= 2 * N else 0)
                 for j in range(2 * N + 2)]
        if k % 2 == 0:
            out.append(level[0])
    return out


PLANE = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)]
COUNTS = {
    "Z": (4, counts((0, 0, 0), PLANE, lambda x, s: (x[0] + s[0], x[1] + s[1], 0))),
    "H": (4, counts((0, 0, 0), PLANE, lambda x, s: (x[0] + s[0], x[1] + s[1], x[2] + x[0] * s[1]))),
    "L": (3, counts((0, 0), [0, 1, -1], lamp)),
    "F": (4, tree()),
}
assert COUNTS["F"][1][:3] == COUNTS["H"][1][:3] == [4, 28, 232] and COUNTS["Z"][1][:3] == [4, 36, 400]
ROOTS = {g: [math.exp(math.log(c) / (2 * k)) / d for k, c in enumerate(cs, 1)] for g, (d, cs) in COUNTS.items()}
assert [round(ROOTS[g][-1], 4) for g in "ZHLF"] == [0.9014, 0.8460, 0.8741, 0.7798]
assert all(x < y for r in ROOTS.values() for x, y in zip(r, r[1:])) and ROOTS["F"][-1] < math.sqrt(3) / 2
LINES = [("Z", "series1", "solid", r"\mathbb{Z}^2", 0.06), ("L", "series3", "dashed", "L_2", 0.0),
         ("H", "series2", "solid", r"H(\mathbb{Z})", -0.07), ("F", "series5", "solid", "F_2", 0.0)]
LOW, SX, SY = 0.45, 0.1, 4.2
ALT = ("Four rising sequences of points over 2n from 2 to 40. At 40 the plane lattice has 0.90, the lamplighter group "
       "0.87, the Heisenberg group 0.85 and the free group 0.78. A dashed horizontal line at 0.866 is the limit for the "
       "free group.")


@figure("g17-amen-return", size=(FULL, 2.7), aspect="free", alt=ALT)
def returns(c):
    top = (1 - LOW) * SY
    c.view(-0.35, 4.65, -0.3, top + 0.3)
    c.axes(0, 4.1, 0, top, xlabel="2n", ylabel="p_{2n}(1)^{1/2n}", grid=True, over=0.1, zero="",
           xticks=[k * SX for k in (2, 10, 20, 30, 40)], xticklabels=["2", "10", "20", "30", "40"],
           yticks=[(y - LOW) * SY for y in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0)],
           yticklabels=["0.5", "0.6", "0.7", "0.8", "0.9", "1"])
    y = (math.sqrt(3) / 2 - LOW) * SY
    c.path([(0, y), (4.1, y)], color="series5", width=0.8, dash="dashed")
    c.label((0.05, y), r"\frac{\sqrt3}{2}", pos="above right", color="series5", size="footnotesize")
    for g, color, dash, name, lift in LINES:
        pts = [(2 * k * SX, (r - LOW) * SY) for k, r in enumerate(ROOTS[g], 1)]
        c.path(pts, color=color, width=0.9, dash=dash)
        for p in pts:
            c.point(p, color=color, r=1.3)
        c.label((pts[-1][0], pts[-1][1] + lift), name, pos="right", color=color, gap=6)
