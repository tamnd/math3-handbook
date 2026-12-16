"""F4, Chapter 11, fig:m3l-coverage. The ties of each volume with a library of math3-lean.

For each volume with a library at the commit 58fce46 (tag v0.2.8), the numbers count the definitions, theorems,
propositions, lemmas and corollaries of its Markdown (the formal statements) by state: tied (the label is in
lean/book.json, outside Exercises and Solutions), carrying a reason lean="none: ...", or neither. They were counted on
the main branch of the handbook on 16 December 2026, with lean/book.json at that commit.
"""

from mhb.figlib import FULL, figure, style, tint

DATA = [  # volume, formal, tied, none, neither
    ("F1", 217, 216, 1, 0), ("A1", 284, 284, 0, 0), ("A2", 296, 0, 4, 292), ("N1", 325, 325, 0, 0),
    ("N2", 258, 0, 0, 258), ("D1", 305, 0, 0, 305), ("P1", 243, 153, 0, 90), ("S1", 14, 14, 0, 0),
    ("S11", 50, 29, 21, 0), ("S23", 103, 103, 0, 0),
]
for _, f, t, n, z in DATA:
    assert f == t + n + z
PARTS = [("tied", "series3"), ("a reason", "series1"), ("neither yet", "muted")]

ALT = ("A horizontal stacked bar chart with one bar per volume with a library: F1, A1, A2, N1, N2, D1, P1, S1, S11 "
       "and S23. Each bar splits the formal statements of the volume into tied, with a reason, and neither. F1: 216 "
       "tied, 1 with a reason. A1: 284 tied. A2: 4 with a reason, 292 neither. N1: 325 tied. N2: 258 neither. D1: 305 "
       "neither. P1: 153 tied, 90 neither. S1: 14 tied. S11: 29 tied, 21 with a reason. S23: 103 tied.")


@figure("f4-m3l-coverage", size=(FULL, 2.2), aspect="auto", alt=ALT)
def coverage(c):
    x0, scale, dy = 0.8, 0.022, 0.38
    n = len(DATA)
    for k, (vol, f, t, r, z) in enumerate(DATA):
        y = (n - 1 - k) * dy
        c.text((x0 - 0.15, y), vol, pos="left", size="scriptsize")
        x = x0
        for v, (_, col) in zip((t, r, z), PARTS):
            if v:
                c.rounded_rect(x, y - 0.13, x + v * scale, y + 0.13, 0.01, color=col, width=style.GRID,
                               fill=tint(col, 0.55 if col != "muted" else 0.8))
            x += v * scale
        c.text((x + 0.1, y), str(f), pos="right", size="tiny")
    c.segment((x0, -0.3), (x0, (n - 1) * dy + 0.25), color="ink", width=style.GRID)
    for s in (0, 100, 200, 300):
        c.segment((x0 + s * scale, -0.3), (x0 + s * scale, -0.37), color="ink", width=style.GRID)
        c.text((x0 + s * scale, -0.5), str(s), size="tiny")
    c.text((x0 + 150 * scale, -0.8), "formal statements", size="tiny", color="muted")
    for k, (lab, col) in enumerate(PARTS):
        y = (n - 1) * dy - k * 0.35
        lx = x0 + 340 * scale + 0.6
        c.rounded_rect(lx, y - 0.09, lx + 0.3, y + 0.09, 0.01, color=col, width=style.GRID,
                       fill=tint(col, 0.55 if col != "muted" else 0.8))
        c.text((lx + 0.4, y), lab, pos="right", size="tiny")
