"""G17, Chapter 5, fig:gend-components.

The number c(n) of the infinite components outside the ball of radius n for n = 0, ..., 4 in Z, Z^2, L_2, Z/2 * Z/3 and
F_2. The program computes the numbers c(n, R) in a ball. For Z^2 and L_2 it takes the first R with c(n, R) = 1. In Z,
Z/2 * Z/3 and F_2 all components outside the ball are infinite, and c(n, n + 1) is the number.
"""

import math

from mhb.figlib import WIDE, figure

SHIFT = 16   # the lamp 0 of L_2 is the bit SHIFT


def word(g, s):
    """Multiplication of a reduced word: c has order 2, u and v = u^-1 have order 3, A and B are the inverses of a and b."""
    if g:
        pair = g[-1] + s
        if pair in ("cc", "uv", "vu", "aA", "Aa", "bB", "Bb"):
            return g[:-1]
        if pair in ("uu", "vv"):
            return g[:-1] + ("v" if s == "u" else "u")
    return g + s


GROUPS = {
    "Z": (0, [1, -1], lambda g, s: g + s),
    "Z2": ((0, 0), [(1, 0), (-1, 0), (0, 1), (0, -1)], lambda g, s: (g[0] + s[0], g[1] + s[1])),
    "L": ((0, SHIFT), [(1, 0), (0, 1), (0, -1)], lambda g, s: (g[0] ^ (s[0] << g[1]), g[1] + s[1])),
    "M": ("", "cuv", word),
    "F": ("", "aAbB", word),
}


def lengths(name, radius):
    one, gens, times = GROUPS[name]
    d, sphere = {one: 0}, [one]
    for r in range(1, radius + 1):
        new = []
        for g in sphere:
            for s in gens:
                h = times(g, s)
                if h not in d:
                    d[h] = r
                    new.append(h)
        sphere = new
    return d


def parts(name, d, n, radius):
    """c(n, R) for a table d of lengths that reaches the length R = radius."""
    _, gens, times = GROUPS[name]
    seen, count = set(), 0
    for g, r in d.items():
        if r == radius and g not in seen:
            count += 1
            seen.add(g)
            todo = [g]
            while todo:
                x = todo.pop()
                for s in gens:
                    y = times(x, s)
                    if y not in seen and n < d.get(y, 0) <= radius:
                        seen.add(y)
                        todo.append(y)
    return count


C = {}
for key in GROUPS:
    table = lengths(key, 12 if key == "L" else 6)
    top = max(table.values())
    if key in ("Z2", "L"):
        C[key] = [min(parts(key, table, n, r) for r in range(n + 1, top + 1)) for n in range(5)]
    else:
        C[key] = [parts(key, table, n, n + 1) for n in range(5)]
assert C == {"Z": [2] * 5, "Z2": [1] * 5, "L": [1] * 5, "M": [2, 3, 4, 6, 8], "F": [4 * 3 ** n for n in range(5)]}
LINES = [("F", "series5", "solid", "F_2"), ("M", "series2", "dashed", r"\mathbb{Z}/2 * \mathbb{Z}/3"),
         ("Z", "series1", "solid", r"\mathbb{Z}"), ("Z2", "series3", "solid", r"\mathbb{Z}^2,\ L_2")]
TICKS = [1, 2, 5, 10, 20, 50, 100, 200]
ALT = ("Points over n from 0 to 4 with a logarithmic scale. For the free group they rise along a line from 4 to 324. For "
       "the free product of Z/2 and Z/3 they rise from 2 to 8. For Z they stay at 2, and for Z squared and the "
       "lamplighter group at 1.")


@figure("g17-gend-components", size=(WIDE, 2.5), aspect="free", alt=ALT)
def components(a):
    a.view(-0.3, 5.3, -0.25, 2.95)
    a.axes(0, 4.2, 0, 2.6, xlabel="n", ylabel="c(n)", grid=True, over=0.1, zero="", xticks=[0, 1, 2, 3, 4],
           xticklabels=["0", "1", "2", "3", "4"], yticks=[math.log10(t) for t in TICKS],
           yticklabels=[str(t) for t in TICKS])
    for key, color, dash, name in LINES:
        pts = [(n, math.log10(c)) for n, c in enumerate(C[key])]
        a.path(pts, color=color, width=1.1, dash=dash)
        for p in pts:
            a.point(p, color=color, r=1.9)
        if key == "Z2":     # the letter of the axis is on the right of this line
            a.label((3.5, 0), name, pos="above", color=color, gap=3)
        else:
            a.label(pts[-1], name, pos="right", color=color, gap=6)
