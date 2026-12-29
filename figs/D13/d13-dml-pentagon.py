"""D13, Chapter 4, fig:dml-pentagon. The pentagon of the proof of thm:dml-pentagon. For x <= z with
a = x v (y ^ z) < c = (x v y) ^ z, the five elements y ^ z, a, c, b = y and x v y form N_5. Checked in N_5 itself,
with x = a, y = b, z = c: the five expressions give the five elements, and the lines are the covers of N_5."""

from mhb.figlib import figure

ELEMS = ["0", "a", "c", "b", "1"]
LE = {(u, u) for u in ELEMS} | {("0", u) for u in ELEMS} | {(u, "1") for u in ELEMS} | {("a", "c")}


def join(u, v):
    ub = [w for w in ELEMS if (u, w) in LE and (v, w) in LE]
    return next(w for w in ub if all((w, t) in LE for t in ub))


def meet(u, v):
    lb = [w for w in ELEMS if (w, u) in LE and (w, v) in LE]
    return next(w for w in lb if all((t, w) in LE for t in lb))


x, y, z = "a", "b", "c"
assert (x, z) in LE
assert join(x, meet(y, z)) == "a" and meet(join(x, y), z) == "c"
assert meet(y, z) == "0" and join(x, y) == "1" and y == "b"
COVERS = [("0", "a"), ("a", "c"), ("c", "1"), ("0", "b"), ("b", "1")]
assert all(not any((u, w) in LE and (w, v) in LE for w in ELEMS if w not in (u, v)) for u, v in COVERS)

AT = {"0": (0, 0), "a": (-0.9, 1.0), "c": (-0.9, 2.0), "b": (0.9, 1.5), "1": (0, 3.0)}
LAB = {"0": r"y \wedge z", "a": r"a = x \vee (y \wedge z)", "c": r"c = (x \vee y) \wedge z", "b": "b = y",
       "1": r"x \vee y"}
POS = {"0": "below", "a": "left", "c": "left", "b": "right", "1": "above"}

ALT = ("A pentagon of five dots. At the bottom the dot y meet z, at the top the dot x join y. On the left a chain of "
       "two dots, a equal to x join (y meet z) below c equal to (x join y) meet z. On the right one dot b equal to y, "
       "joined to the bottom and to the top.")


@figure("d13-dml-pentagon", size=(3.4, 2.2), aspect="equal", alt=ALT)
def draw(c):
    for u, v in COVERS:
        c.segment(AT[u], AT[v], width=0.7, color="accent" if (u, v) == ("a", "c") else "ink")
    for u, p in AT.items():
        c.point(p, label=LAB[u], pos=POS[u], r=2.2, color="accent" if u in "ac" else "ink", lcolor="ink",
                size="footnotesize")
