"""F9, Chapter 6, fig:cnch-milestone. The models L read in M, M and M[G], with the same ordinals."""

from mhb.figlib import FULL, figure, tint

H = 2.6
HALF = {"L": 0.5, "M": 0.95, "MG": 1.45}        # half the width at the top
X = {"L": 0.0, "M": 4.0, "MG": 8.4}
assert HALF["L"] < HALF["M"] < HALF["MG"]       # L of M is a part of M, and M is a part of M[G]
CH = {"L": "CH is true", "M": "CH is true or false", "MG": "CH is false"}

ALT = ("Three triangles that stand on a corner, all of the same height, with a dashed line along their tops for the "
       "ordinals of M. The left one is the narrowest: L read in M, with the words CH is true. The middle one is M, "
       "with the words CH is true or false. The right one is the widest: M[G], with the words CH is false. The "
       "smaller models are drawn inside the larger ones. One arrow goes from M to the left, with the words Chapter 3, "
       "constructible sets. One arrow goes from M to the right, with the words this chapter, new reals.")


def cone(x, w):
    return [(x, 0), (x + w, H), (x - w, H)]


@figure("f9-cnch-milestone", size=(FULL * 0.95, 2.4), alt=ALT)
def milestone(c):
    c.segment((-0.9, H), (X["MG"] + 1.9, H), color="muted", width=0.6, dash="dashed")
    order = ["L", "M", "MG"]
    for i, name in enumerate(order):
        x = X[name]
        c.polygon(cone(x, HALF[name]), color="accent" if name == "MG" else "ink", width=1.0,
                  fill=tint("accent", 0.86) if name == "MG" else "white")
        for inner in reversed(order[:i]):
            c.polygon(cone(x, HALF[inner]), color="muted", width=0.6, fill="white")
    c.label((X["L"], H), r"\mathbf{L}^M", pos="above", size="footnotesize", gap=4)
    c.label((X["M"], H), "M", pos="above", size="footnotesize", gap=4)
    c.label((X["MG"], H), "M[G]", pos="above", size="footnotesize", gap=4, color="accent")
    for name in order:
        c.text((X[name], 0), CH[name], pos="below", size="footnotesize", gap=5)
    y = 0.85
    c.arrow((X["M"] - 0.55, y), (X["L"] + 0.45, y), color="ink", width=0.9)
    c.arrow((X["M"] + 0.55, y), (X["MG"] - 0.75, y), color="accent", width=0.9)
    left, right = (X["M"] + X["L"]) / 2 - 0.05, (X["M"] + X["MG"]) / 2 - 0.1
    c.text((left, y), "Chapter 3", pos="above", size="scriptsize", gap=3)
    c.text((left, y), "constructible sets", pos="below", size="scriptsize", gap=3)
    c.text((right, y), "this chapter", pos="above", size="scriptsize", gap=3, color="accent")
    c.text((right, y), "new reals", pos="below", size="scriptsize", gap=3, color="accent")
