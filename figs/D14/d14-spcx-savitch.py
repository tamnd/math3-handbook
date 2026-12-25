"""D14, Chapter 3, fig:spcx-savitch. The recursion of Savitch on a path with eight vertices.

The program runs Reach, keeps only the middles that work, and finds the questions that are open when the machine looks at
the edge from 5 to 6.
"""

from mhb.figlib import FULL, figure, tint

N, LEVELS = 8, 3


def reach(u, v, i):
    """The tree of the middles that work, or None if there is no path."""
    if i == 0:
        return (u, v, i, []) if v - u in (0, 1) else None
    for w in range(1, N + 1):
        a = reach(u, w, i - 1)
        b = a and reach(w, v, i - 1)
        if b:
            return u, v, i, [a, b]
    return None


ROOT = reach(1, 8, LEVELS)
ROWS = {i: [] for i in range(LEVELS + 1)}


def collect(node):
    ROWS[node[2]].append(node[:2])
    for kid in node[3]:
        collect(kid)


def way_to(node, goal):
    """The questions from the root to the question `goal`."""
    if node[2] == 0:
        return [node[:3]] if node[:2] == goal else []
    for kid in node[3]:
        if below := way_to(kid, goal):
            return [node[:3], *below]
    return []


collect(ROOT)
OPEN = way_to(ROOT, (5, 6))
assert ROWS[2] == [(1, 4), (4, 8)] and ROWS[1] == [(1, 2), (2, 4), (4, 6), (6, 8)] and len(ROWS[0]) == 8
assert OPEN == [(1, 8, 3), (4, 8, 2), (4, 6, 1), (5, 6, 0)]
assert ROWS[0] == [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8)]

ALT = ("A tree with four rows of boxes. At the top 1 to 8. Below it 1 to 4 and 4 to 8, then 1 to 2, 2 to 4, 4 to 6 and 6 "
       "to 8, and at the bottom the eight pairs from 1 to 1, 1 to 2, up to 7 to 8. The boxes 1 to 8, 4 to 8, 4 to 6 and 5 "
       "to 6 are dark, on one way from the top to the bottom. At the left stand the lengths: at most 8, 4, 2 and 1 edges.")


@figure("d14-spcx-savitch", size=(FULL, 2.0), alt=ALT)
def savitch(c):
    dx, dy = 1.55, 1.25
    dark = set(OPEN)

    def place(i, k):
        size = 2**i
        return dx * (k * size + (size - 1) / 2), dy * i
    for i in range(1, LEVELS + 1):
        for k, (u, v) in enumerate(ROWS[i]):
            for e in (0, 1):
                kid = (*ROWS[i - 1][2 * k + e], i - 1)
                on = (u, v, i) in dark and kid in dark
                c.segment(place(i, k), place(i - 1, 2 * k + e), width=1.6 if on else 0.5, color="accent" if on else "ink")
    for i, row in ROWS.items():
        for k, (u, v) in enumerate(row):
            x, y = place(i, k)
            on = (u, v, i) in dark
            c.rounded_rect(x - 0.62, y - 0.29, x + 0.62, y + 0.29, 0.1, width=0.9 if on else 0.5,
                           color="accent" if on else "ink", fill=tint("accent", 0.6) if on else "white")
            c.label((x, y), rf"{u} \to {v}", pos="center", size="footnotesize")
        c.text((-0.95, dy * i), f"at most {2**i} edge" + "s" * (i > 0), pos="left", size="footnotesize")
