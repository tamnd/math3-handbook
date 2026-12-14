"""A1, Chapter 2, fig:echelon-staircase.

The shape of an echelon form (left) and of the reduced echelon form (right) of a 4 by 6 matrix
with pivots in columns 1, 3 and 4. A square marks a pivot, a star any number; the zero row is at the
bottom. Columns 2, 5 and 6 have no pivot: their variables are free."""

PIVOTS = [0, 2, 3]
M, N = 4, 6


def cell(i, j, reduced):
    if i < len(PIVOTS):
        p = PIVOTS[i]
        if j < p:
            return "0"
        if j == p:
            return "1" if reduced else "PIVOT"
        if reduced and j in PIVOTS:
            return "0"
        return "*"
    return "0"


def panel(dx, reduced, title):
    out = [f"\\begin{{scope}}[shift={{({dx},0)}}]"]
    for i in range(M):
        for j in range(N):
            c = cell(i, j, reduced)
            col = "accent" if (i < len(PIVOTS) and j == PIVOTS[i]) else ("muted" if c == "0" else "ink")
            if c == "PIVOT":  # a filled square: a pivot, a number that is not zero
                out.append(f"\\node[fill=accent, minimum size=7pt, inner sep=0pt] at ({j * 0.6:.2f},{-i * 0.6:.2f}) {{}};")
            else:
                out.append(f"\\node[{col}] at ({j * 0.6:.2f},{-i * 0.6:.2f}) {{${c}$}};")
    # the staircase: below it every entry is zero
    pts = []
    for i, p in enumerate(PIVOTS):
        x = p * 0.6 - 0.3
        pts += [(x, -i * 0.6 + 0.3), (x, -i * 0.6 - 0.3)]
    pts.append((N * 0.6 - 0.3, -len(PIVOTS) * 0.6 + 0.3))
    path = " -- ".join(f"({x:.2f},{y:.2f})" for x, y in pts)
    # turn the corners: from the bottom of one step to the start of the next
    steps = []
    for k, (x, y) in enumerate(pts[:-1]):
        steps.append((x, y))
        if k % 2 == 1:
            nxt = pts[k + 1] if k + 1 < len(pts) else None
            if nxt:
                steps.append((nxt[0], y))
    path = " -- ".join(f"({x:.2f},{y:.2f})" for x, y in steps)
    out.append(f"\\draw[accent, line width=1.2pt] {path};")
    out.append(f"\\draw[ink, line width=0.8pt] (-0.35,0.35) -- (-0.45,0.35) -- (-0.45,{-(M - 1) * 0.6 - 0.35:.2f}) -- (-0.35,{-(M - 1) * 0.6 - 0.35:.2f});")
    xr = (N - 1) * 0.6
    out.append(f"\\draw[ink, line width=0.8pt] ({xr + 0.35:.2f},0.35) -- ({xr + 0.45:.2f},0.35) -- ({xr + 0.45:.2f},{-(M - 1) * 0.6 - 0.35:.2f}) -- ({xr + 0.35:.2f},{-(M - 1) * 0.6 - 0.35:.2f});")
    for j in range(N):
        if j not in PIVOTS:
            out.append(f"\\node[muted, font=\\scriptsize] at ({j * 0.6:.2f},{-(M - 1) * 0.6 - 0.65:.2f}) {{free}};")
    out.append(f"\\node[ink, font=\\small, anchor=north] at ({xr / 2:.2f},{-(M - 1) * 0.6 - 0.95:.2f}) {{{title}}};")
    out.append("\\end{scope}")
    return out


def tikz() -> str:
    return "\n".join(panel(0, False, "(a) echelon form") + panel(5.2, True, "(b) reduced echelon form"))
