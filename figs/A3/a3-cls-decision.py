"""A3, Chapter 12, fig:cls-decision. Naming a group of order 8 or 12 from its order profile.

Each tree starts from the number n_2 of elements of order 2 and asks at most one more question. The program builds
the ten groups of order 8 and 12, runs the decision of each tree on the profile of each group, and checks that it
returns the right name every time.
"""

import re

from mhb.figlib import FULL, figure, tint

def table(elems, mul):
    idx = {x: i for i, x in enumerate(elems)}
    t = [[idx[mul(a, b)] for b in elems] for a in elems]
    assert t[0] == list(range(len(elems)))
    return t


def twist(n, m, a):
    """Z/n semidirect Z/m, where the generator of Z/m acts on Z/n as multiplication by a."""
    assert pow(a, m, n) == 1 % n
    els = [(x, y) for y in range(m) for x in range(n)]
    return table(els, lambda u, v: ((u[0] + pow(a, u[1], n) * v[0]) % n, (u[1] + v[1]) % m))


def direct(*ns):
    els = [()]
    for n in ns:
        els = [e + (x,) for e in els for x in range(n)]
    return table(els, lambda u, v: tuple((p + q) % n for p, q, n in zip(u, v, ns)))


UNIT = {("1", u): (1, u) for u in "1ijk"}
UNIT.update({(u, "1"): (1, u) for u in "1ijk"})
UNIT.update({("i", "i"): (-1, "1"), ("j", "j"): (-1, "1"), ("k", "k"): (-1, "1"), ("i", "j"): (1, "k"),
             ("j", "k"): (1, "i"), ("k", "i"): (1, "j"), ("j", "i"): (-1, "k"), ("k", "j"): (-1, "i"),
             ("i", "k"): (-1, "j")})


def quaternion():
    def mul(a, b):
        s, u = UNIT[(a[1], b[1])]
        return (a[0] * b[0] * s, u)
    return table([(s, u) for u in "1ijk" for s in (1, -1)], mul)


def alternating4():
    def mul(p, q):
        return tuple(p[q[i]] for i in range(4))
    els = [(0, 1, 2, 3)]
    for x in els:
        for g in ((1, 0, 3, 2), (1, 2, 0, 3)):
            y = mul(x, g)
            if y not in els:
                els.append(y)
    return table(els, mul)


def order(t, x):
    k, y = 1, x
    while y != 0:
        k, y = k + 1, t[y][x]
    return k


def profile(t):
    p = {}
    for x in range(len(t)):
        p[order(t, x)] = p.get(order(t, x), 0) + 1
    return dict(sorted(p.items()))


EIGHT = {r"\mathbb{Z}/8": direct(8), r"\mathbb{Z}/4 \times \mathbb{Z}/2": direct(4, 2),
         r"(\mathbb{Z}/2)^3": direct(2, 2, 2), "D_4": twist(4, 2, 3), "Q_8": quaternion()}
TWELVE = {r"\mathbb{Z}/12": direct(12), r"\mathbb{Z}/2 \times \mathbb{Z}/6": direct(2, 6), "A_4": alternating4(),
          "D_6": twist(6, 2, 5), r"\mathrm{Dic}_3": twist(3, 4, 2)}


def name_eight(p):
    n2 = p.get(2, 0)
    if n2 == 1:
        return r"\mathbb{Z}/8" if p.get(8) else "Q_8"
    return {3: r"\mathbb{Z}/4 \times \mathbb{Z}/2", 5: "D_4", 7: r"(\mathbb{Z}/2)^3"}[n2]


def name_twelve(p):
    n2 = p.get(2, 0)
    if n2 == 1:
        return r"\mathbb{Z}/12" if p.get(12) else r"\mathrm{Dic}_3"
    if n2 == 3:
        return r"\mathbb{Z}/2 \times \mathbb{Z}/6" if p.get(3) == 2 else "A_4"
    return {7: "D_6"}[n2]


assert all(name_eight(profile(t)) == k for k, t in EIGHT.items())
assert all(name_twelve(profile(t)) == k for k, t in TWELVE.items())

ALT = ("Two decision trees. (a) Order 8: the root asks for n_2, the number of elements of order 2. If n_2 = 1, a "
       "second box asks for an element of order 8: yes gives Z/8, no gives Q_8. n_2 = 3 gives Z/4 x Z/2, n_2 = 5 gives "
       "D_4 and n_2 = 7 gives (Z/2)^3. (b) Order 12: n_2 = 1 leads to a box asking for an element of order 12: yes "
       "gives Z/12, no gives Dic_3. n_2 = 3 leads to a box asking for n_3: n_3 = 2 gives Z/2 x Z/6, n_3 = 8 gives "
       "A_4. n_2 = 7 gives D_6.")


def box(c, p, text, col="muted", leaf=False):
    shown = re.sub(r"[{}^_ ]", "", re.sub(r"\\(mathbb|mathrm|text)", "", text).replace("\\times", "x"))
    w = 0.22 + 0.1 * len(shown) + 0.12 * text.count("\\times")     # the sign and its spaces are wide
    c.rounded_rect(p[0] - w / 2, p[1] - 0.17, p[0] + w / 2, p[1] + 0.17, 0.05, color=col, width=0.5,
                   fill=tint(col, 0.85) if leaf else None)
    c.label(p, text, pos="center", size="scriptsize")


def edge(c, p, q, text):
    c.segment((p[0], p[1] - 0.17), (q[0], q[1] + 0.17), color="muted", width=0.45)
    m = (p[0] + 0.62 * (q[0] - p[0]), p[1] + 0.62 * (q[1] - p[1]))     # low, where the edges are apart
    side = "above left" if q[0] < p[0] else "above right"    # the side of the line away from it
    c.label(m, text, pos=side, size="tiny", color="ink", gap=1.2)


def tree(c, root, branches):
    box(c, (0, 0), root)
    xs = [-1.9, 0.6, 1.9] if len(branches) == 3 else [-1.95, -0.65, 0.65, 1.95]
    for x, (lab, sub) in zip(xs, branches):
        q = (x, -0.85)
        if isinstance(sub, tuple):
            box(c, q, sub[0])
            edge(c, (0, 0), q, lab)
            for dx, (l2, leaf) in zip((-0.6, 0.6), sub[1]):
                r = (x + dx, -1.7)
                box(c, r, leaf, "series1", leaf=True)
                edge(c, q, r, l2)
        else:
            box(c, q, sub, "series1", leaf=True)
            edge(c, (0, 0), q, lab)


@figure("a3-cls-decision", size=(FULL, 2.4), panels=2, alt=ALT)
def decision(a, b):
    a.caption = r"order $8$"
    tree(a, "n_2", [("1", (r"\text{order } 8?", [("y", r"\mathbb{Z}/8"), ("n", "Q_8")])),
                    ("3", r"\mathbb{Z}/4 \times \mathbb{Z}/2"), ("5", "D_4"), ("7", r"(\mathbb{Z}/2)^3")])
    b.caption = r"order $12$"
    tree(b, "n_2", [("1", (r"\text{order } 12?", [("y", r"\mathbb{Z}/12"), ("n", r"\mathrm{Dic}_3")])),
                    ("3", ("n_3", [("2", r"\mathbb{Z}/2 \times \mathbb{Z}/6"), ("8", "A_4")])), ("7", "D_6")])
