"""A1, Chapter 2, fig:traffic-network.

Four junctions A, B, C, D joined by one-way streets in a loop. The numbers are the cars per hour
that enter and leave the network; x1 to x4 are the unknown flows on the inner streets. At each
junction, the flow in equals the flow out."""

# (junction, position) and the outside flows: (junction, cars, "in" or "out", direction)
POS = {"A": (0, 2.6), "B": (3.4, 2.6), "C": (3.4, 0), "D": (0, 0)}
OUTSIDE = [("A", 500, "in", (-1, 0)), ("A", 300, "out", (0, 1)),
           ("B", 200, "in", (0, 1)), ("B", 600, "out", (1, 0)),
           ("C", 400, "in", (1, 0)), ("C", 300, "out", (0, -1)),
           ("D", 300, "in", (0, -1)), ("D", 200, "out", (-1, 0))]
INNER = [("A", "B", "x_1"), ("B", "C", "x_2"), ("C", "D", "x_3"), ("D", "A", "x_4")]


def balance():
    """Check that the cars in equal the cars out; otherwise the system has no solution."""
    tin = sum(c for _, c, k, _ in OUTSIDE if k == "in")
    tout = sum(c for _, c, k, _ in OUTSIDE if k == "out")
    assert tin == tout, (tin, tout)
    return tin


def tikz() -> str:
    balance()
    out = []
    arrow = "-{Stealth[length=5pt]}"
    for a, b, lab in INNER:
        (x0, y0), (x1, y1) = POS[a], POS[b]
        out.append(f"\\draw[accent, line width=1.2pt, {arrow}, shorten >=6pt, shorten <=6pt] ({x0},{y0}) -- ({x1},{y1}) "
                   f"node[accent, midway, {'above' if y0 == y1 and y0 > 0 else 'below' if y0 == y1 else 'right' if x0 > 0 else 'left'}, font=\\small] {{${lab}$}};")
    for j, cars, kind, (dx, dy) in OUTSIDE:
        x, y = POS[j]
        # two streets leave each corner to the outside; shift them apart a little
        far = (x + 1.1 * dx, y + 1.1 * dy)
        if kind == "in":
            a, b = far, (x, y)
        else:
            a, b = (x, y), far
        out.append(f"\\draw[ink, line width=0.8pt, {arrow}, shorten >=6pt, shorten <=6pt] ({a[0]:.2f},{a[1]:.2f}) -- ({b[0]:.2f},{b[1]:.2f});")
        lx, ly = x + 1.2 * dx, y + 1.2 * dy
        anc = {(-1, 0): "east", (1, 0): "west", (0, 1): "south", (0, -1): "north"}[(dx, dy)]
        out.append(f"\\node[ink, font=\\small, anchor={anc}] at ({lx:.2f},{ly:.2f}) {{${cars}$}};")
    for j, (x, y) in POS.items():
        out.append(f"\\filldraw[fill=white, draw=ink, line width=0.8pt] ({x},{y}) circle (6pt);")
        out.append(f"\\node[font=\\scriptsize] at ({x},{y}) {{${j}$}};")
    return "\n".join(out)
