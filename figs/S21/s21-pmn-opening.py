"""S21, Chapter 2, fig:pmn-opening. The tree of the orders of three guests A, B, C on three chairs: 3 branches,
then 2 after each, then 1 after each. The 6 leaves are the 6 orders."""

from itertools import permutations

from mhb.figlib import FULL, figure

GUESTS = "ABC"


@figure("s21-pmn-opening", size=(FULL * 0.85, 2.3), alt="A tree that grows to the right. From the root, three branches lead to A, B and C, the guest on the first chair. From each of them, two branches lead to the two guests who are left, and from each of these, one branch leads to the last guest. The six leaves are labelled ABC, ACB, BAC, BCA, CAB and CBA.")
def opening(c):
    orders = ["".join(p) for p in permutations(GUESTS)]
    assert len(orders) == 3 * 2 * 1 == 6 and orders == sorted(orders)
    dx, dy = 1.3, 0.34
    top = (len(orders) - 1) * dy / 2
    leaf_y = {o: top - i * dy for i, o in enumerate(orders)}

    def place(prefix):
        ys = [leaf_y[o] for o in orders if o.startswith(prefix)]
        return (len(prefix) * dx, sum(ys) / len(ys))

    c.point(place(""), r=1.6)
    for depth in range(3):
        for prefix in sorted({o[:depth] for o in orders}):
            a = place(prefix)
            for g in GUESTS:
                if g in prefix:
                    continue
                b = place(prefix + g)
                c.path([a, b], color="accent", width=0.8)
                c.point(b, r=1.2)
                c.label(b, g, pos="above", size="footnotesize", gap=1.5)
    for o in orders:
        c.text((3 * dx + 0.45, leaf_y[o]), o, pos="right", size="footnotesize")
    for k, name in enumerate(["chair 1", "chair 2", "chair 3"]):
        c.text(((k + 0.6) * dx, top + 0.45), name, pos="center", size="footnotesize")
