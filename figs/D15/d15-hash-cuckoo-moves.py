"""D15, Chapter 3, fig:hash-cuckoo-moves. The insertion of the key D in ex:hash-cuckoo-insert, after A, B and C. The
left panel shows the tables before; the right panel shows them after, with the four placements as numbered arrows:
D goes to cell 1 of T_1 and pushes out C, C goes to cell 1 of T_2 and pushes out A, A goes to cell 0 of T_1 and pushes
out B, and B goes to the empty cell 2 of T_2.

The program runs the insertion rule of alg:hash-cuckoo-insert and checks both tables and the four placements.
"""

from mhb.figlib import figure, style, tint

R = 5
H = {"A": (0, 1), "B": (0, 2), "C": (1, 1), "D": (1, 3)}


def insert(t, x, moves):
    side = 0
    while x is not None:
        pos = H[x][side]
        moves.append((x, side, pos))
        x, t[side][pos] = t[side][pos], x
        side = 1 - side


T = [[None] * R, [None] * R]
for k in "ABC":
    insert(T, k, [])
BEFORE = [row[:] for row in T]
MOVES = []
insert(T, "D", MOVES)
assert BEFORE == [["B", "C", None, None, None], [None, "A", None, None, None]]
assert T == [["A", "D", None, None, None], [None, "C", "B", None, None]]
assert MOVES == [("D", 0, 1), ("C", 1, 1), ("A", 0, 0), ("B", 1, 2)]

ALT = ("Two panels, each with two columns of five cells, T_1 on the left and T_2 on the right, cell 0 at the top. "
       "Before: T_1 holds B in cell 0 and C in cell 1, and T_2 holds A in cell 1. After: T_1 holds A in cell 0 and D "
       "in cell 1, and T_2 holds C in cell 1 and B in cell 2. In the right panel four numbered arrows show the "
       "moves: 1, D comes in to cell 1 of T_1; 2, C goes from there to cell 1 of T_2; 3, A goes from there to cell "
       "0 of T_1; 4, B goes from there to cell 2 of T_2.")

XS = (0.0, 3.0)


def tables(c, t, dx, rows=True):
    for s in range(2):
        for i in range(R):
            x, yy = dx + XS[s], 4 - i
            c.polygon([(x, yy), (x + 1, yy), (x + 1, yy + 1), (x, yy + 1)],
                      fill=tint("series1", 0.75) if t[s][i] else None, color="ink", width=style.AXIS)
            if t[s][i]:
                c.label((x + 0.5, yy + 0.5), rf"\mathrm{{{t[s][i]}}}", pos="center", size="footnotesize")
        c.label((dx + XS[s] + 0.5, 5), f"T_{s + 1}", pos="above", size="footnotesize", gap=1.5)
    for i in range(R if rows else 0):
        c.label((dx, 4 - i + 0.5), str(i), pos="left", size="scriptsize", gap=2)


# each move: start, end, the fraction of the way for the number, the side of the number
ARROWS = [((-1.3, 3.5), (0.0, 3.5), 0.4, "above"), ((1.0, 3.5), (3.0, 3.5), 0.3, "below"),
          ((3.0, 3.62), (1.0, 4.5), 0.25, "above"), ((1.0, 4.38), (3.0, 2.55), 0.82, "left")]


@figure("d15-hash-cuckoo-moves", size=(4.25, 1.9), aspect="equal", alt=ALT)
def draw(c):
    tables(c, BEFORE, 0.0)
    dx = 6.6
    tables(c, T, dx, rows=False)
    c.text((2.0, -0.3), "before", pos="below", size="footnotesize")
    c.text((dx + 2.0, -0.3), "after", pos="below", size="footnotesize")
    for n, (p, q, at, side) in enumerate(ARROWS, start=1):
        a, b = (dx + p[0], p[1]), (dx + q[0], q[1])
        c.arrow(a, b, color="series2", width=style.VECTOR)
        c.label((a[0] + at * (b[0] - a[0]), a[1] + at * (b[1] - a[1])), str(n), pos=side, color="series2",
                size="footnotesize", gap=1.5)
