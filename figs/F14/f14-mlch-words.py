"""F14, Chapter 2, fig:mlch-words. A bracketed word as a tree, its plain word and its normal form.

The program computes the plain word and the normal form from the word, as nested pairs of letters.
"""

from mhb.figlib import FULL, figure

from _words14 import leaves

V = ((("I", "a"), ("b", "I")), "c")


def normal(p):
    return "I" if not p else p[0] if len(p) == 1 else (p[0], normal(p[1:]))


PLAIN = [s for s in leaves(V) if s != "I"]
R = normal(PLAIN)
assert PLAIN == ["a", "b", "c"] and R == ("a", ("b", "c")) and leaves(R) == PLAIN

ALT = ("Left: a tree with the ends I, a, b, I, c on top. The first two ends join, the next two join, these two nodes "
       "join, and the result joins c at the root. The units are grey. Middle: the plain word a, b, c, with an arrow "
       "from each tree. Right: a tree with the ends a, b, c, in which b and c join first and then join a at the root.")


def tex(w, outer=True):
    if isinstance(w, str):
        return w
    s = tex(w[0], False) + r" \otimes " + tex(w[1], False)
    return s if outer else f"({s})"


def tree(c, w, x0, top):
    """Draw the tree of w with its ends at the height top; each node lies below the middle of its two parts."""
    places = iter(range(len(leaves(w))))

    def node(s):
        if isinstance(s, str):
            p = (x0 + 0.8 * next(places), top)
            c.label(p, s, pos="above", size="small", color="muted" if s == "I" else "accent")
            return p
        p, q = node(s[0]), node(s[1])
        v = ((p[0] + q[0]) / 2, min(p[1], q[1]) - 0.6)
        for u in (p, q):
            c.segment(u, v, color="ink", width=1.2)
        c.point(v, color="ink", r=2.0)
        return v

    r = node(w)
    c.label((r[0], r[1] - 0.12), tex(w), pos="below", size="small")
    return r


@figure("f14-mlch-words", size=(FULL, 1.75), alt=ALT)
def words(a):
    tree(a, V, 0.0, 1.8)
    tree(a, R, 7.6, 1.8)
    a.label((5.4, 1.0), "a, \\, b, \\, c", pos="center", size="normalsize", color="accent")
    a.text((5.4, 1.42), "plain word", size="footnotesize", color="muted")
    a.arrow((3.6, 1.0), (4.75, 1.0))
    a.arrow((7.2, 1.0), (6.05, 1.0))
