"""A14, Chapter 4, fig:prd-maps. Top: the homomorphism h from the chain 3 to 2 x 2 with h(a) = b. Bottom: its dual
map h*, from X(2 x 2) to X(3), with up b sent to up a and up c sent to up 1. Checked: h^{-1}({b, 1}) = {a, 1} = up a
and h^{-1}({c, 1}) = {1} = up 1; the two points of X(2 x 2) have no line between them, and the two arrows are
horizontal, so they cross nothing."""

from mhb.figlib import figure

L3 = {"0": (0, 2.2), "a": (0, 3.0), "1": (0, 3.8)}
SQ = {"0": (3.2, 2.2), "b": (2.65, 3.0), "c": (3.75, 3.0), "1": (3.2, 3.8)}
H = {"0": "0", "a": "b", "1": "1"}
F3 = {"a": {"a", "1"}, "1": {"1"}}
FSQ = {"b": {"b", "1"}, "c": {"c", "1"}}
DUAL = {m: next(j for j, f in F3.items() if f == {x for x in H if H[x] in g}) for m, g in FSQ.items()}
assert DUAL == {"b": "a", "c": "1"}
XL = {"a": (0, 1.4), "1": (0, 0.5)}
XM = {"b": (2.65, 1.4), "c": (3.75, 0.5)}

ALT = ("Top: the chain 0, a, 1 on the left, an arrow labelled h, and the square 0, b, c, 1 on the right, with a and b "
       "in color. Bottom: on the left two points up 1 below up a, joined by a line; on the right two points up b and "
       "up c with no line between them; arrows labelled h star go from up b to up a and from up c to up 1.")


@figure("a14-prd-maps", size=(3.6, 2.5), alt=ALT)
def maps(c):
    c.segment(L3["0"], L3["1"], color="ink", width=0.6)
    for n, p in L3.items():
        c.point(p, n, pos="left", r=1.8, color="accent" if n == "a" else "ink", size="scriptsize")
    for a, b in (("0", "b"), ("0", "c"), ("b", "1"), ("c", "1")):
        c.segment(SQ[a], SQ[b], color="ink", width=0.6)
    for n, p in SQ.items():
        c.point(p, n, pos="left" if n == "b" else "right", r=1.8, color="accent" if n == "b" else "ink",
                size="scriptsize")
    c.arrow((0.6, 3.0), (2.2, 3.0), width=0.5, label="h", pos="above", at=0.5)
    c.segment(XL["a"], XL["1"], color="ink", width=0.6)
    c.point(XL["a"], r"\mathord{\uparrow} a", pos="left", r=1.8, size="scriptsize")
    c.point(XL["1"], r"\mathord{\uparrow} 1", pos="left", r=1.8, size="scriptsize")
    c.point(XM["b"], r"\mathord{\uparrow} b", pos="right", r=1.8, size="scriptsize")
    c.point(XM["c"], r"\mathord{\uparrow} c", pos="right", r=1.8, size="scriptsize")
    c.arrow((2.5, 1.4), (0.15, 1.4), width=0.5, label="h^*", pos="above", at=0.5)
    c.arrow((3.6, 0.5), (0.15, 0.5), width=0.5, label="h^*", pos="below", at=0.5)
