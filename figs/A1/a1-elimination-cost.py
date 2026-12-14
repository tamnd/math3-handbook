"""A1, Chapter 2, fig:elimination-cost.

The cost of solving an n by n system by elimination and back substitution. Left: the exact count
of operations, (n - 1) n (4n + 7)/6 + n^2, against 2n^3/3; on these log scales both are lines of slope
3, and they agree more and more closely as n grows. Right: the time that the Go listing Solve takes,
measured with go test -bench on server3; doubling n multiplies the time by about 8."""

import math

# Minimum of five runs of BenchmarkSolve (examples/A1/rref), go 1.26.5, AMD EPYC, one core, on a
# shared server: n and nanoseconds per solve.
MEASURED = [(25, 55_854), (50, 214_543), (100, 2_026_271), (200, 11_425_002),
            (400, 123_466_675), (800, 1_071_835_398)]


def ops(n):
    return (n - 1) * n * (4 * n + 7) // 6 + n * n


def axes(x0, x1, y0, y1, xlab, ylab, xticks, yticks, W, H):
    """Log-log axes: x0..x1 and y0..y1 are powers of 10 (as exponents); returns the map and the drawing."""
    def m(x, y):
        return ((math.log10(x) - x0) / (x1 - x0) * W, (math.log10(y) - y0) / (y1 - y0) * H)
    out = [f"\\draw[muted, line width=0.4pt] (0,0) rectangle ({W},{H});"]
    for t, lab in xticks:
        X, _ = m(t, 10 ** y0)
        out.append(f"\\draw[muted!30, line width=0.4pt] ({X:.3f},0) -- ({X:.3f},{H});")
        out.append(f"\\node[muted, font=\\scriptsize, below] at ({X:.3f},0) {{${lab}$}};")
    for t, lab in yticks:
        _, Y = m(10 ** x0, t)
        out.append(f"\\draw[muted!30, line width=0.4pt] (0,{Y:.3f}) -- ({W},{Y:.3f});")
        out.append(f"\\node[muted, font=\\scriptsize, left] at (0,{Y:.3f}) {{${lab}$}};")
    out.append(f"\\node[ink, font=\\small] at ({W / 2},-0.6) {{{xlab}}};")
    out.append(f"\\node[ink, font=\\small, rotate=90] at (-1.15,{H / 2}) {{{ylab}}};")
    return m, out


def tikz() -> str:
    # the closed form is the sum over the steps of elimination, j (2j + 3) for j rows below the pivot
    assert all(ops(n) == sum(j * (2 * j + 3) for j in range(n)) + n * n for n in range(1, 60))
    W, H = 4.6, 3.8
    out = []
    # left: operation counts
    ns = [2 ** k for k in range(1, 11)]
    m, a = axes(0, math.log10(2000), 0, 10, "$n$", "operations",
                [(1, "1"), (10, "10"), (100, "100"), (1000, "1000")],
                [(10 ** k, f"10^{{{k}}}") for k in (0, 2, 4, 6, 8, 10)], W, H)
    out += a
    pts = " -- ".join(f"({m(n, 2 * n ** 3 / 3)[0]:.3f},{m(n, 2 * n ** 3 / 3)[1]:.3f})" for n in [1.3] + ns + [2000])
    out.append(f"\\draw[accent, line width=1.2pt] {pts};")
    for n in ns:
        X, Y = m(n, ops(n))
        out.append(f"\\fill[ink] ({X:.3f},{Y:.3f}) circle (1.8pt);")
    X, Y = m(60, 2 * 60 ** 3 / 3)
    out.append(f"\\node[accent, font=\\small, anchor=south east] at ({X:.3f},{Y + 0.1:.3f}) {{$\\tfrac{{2}}{{3}}n^3$}};")
    # right: measured times
    out.append("\\begin{scope}[shift={(6.6,0)}]")
    m, a = axes(1, 3, -5, 1, "$n$", "seconds",
                [(10, "10"), (100, "100"), (1000, "1000")],
                [(10 ** k, f"10^{{{k}}}") for k in (-5, -4, -3, -2, -1, 0, 1)], W, H)
    out += a
    n_last, t_last = MEASURED[-1]
    c = t_last * 1e-9 / n_last ** 3
    line = " -- ".join(f"({m(n, c * n ** 3)[0]:.3f},{m(n, c * n ** 3)[1]:.3f})" for n in (12, 1000))
    out.append(f"\\draw[accent, line width=1.2pt, dashed] {line};")
    for n, t in MEASURED:
        X, Y = m(n, t * 1e-9)
        out.append(f"\\fill[ink] ({X:.3f},{Y:.3f}) circle (1.8pt);")
    X, Y = m(30, c * 30 ** 3)
    out.append(f"\\node[accent, font=\\small, anchor=north west] at ({X:.3f},{Y - 0.05:.3f}) {{slope 3}};")
    out.append("\\end{scope}")
    out.append(f"\\node[ink, font=\\small, anchor=north] at ({W / 2},-1.0) {{(a) operations}};")
    out.append(f"\\node[ink, font=\\small, anchor=north] at ({6.6 + W / 2},-1.0) {{(b) time of Solve}};")
    return "\n".join(out)
