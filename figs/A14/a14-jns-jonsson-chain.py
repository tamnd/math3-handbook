"""A14, Chapter 9, fig:jns-jonsson-chain. The chain in the proof that Jonsson terms give distributivity, for n = 4:
the top row t_i(a, a, c), the bottom row t_i(a, c, c), vertical steps in rho, equalities joining the top row for
even i and the bottom row for odd i. Checked: for n = 4 the vertical steps and the equalities connect a = t_0 to
c = t_4(a, a, c), and the equalities are those of the identities of Jonsson terms."""

from mhb.figlib import figure

N = 4
EQ_TOP = [(i, i + 1) for i in range(N) if i % 2 == 0]
EQ_BOT = [(i, i + 1) for i in range(N) if i % 2 == 1]
assert EQ_TOP == [(0, 1), (2, 3)] and EQ_BOT == [(1, 2), (3, 4)]

# reachability from (0, top) through rho steps and equalities
edges = {((i, "t"), (i, "b")) for i in range(N + 1)}
edges |= {((i, "t"), (j, "t")) for i, j in EQ_TOP} | {((i, "b"), (j, "b")) for i, j in EQ_BOT}
reach, todo = {(0, "t")}, [(0, "t")]
while todo:
    u = todo.pop()
    for p, q in edges:
        for s, t in ((p, q), (q, p)):
            if s == u and t not in reach:
                reach.add(t)
                todo.append(t)
assert (N, "t") in reach

ALT = ("Two rows of five points, numbered 0 to 4. The top row is t_i(a, a, c) and the bottom row is t_i(a, c, c). "
       "Vertical lines marked rho join the two points with the same number. Double lines join the top points 0 and "
       "1, and 2 and 3, and the bottom points 1 and 2, and 3 and 4. The top point 0 is a and the top point 4 is c.")


@figure("a14-jns-jonsson-chain", size=(5.2, 1.3), alt=ALT)
def chain(c):
    dx = 1.3
    for i in range(N + 1):
        c.segment((i * dx, 0), (i * dx, 1), color="series1", width=0.7)
        c.label((i * dx, 0.5), r"\rho", pos="right", color="series1", size="scriptsize")
    for row, y, eq in (("t", 1, EQ_TOP), ("b", 0, EQ_BOT)):
        for i, j in eq:
            c.segment((i * dx, y + 0.04), (j * dx, y + 0.04), color="series2", width=0.6)
            c.segment((i * dx, y - 0.04), (j * dx, y - 0.04), color="series2", width=0.6)
    for i in range(N + 1):
        c.point((i * dx, 1), label=f"t_{i}(a, a, c)", pos="above", r=1.8, size="scriptsize")
        c.point((i * dx, 0), label=f"t_{i}(a, c, c)", pos="below", r=1.8, size="scriptsize")
    c.label((-0.1, 1), "a =", pos="left", size="scriptsize")
    c.label((N * dx + 0.1, 1), "= c", pos="right", size="scriptsize")
