"""S20, Chapter 7, fig:rcs-opening (index.md).

The pairs of rabbits in months 1 to 6, one column for each month. Each pair is a dot: open for a young pair, full for
an adult pair. In the next month each pair stays (solid line) and becomes adult, and each adult pair also has a young
pair (dashed line), drawn just below its parent. The column sizes are 1, 1, 2, 3, 5, 8.
"""
from mhb.figlib import FULL, figure

DX, DY = 1.9, 0.42
months = [[("p0", False)]]
nxt = 1
for _ in range(5):
    row = []
    for name, adult in months[-1]:
        row.append((name, True))
        if adult:
            row.append((f"p{nxt}", False))
            nxt += 1
    months.append(row)
counts = [len(m) for m in months]
assert counts == [1, 1, 2, 3, 5, 8]
assert [sum(1 for _, a in m if a) for m in months] == [0, 1, 1, 2, 3, 5]


def pos(n, i):
    return (n * DX, -i * DY)


@figure("s20-rcs-opening", size=(FULL * 0.85, 1.9), alt="Six columns of dots for the months 1 to 6. Month 1 has one open dot, a young pair. Month 2 has one full dot, the same pair as an adult. From then on, each dot continues as a full dot in the next column, and each full dot also sends a dashed line to a new open dot below it. The columns hold 1, 1, 2, 3, 5 and 8 dots, and these numbers stand under the columns.")
def opening(c):
    for n in range(5):
        where = {name: i for i, (name, _) in enumerate(months[n + 1])}
        for i, (name, adult) in enumerate(months[n]):
            j = where[name]
            c.segment(pos(n, i), pos(n + 1, j), color="muted")
            if adult:
                c.segment(pos(n, i), pos(n + 1, j + 1), color="accent", dash="dashed")
    for n, m in enumerate(months):
        for i, (_, adult) in enumerate(m):
            c.point(pos(n, i), color="accent" if not adult else "ink", hollow=not adult, r=2.6)
        c.label((n * DX, 0.35), rf"\text{{month }}{n + 1}", pos="above", size="footnotesize")
        c.label((n * DX, -7 * DY - 0.3), str(counts[n]), pos="below", size="footnotesize")
