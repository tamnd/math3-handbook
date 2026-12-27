"""F13, Chapter 9, fig:barm-theories. The ladder of the theories S and T, with the class and the kind of induction.
"""

from mhb.figlib import FULL, figure, tint

LADDER = [(k, i) for i in (1, 2, 3) for k in "ST"][:5]
assert LADDER == [("S", 1), ("T", 1), ("S", 2), ("T", 2), ("S", 3)]

HI = 2.65
ALT = ("A table with three rows and two columns of boxes. The left column has the title polynomial induction, one step for each digit, and the right column has the "
       "title ordinary induction, one step for each number. The rows belong to the formulas Sigma b one, Sigma b two and Sigma b three, from the "
       "bottom up. The boxes on the left are S one, S two and S three. The boxes on the right are T one and T two, and the right "
       "place of the top row has dots. Arrows go from S one to the right to T one, up to the left to S two, to the right to T two, and up to the left to S three.")


@figure("f13-barm-theories", size=(FULL, HI), alt=ALT)
def theories(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    xs, ys, w = {"S": 4.9, "T": 10.6}, {1: 0.45, 2: 2.25, 3: 4.05}, 1.15
    c.text((0.1, H - 0.25), "formulas", pos="right", size="footnotesize", color="muted", gap=0)
    for k, one, two in (("S", "polynomial induction:", "one step for each digit"), ("T", "ordinary induction:", "one step for each number")):
        c.text((xs[k], H - 0.25), one, size="footnotesize", color="muted")
        c.text((xs[k], H - 0.63), two, size="footnotesize", color="muted")
    for i, y in ys.items():
        c.label((0.1, y), rf"\Sigma^b_{i}", pos="right", gap=0)
    for k, i in LADDER:
        x, y = xs[k], ys[i]
        c.rounded_rect(x - w, y - 0.36, x + w, y + 0.36, 0.1, width=0.7, color="ink", fill="white" if k == "S" else tint("accent", 0.85))
        c.label((x, y), rf"\mathsf{{{k}}}^{i}_2", pos="center")
    c.label((xs["T"], ys[3]), r"\cdots", pos="center", color="muted")
    for (k, i), (m, j) in zip(LADDER, LADDER[1:]):
        if k == "S":
            c.arrow((xs[k] + w + 0.08, ys[i]), (xs[m] - w - 0.08, ys[j]), width=1.0, color="accent")
        else:
            c.arrow((xs[k] - 0.5, ys[i] + 0.42), (xs[m] + 0.5, ys[j] - 0.42), width=1.0, color="accent")
