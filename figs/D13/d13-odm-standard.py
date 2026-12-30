"""D13, Chapter 3, fig:odm-standard. The standard examples S_3 and S_4, with a_i in the lower row and b_i above a_i.
Checked: the lines are the covers a_i < b_j for i != j, so S_3 has 6 lines and S_4 has 12, and the relation has no
chain of three elements."""

from mhb.figlib import figure


def standard(n):
    """The strict relations of S_n as pairs (("a", i), ("b", j))."""
    return [(("a", i), ("b", j)) for i in range(1, n + 1) for j in range(1, n + 1) if i != j]


for n in (3, 4):
    rel = standard(n)
    assert len(rel) == n * (n - 1)
    assert not any(y == u for x, y in rel for u, v in rel)  # no x < y < v, so each relation is a cover

ALT = ("Two posets side by side. Left: S_3, with three dots a_1, a_2, a_3 in a lower row and three dots b_1, b_2, b_3 "
       "in an upper row, b_i above a_i. A line joins a_i and b_j when i and j differ, six lines in all. Right: S_4, "
       "drawn in the same way with four dots in each row and twelve lines.")

H = 1.3
GAP = 0.8


@figure("d13-odm-standard", size=(4.4, 1.9), aspect="equal", alt=ALT)
def standard_examples(c):
    x0 = 0.0
    for n in (3, 4):
        pos = {("a", i): (x0 + GAP * (i - 1), 0) for i in range(1, n + 1)}
        pos |= {("b", i): (x0 + GAP * (i - 1), H) for i in range(1, n + 1)}
        for x, y in standard(n):
            c.segment(pos[x], pos[y], color="accent", width=0.8)
        for (kind, i), p in pos.items():
            c.point(p, label=f"{kind}_{i}", pos="below" if kind == "a" else "above", r=2.2)
        c.label((x0 + GAP * (n - 1) / 2, -0.62), f"S_{n}")
        x0 += GAP * (n - 1) + 1.4
