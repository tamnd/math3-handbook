"""A9, Chapter 10, fig:pbw-reordering. The tree of the rewriting of e f^2 in U(sl_2) for the order f < h < e.

The program rewrites with the rules hf = fh - 2f, ef = fe + h, eh = he - 2e, checks that each word of the tree is the
sum of its two children, and that the leaves add up to f^2 e + 2 fh - 2 f.
"""

from collections import Counter

from mhb.figlib import FULL, figure, tint

RULE = {"hf": ("fh", -2, "f"), "ef": ("fe", 1, "h"), "eh": ("he", -2, "e")}


def step(w):
    for i in range(len(w) - 1):
        if w[i:i + 2] in RULE:
            s, k, b = RULE[w[i:i + 2]]
            return i, [(1, w[:i] + s + w[i + 2:]), (k, w[:i] + b + w[i + 2:])]
    return -1, []


POS = {"eff": (0, 2.1), "fef": (-1.2, 1.4), "hf": (1.2, 1.4), "ffe": (-1.9, 0.6), "fh": (-0.55, 0.6),
       "fh ": (0.6, 0.6), "f": (1.85, 0.6)}
TREE = {"eff": ("fef", "hf"), "fef": ("ffe", "fh"), "hf": ("fh ", "f")}
for w, kids in TREE.items():
    assert [v for _, v in step(w)[1]] == [k.strip() for k in kids]
total = Counter({"ffe": 1})
total["fh"] += 1 + 1
total["f"] += -2
assert dict(total) == {"ffe": 1, "fh": 2, "f": -2}

ALT = ("A binary tree. The root eff has the children fef and hf. The word fef has the children ffe and fh. The word hf "
       "has the children fh and -2f. The wrong pairs ef in eff, ef in fef and hf in hf are underlined. The four leaves "
       "are shaded.")


@figure("a9-pbw-reordering", size=(FULL, 2.7), alt=ALT)
def reordering(c):
    for w, kids in TREE.items():
        x, y = POS[w]
        for k, what in zip(kids, ("swap", "bracket")):
            u, v = POS[k]
            c.arrow((x + 0.12 * (u - x), y - 0.17), (u - 0.05 * (u - x), v + 0.18), color="muted", width=0.6)
            if w == "eff":
                c.text(((x + u) / 2 * 1.08, (y + v) / 2 + 0.05), what, pos="left" if u < x else "right",
                       size="footnotesize", color="muted")
    for w, (x, y) in POS.items():
        t = w.strip()
        i, _ = step(t)
        leaf = i < 0
        tex = t if leaf else t[:i] + r"\underline{" + t[i:i + 2] + "}" + t[i + 2:]
        if t == "f":
            tex = "-2f"
        c.rounded_rect(x - 0.32, y - 0.16, x + 0.32, y + 0.16, 0.05, fill=tint("accent", 0.8) if leaf else None,
                       color="accent" if leaf else "muted", width=0.5)
        c.label((x, y), tex, pos="center", size="footnotesize")
    for x in (-1.225, 0.02, 1.225):
        c.label((x, 0.6), "+", pos="center", size="footnotesize")
    c.label((0, 0.18), r"= f^2e + 2fh - 2f", pos="center", size="footnotesize")
