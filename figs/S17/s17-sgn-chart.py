"""S17, Chapter 12, fig:sgn-chart (01-sgn-chart.md).

The sign chart of (x + 2)(x - 1)(x - 3), drawn as a table with dashed lines at the zeros -2, 1, 3.
The columns are not to scale.
"""
from mhb.figlib import WIDE, figure

zeros = [-2, 1, 3]
facs = [("x + 2", lambda x: x + 2), ("x - 1", lambda x: x - 1), ("x - 3", lambda x: x - 3)]
prod = lambda x: (x + 2) * (x - 1) * (x - 3)
tests = [-3, 0, 2, 4]   # one point in each interval
XZ = [1.0, 2.5, 4.0]    # drawn positions of the zeros
XI = [0.45, 1.75, 3.25, 4.55]
sg = lambda v: "+" if v > 0 else ("-" if v < 0 else "0")
assert [sg(prod(t)) for t in tests] == ["-", "+", "-", "+"]
assert all(prod(z) == 0 for z in zeros)


@figure("s17-sgn-chart", size=(WIDE, 1.9), aspect="auto", alt="A sign chart. The top row shows the zeros minus 2, 1 and 3. The rows for x plus 2, x minus 1 and x minus 3 each change from minus to plus at their zero. The last row, for the product, reads minus, 0, plus, 0, minus, 0, plus.")
def chart(c):
    top, rows = 4.0, [3.0, 2.0, 1.0, 0.0]
    c.segment((-0.1, top), (5.1, top), color="ink", width=0.6, arrow="->")
    c.label((5.1, top), "x", pos="right", size="footnotesize")
    for xz, z in zip(XZ, zeros):
        c.tick((xz, top), (0, 1))
        c.label((xz, top), str(z), pos="above", size="footnotesize", gap=4)
        c.segment((xz, top - 0.3), (xz, -0.4), color="muted", width=0.4, dash="dashed")
    c.segment((-1.4, 0.5), (5.1, 0.5), color="ink", width=0.4)
    names = [n for n, _ in facs] + ["f(x)"]
    funcs = [g for _, g in facs] + [prod]
    for y, name, g in zip(rows, names, funcs):
        col = "series1" if name == "f(x)" else "ink"
        c.label((-0.75, y), name, pos="center", size="footnotesize", color=col)
        for xi, t in zip(XI, tests):
            c.label((xi, y), sg(g(t)), pos="center", size="small", color=col)
        for xz, z in zip(XZ, zeros):
            if g(z) == 0:
                c.label((xz, y), "0", pos="center", size="footnotesize", color=col, halo=True)
