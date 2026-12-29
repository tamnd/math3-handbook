"""A14, Chapter 2, fig:mdi-dedekind. The five elements that the proof of Dedekind's criterion builds from x <= z and
y. Checked: in N5 itself, with x = a, z = b and y = c, the five formulas give the five elements in the places where
the picture puts them; the long side is drawn on the left and y on the right; each line is a cover of N5."""

from mhb.figlib import figure

# N5 by its order: 0 < a < b < 1 and 0 < c < 1.
LE = {(p, q) for p in "0abc1" for q in "0abc1"
      if p == q or p == "0" or q == "1" or (p, q) == ("a", "b")}


def join(p, q):
    ups = [r for r in "0abc1" if (p, r) in LE and (q, r) in LE]
    return next(r for r in ups if all((r, s) in LE for s in ups))


def meet(p, q):
    downs = [r for r in "0abc1" if (r, p) in LE and (r, q) in LE]
    return next(r for r in downs if all((s, r) in LE for s in downs))


x, z, y = "a", "b", "c"
BUILT = {
    r"y \wedge z": meet(y, z), r"x \vee (y \wedge z)": join(x, meet(y, z)),
    r"(x \vee y) \wedge z": meet(join(x, y), z), r"x \vee y": join(x, y), "y": y,
}
assert BUILT == {r"y \wedge z": "0", r"x \vee (y \wedge z)": "a", r"(x \vee y) \wedge z": "b",
                 r"x \vee y": "1", "y": "c"}
PLACE = {"0": (0, 0), "a": (-0.8, 0.7), "b": (-0.8, 1.4), "c": (0.8, 1.05), "1": (0, 2.1)}
LINES = [("0", "a"), ("a", "b"), ("b", "1"), ("0", "c"), ("c", "1")]
assert all((p, q) in LE and p != q and not any((p, r) in LE and (r, q) in LE and r not in (p, q) for r in "0abc1")
           for p, q in LINES)

ALT = ("A pentagon. At the bottom is y meet z. On the left, above it, are x join (y meet z) and then (x join y) meet "
       "z. At the top is x join y. On the right, between the bottom and the top, is y.")


@figure("a14-mdi-dedekind", size=(2.6, 1.9), alt=ALT)
def dedekind(c):
    for p, q in LINES:
        c.segment(PLACE[p], PLACE[q], color="ink", width=0.6)
    for name, e in BUILT.items():
        p = PLACE[e]
        c.point(p, label=name, pos="left" if p[0] < 0 else "right" if p[0] > 0 else ("below" if e == "0" else "above"),
                r=2.0, color="accent" if e in "ab" else "ink", lcolor="ink", halo=True)
