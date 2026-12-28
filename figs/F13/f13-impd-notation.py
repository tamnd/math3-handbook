"""F13, Chapter 12, fig:impd-notation. Two notations and an expression that is none, as trees of signs.
"""

from mhb.figlib import FULL, figure

O = "O"   # a sum is a tuple of terms, and a term is O or ("psi", sum); powers do not occur in the figure


def cmp(a, b):
    for s, t in zip(a, b):
        if s != t:
            return 1 if s == O else -1 if t == O else cmp(s[1], t[1])
    return (len(a) > len(b)) - (len(a) < len(b))


def notation(a):
    return all(t == O or notation(t[1]) and all(s == O or cmp(s[1], t[1]) < 0 for s in t[1]) for t in a)


P = ("psi", (O,))
TREES = [("psi", (O, P)), ("psi", (O, O)), ("psi", (P,))]
assert [notation((t,)) for t in TREES] == [True, True, False] and cmp((TREES[0],), (TREES[1],)) < 0
NAME = [r"\psi(\Omega + \psi(\Omega))", r"\psi(\Omega \cdot 2)", r"\psi(\psi(\Omega))"]
WHY = [r"\Omega < \Omega + \psi(\Omega)", None, r"\Omega < \psi(\Omega)"]

HI = 2.0
ALT = ("Three trees that grow downward, with a sign in each circle, and the expression above each tree. The first tree has psi at the top, and below it Omega on the left and psi on the right; this second psi has one Omega below it. "
       "The second tree has psi at the top and two circles with Omega below it. A sign for smaller stands between the first and the second expression. The third tree is one branch: psi, below it psi, and below it Omega; its circles for psi are dashed. "
       "Under the first tree stands: Omega is smaller than Omega plus psi of Omega. Under the second one stands that there is no condition. Under the third one stands that Omega smaller than psi of Omega is false.")


@figure("f13-impd-notation", size=(FULL, HI), alt=ALT)
def trees(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    r, dy, dx = 0.3, 1.15, 0.75

    def draw(t, x, y, bad):
        kids = () if t == O else t[1]
        for i, k in enumerate(kids):
            u = x + dx * (2 * i - len(kids) + 1)
            c.segment((x, y), (u, y - dy), color="muted", width=0.9)
            draw(k, u, y - dy, bad)
        c.circle((x, y), r, color="muted" if bad and t != O else "accent" if t != O else "ink", width=0.9, dash="dashed" if bad and t != O else "solid", fill="white", layer=4)
        c.label((x, y), r"\Omega" if t == O else r"\psi", pos="center", size="small")

    xs = [2.2, 6.6, 11.0]
    for x, t, name, why in zip(xs, TREES, NAME, WHY):
        good = notation((t,))
        c.label((x, h - 0.3), name, pos="center", color="ink" if good else "muted")
        draw(t, x, h - 1.15, not good)
        if why is None:
            c.text((x, 0.35), "no condition", size="footnotesize", color="muted")
        elif good:
            c.label((x, 0.35), why, pos="center", size="footnotesize", color="muted")
        else:
            c.text((x, 0.35), f"${why}$ is false", size="footnotesize", color="muted")
    c.label(((xs[0] + xs[1]) / 2 + 0.2, h - 0.3), "<", pos="center")
