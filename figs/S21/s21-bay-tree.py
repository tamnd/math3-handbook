"""S21, Chapter 10, fig:bay-tree (01-bay-test.md).

A frequency tree for 10 000 people: 100 ill and 9900 healthy (base rate 1%); of the ill, 90 positive and 10
negative (sensitivity 90%); of the healthy, 495 positive and 9405 negative (specificity 95%).
"""
from mhb.figlib import FULL, figure

N = 10_000
first = {"ill": N // 100, "healthy": N - N // 100}
second = {"ill": {"+": first["ill"] * 90 // 100, "-": first["ill"] * 10 // 100},
          "healthy": {"+": first["healthy"] * 5 // 100, "-": first["healthy"] * 95 // 100}}
assert first == {"ill": 100, "healthy": 9900}
assert second == {"ill": {"+": 90, "-": 10}, "healthy": {"+": 495, "-": 9405}}
assert sum(v for d in second.values() for v in d.values()) == N


@figure("s21-bay-tree", size=(FULL * 0.75, 2.3), alt="A tree that grows to the right. The root is 10 000 people. One branch, marked 1 percent, goes to 100 ill people, and the other, marked 99 percent, goes to 9900 healthy people. From the 100 ill people, a branch marked 90 percent goes to 90 positive and a branch marked 10 percent goes to 10 negative. From the 9900 healthy people, a branch marked 5 percent goes to 495 positive and a branch marked 95 percent goes to 9405 negative. The two positive leaves are marked.")
def tree(c):
    root = (0, 0)
    mid = {"ill": (3.2, 1.5), "healthy": (3.2, -1.5)}
    ys = {("ill", "+"): 2.25, ("ill", "-"): 0.75, ("healthy", "+"): -0.75, ("healthy", "-"): -2.25}
    rate = {"ill": r"1\%", "healthy": r"99\%"}
    rate2 = {("ill", "+"): r"90\%", ("ill", "-"): r"10\%", ("healthy", "+"): r"5\%", ("healthy", "-"): r"95\%"}
    c.point(root)
    c.label(root, r"10\,000", pos="left", size="footnotesize")
    for a in ("ill", "healthy"):
        c.segment(root, mid[a])
        n = f"{first[a]:,}".replace(",", r"\,")
        c.point(mid[a], rf"{n}\ \text{{{a}}}", pos="above left" if a == "ill" else "below left")  # off the leaf branches
        c.label(((root[0] + mid[a][0]) / 2, (root[1] + mid[a][1]) / 2), rate[a],
                pos="above left" if a == "ill" else "below left", size="footnotesize")
        for b in "+-":
            leaf = (6.4, ys[(a, b)])
            c.segment(mid[a], leaf, color="accent" if b == "+" else "ink")
            c.point(leaf, color="accent" if b == "+" else "ink")
            c.label(((mid[a][0] + leaf[0]) / 2, (mid[a][1] + leaf[1]) / 2), rate2[(a, b)],
                    pos="above" if b == "+" else "below", size="footnotesize")
            n = f"{second[a][b]:,}".replace(",", r"\,")
            word = "positive" if b == "+" else "negative"
            c.label(leaf, rf"{n}\ \text{{{word}}}", pos="right", size="footnotesize",
                    color="accent" if b == "+" else "ink")
