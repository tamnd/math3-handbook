"""F9, Chapter 8, fig:east-laws. Which values the two laws allow for 2^aleph_n, with the list (3, 5, 5, 7)."""

from mhb.figlib import FULL, figure, tint

# The rows: name, index of the cofinality (9 for a cofinality that is larger than aleph_3).
ROWS = [(rf"\aleph_{m}", m) for m in range(1, 8)] + [(r"\aleph_\omega", 0), (r"\aleph_{\omega + 1}", 9),
                                                     (r"\aleph_{\omega_1}", 1)]
LIST = [3, 5, 5, 7]
CROSS = {(n, i) for n in range(4) for i, (_, cof) in enumerate(ROWS) if cof <= n}
SHADE = {(n, i) for n in range(1, 4) for i in range(len(ROWS)) if i < LIST[n - 1] - 1}
DOTS = [(n, v - 1) for n, v in enumerate(LIST)]
assert not set(DOTS) & (CROSS | SHADE)
assert [sorted(i for m, i in CROSS if m == n) for n in range(4)] == [[7], [0, 7, 9], [0, 1, 7, 9], [0, 1, 2, 7, 9]]
assert [sum(1 for m, _ in SHADE if m == n) for n in range(4)] == [0, 2, 4, 4]

ALT = ("A grid with four columns, the powers of aleph_0 to aleph_3, and ten rows, from below aleph_1 to aleph_7, "
       "aleph_omega, aleph_(omega+1) and aleph_(omega_1). The row aleph_omega has a cross in each column, the row "
       "aleph_(omega_1) in all columns but the first, and the row aleph_(omega+1) has none. In column n the rows "
       "aleph_1 to aleph_n have a cross. Dots stand at aleph_3, aleph_5, aleph_5 and aleph_7. In column 1 the two rows "
       "below aleph_3 are shaded, in columns 2 and 3 the four rows below aleph_5.")
W, H = 1.35, 0.42


@figure("f9-east-laws", size=(FULL * 0.9, 3.1), alt=ALT)
def laws(c):
    for i, (name, _) in enumerate(ROWS):
        c.label((0, (i + 0.5) * H), name, pos="left", size="footnotesize", gap=4)
        for n in range(4):
            x, y = n * W, i * H
            c.polygon([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], color="light", width=0.5,
                      fill=tint("accent", 0.8) if (n, i) in SHADE else None)
            if (n, i) in CROSS:
                u, v, s = x + W / 2, y + H / 2, 0.1
                c.segment((u - s, v - s), (u + s, v + s), color="muted", width=1.0)
                c.segment((u - s, v + s), (u + s, v - s), color="muted", width=1.0)
    for n in range(4):
        c.label(((n + 0.5) * W, 0), rf"2^{{\aleph_{n}}}", pos="below", size="footnotesize", gap=4)
    c.polyline([((n + 0.5) * W, (i + 0.5) * H) for n, i in DOTS], color="accent", width=0.8, dash="dashed")
    for n, i in DOTS:
        c.point(((n + 0.5) * W, (i + 0.5) * H), r=3.0, color="accent")
