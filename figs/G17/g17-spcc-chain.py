"""G17, Chapter 11, fig:spcc-chain.

The steps from a closed hyperbolic 3-manifold to its finite covers. The boxes and arrows are lists, and the program checks that
each box can be reached from the first one.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

# name: (x, y, half width, lines)
BOX = {
    "M": (-3.55, 1.55, 1.15, [r"a closed hyperbolic", r"3-manifold $M$,", r"$G = \pi_1(M)$"]),
    "S": (0.0, 1.55, 1.15, [r"many surface groups", r"in $G$, each near", r"a plane of $\mathbb{H}^3$"]),
    "C": (3.55, 1.55, 1.15, [r"$G$ acts freely and", r"cocompactly on a", r"CAT(0) cube complex"]),
    "F": (3.55, -0.75, 1.15, [r"$F \subset G$ of finite index,", r"$F = \pi_1(Y)$, $Y$ compact", r"and special"]),
    "A": (-0.2, 0.05, 1.35, [r"$F$ is a subgroup of $A_\Gamma$"]),
    "Q": (-0.2, -0.75, 1.35, [r"quasiconvex subgroups", r"of $F$ are separable"]),
    "Z": (-0.2, -1.55, 1.35, [r"$F$ maps onto $\mathbb{Z}$"]),
    "B": (-3.55, -1.55, 1.15, [r"a finite cover of $M$", r"with $b_1 > 0$"]),
}
ARROWS = [("M", "S", "Kahn,", "Markovic"), ("S", "C", "Bergeron,", "Wise"), ("C", "F", "Agol", ""), ("F", "A", "", ""),
          ("F", "Q", "", ""), ("F", "Z", "", ""), ("Z", "B", "", "")]
LINE = 0.27
reached = {"M"}
for p, q, *_ in ARROWS:
    assert p in reached
    reached.add(q)
assert reached == set(BOX)
ALT = ("Boxes joined by arrows. A closed hyperbolic 3-manifold M with the group G. By Kahn and Markovic, G has many surface "
       "groups near planes. By Bergeron and Wise, G acts freely and cocompactly on a CAT(0) cube complex. By Agol, a subgroup "
       "F of finite index is the group of a compact special complex Y. By Haglund and Wise there are three results: F is a "
       "subgroup of a right-angled Artin group, its quasiconvex subgroups are separable, and F maps onto the integers. The "
       "last one gives a finite cover of M with a positive first Betti number.")


def half(name):
    return LINE * len(BOX[name][3]) / 2 + 0.1


@figure("g17-spcc-chain", size=(FULL, 2.5), alt=ALT)
def chain(c):
    c.view(-4.8, 4.8, -2.1, 2.3)
    for name, (x, y, w, lines) in BOX.items():
        h = half(name)
        mark = name in "AQZB"
        c.path([(x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h)], color="accent" if mark else "ink",
               width=0.9, closed=True, fill=tint("accent" if mark else "muted", 0.9))
        for i, words in enumerate(lines):
            c.text((x, y + LINE * ((len(lines) - 1) / 2 - i)), words, size="scriptsize")
    for p, q, up, down in ARROWS:
        (x, y, w, _), (u, v, z, _) = BOX[p], BOX[q]
        if p == "F":
            start, end = (x - w - 0.45, y), (u + z, v)
            c.path([(x - w, y), start, (start[0], v), end] if v != y else [(x - w, y), end], width=1.0, arrow="->")
        elif x == u:
            c.path([(x, y - half(p)), (x, v + half(q))], width=1.0, arrow="->")
            c.text((x, (y - half(p) + v + half(q)) / 2), up, pos="left", size="scriptsize", gap=4)
        else:
            s = 1 if u > x else -1
            c.path([(x + s * w, y), (u - s * z, v)], width=1.0, arrow="->")
            if up:
                c.text(((x + u) / 2, y + 0.06), up, pos="above", size="scriptsize")
                c.text(((x + u) / 2, y - 0.06), down, pos="below", size="scriptsize")
    c.text((1.75, 0.42), "Haglund, Wise", size="scriptsize")
