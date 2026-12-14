"""A1, Chapter 2, fig:special-solutions.

Reading the special solutions from a reduced echelon form. The pivot columns 1 and 3 belong to
x1 and x3; the free columns 2 and 4 belong to x2 and x4. Setting one free variable to 1 and the other
to 0, and reading each pivot variable from its row, gives s1 = (-3, 1, 0, 0) and s2 = (-2, 0, -3, 1)."""

from fractions import Fraction

A = [[1, 3, 0, 2], [2, 6, 1, 7], [1, 3, 2, 8]]


def rref(a):
    m = [[Fraction(x) for x in r] for r in a]
    piv, row = [], 0
    for col in range(len(m[0])):
        p = next((i for i in range(row, len(m)) if m[i][col] != 0), None)
        if p is None:
            continue
        m[row], m[p] = m[p], m[row]
        m[row] = [x / m[row][col] for x in m[row]]
        for i in range(len(m)):
            if i != row:
                m[i] = [x - m[i][col] * y for x, y in zip(m[i], m[row])]
        piv.append(col)
        row += 1
    return m, piv


def special(r, piv):
    n = len(r[0])
    out = []
    for fcol in range(n):
        if fcol in piv:
            continue
        s = [Fraction(0)] * n
        s[fcol] = Fraction(1)
        for i, p in enumerate(piv):
            s[p] = -r[i][fcol]
        out.append((fcol, s))
    return out


def tikz() -> str:
    r, piv = rref(A)
    for _, s in special(r, piv):   # each special solution solves A x = 0
        assert all(sum(a * b for a, b in zip(row, s)) == 0 for row in A)
    n = len(r[0])
    W = 0.75
    out = []
    for j in range(n):
        x = j * W
        if j in piv:
            out.append(f"\\fill[accent!18] ({x - W / 2:.2f},0.75) rectangle ({x + W / 2:.2f},{-len(r) * 0.6 + 0.25:.2f});")
        out.append(f"\\node[{'accent' if j in piv else 'ink'}, font=\\small] at ({x:.2f},0.95) {{$x_{j + 1}$}};")
        out.append(f"\\node[muted, font=\\scriptsize] at ({x:.2f},{-len(r) * 0.6 + 0.05:.2f}) {{{'pivot' if j in piv else 'free'}}};")
        for i, row in enumerate(r):
            out.append(f"\\node at ({x:.2f},{0.4 - i * 0.6:.2f}) {{${row[j]}$}};")
    out.append(f"\\node[font=\\small, anchor=north] at ({(n - 1) * W / 2:.2f},{-len(r) * 0.6 - 0.25:.2f}) {{$R = \\operatorname{{rref}}(A)$}};")
    x0 = n * W + 1.1
    for k, (fcol, s) in enumerate(special(r, piv)):
        x = x0 + k * 1.6
        entries = " \\\\ ".join(
            (f"\\textcolor{{accent}}{{{v}}}" if j in piv else f"\\mathbf{{{v}}}") for j, v in enumerate(s))
        out.append(f"\\node at ({x:.2f},-0.35) {{$\\begin{{bmatrix}} {entries} \\end{{bmatrix}}$}};")
        out.append(f"\\node[font=\\small] at ({x:.2f},0.95) {{$\\mathbf{{s}}_{k + 1}$}};")
        out.append(f"\\node[muted, font=\\scriptsize, align=center, anchor=north] at ({x:.2f},{-len(r) * 0.6 - 0.25:.2f}) "
                   "{$" + ",\\ ".join(f"x_{j + 1} = {1 if j == fcol else 0}" for j in range(n) if j not in piv) + "$};")
    out.append(f"\\draw[ink, line width=0.8pt, -{{Stealth[length=5pt]}}] ({(n - 0.4) * W:.2f},-0.35) -- ({x0 - 0.6:.2f},-0.35);")
    return "\n".join(out)
