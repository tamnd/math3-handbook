"""F13, Chapter 1, fig:hilp-levels. A proof, its code, and the formula of primitive recursive arithmetic that checks the
code. The program codes a small proof tree by a pairing function, decodes it, and checks that it comes back, so that
"one number for one tree" is right.
"""

from math import isqrt

from mhb.figlib import FULL, figure, tint


def pair(x, y):
    return (x + y) * (x + y + 1) // 2 + y


def unpair(p):
    w = (isqrt(8 * p + 1) - 1) // 2
    y = p - w * (w + 1) // 2
    return w - y, y


def code(tree):
    """A tree is (label, [subtrees]); lists are coded by 0 for the empty list and 1 + pair(head, tail)."""
    s = 0
    for t in reversed(tree[1]):
        s = 1 + pair(code(t), s)
    return pair(tree[0], s)


def decode(p):
    lab, s = unpair(p)
    subs = []
    while s:
        h, s = unpair(s - 1)
        subs.append(decode(h))
    return lab, subs


TREE = (0, [(1, []), (2, [(3, []), (4, [])])])
assert decode(code(TREE)) == TREE

HI = 1.75
ALT = ("Three boxes from left to right. The left box has a proof, drawn as a tree with the formula A at the root. An "
       "arrow with the word code leads to the middle box with the number p. An arrow with the word check leads to the "
       "right box with the equation Prf of p and the code of A equals 1, a formula of PRA. A dashed arrow leaves the "
       "right box to the right, for a proof of this formula, which has a code again.")


@figure("f13-hilp-levels", size=(FULL, HI), alt=ALT)
def levels(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    top = H - 0.03
    a = (0.03, 3.3)
    b = (4.6, 6.2)
    d = (7.6, 11.6)
    for (x0, x1), acc in ((a, 0), (b, 0), (d, 1)):
        c.rounded_rect(x0, 0.55, x1, top, 0.15, color="accent" if acc else "ink", width=0.6,
                       fill=tint("accent", 0.88) if acc else "white")
    for (x0, x1), s in ((a, "a proof in $T$"), (b, "a number"), (d, "a formula of $\\mathsf{PRA}$")):
        c.text(((x0 + x1) / 2, 0.25), s, pos="center", size="footnotesize", color="muted")
    # the tree
    pos = {(): (1.65, 1.0), (0,): (0.9, 2.05), (1,): (2.2, 2.05), (1, 0): (1.7, 3.1), (1, 1): (2.7, 3.1)}

    def edges(t, at):
        for i, s in enumerate(t[1]):
            q = at + (i,)
            (x, y), (u, v) = pos[at], pos[q]
            k = 0.24 if at == () else 0.0
            n = ((u - x) ** 2 + (v - y) ** 2) ** 0.5
            c.segment((x + k * (u - x) / n, y + k * (v - y) / n), (u, v), width=0.8)
            edges(s, q)
    edges(TREE, ())
    for q, z in pos.items():
        if q:
            c.point(z)
    c.label(pos[()], "A", pos="center", size="normalsize")
    m = (0.55 + top) / 2
    c.label(((b[0] + b[1]) / 2, m), "p", pos="center", size="normalsize")
    c.label(((d[0] + d[1]) / 2, m), r"\mathrm{Prf}_T(\bar{p}, \overline{\ulcorner A \urcorner}) = 1", pos="center",
            size="normalsize")
    c.arrow((a[1] + 0.08, m), (b[0] - 0.08, m), width=1.0)
    c.text(((a[1] + b[0]) / 2, m + 0.08), "code", pos="above", size="footnotesize")
    c.arrow((b[1] + 0.08, m), (d[0] - 0.08, m), width=1.0)
    c.text(((b[1] + d[0]) / 2, m + 0.08), "check", pos="above", size="footnotesize")
    c.arrow((d[1] + 0.08, m), (W - 0.05, m), width=1.0, dash="dashed", color="muted")
    c.text(((d[1] + W) / 2, m + 0.08), "proof", pos="above", size="footnotesize", color="muted")
    c.text(((d[1] + W) / 2, m - 0.08), "again", pos="below", size="footnotesize", color="muted")
