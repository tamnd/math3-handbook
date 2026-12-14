"""A1, Chapter 2, fig:hilbert-digits.

Round-off in floating point. For the Hilbert matrix H with entries 1/(i + j - 1), the program
solves H x = b in float64 with partial pivoting, where b is chosen so that the exact solution is
x = (1, 1, ..., 1), and counts the correct decimal digits of the worst entry. Exact arithmetic with
fractions gets every digit for every n; float64 loses more than one digit each time n grows by one, and none are left at n = 13."""

import math
from fractions import Fraction


def hilbert(n):
    return [[Fraction(1, i + j + 1) for j in range(n)] for i in range(n)]


def solve_float(a, b):
    n = len(a)
    u = [[float(x) for x in r] for r in a]
    c = [float(x) for x in b]
    for k in range(n - 1):
        p = max(range(k, n), key=lambda i: abs(u[i][k]))
        u[k], u[p] = u[p], u[k]
        c[k], c[p] = c[p], c[k]
        for i in range(k + 1, n):
            f = u[i][k] / u[k][k]
            for j in range(k + 1, n):
                u[i][j] -= f * u[k][j]
            c[i] -= f * c[k]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = c[i] - sum(u[i][j] * x[j] for j in range(i + 1, n))
        x[i] = s / u[i][i]
    return x


def digits(n):
    h = hilbert(n)
    b = [sum(r) for r in h]          # exact: the row sums, so x = (1, ..., 1)
    x = solve_float(h, b)
    err = max(abs(v - 1) for v in x)
    return 16.0 if err == 0 else max(0.0, min(16.0, -math.log10(err)))


NS = list(range(2, 15))


def tikz() -> str:
    W, H = 7.0, 3.6
    sx, sy = W / (NS[-1] - 1), H / 16

    def m(n, d):
        return ((n - 1) * sx, d * sy)

    out = [f"\\draw[muted, line width=0.4pt] (0,0) rectangle ({W},{H});"]
    for d in range(0, 17, 4):
        out.append(f"\\draw[muted!30, line width=0.4pt] (0,{d * sy:.3f}) -- ({W},{d * sy:.3f});")
        out.append(f"\\node[muted, font=\\scriptsize, left] at (0,{d * sy:.3f}) {{${d}$}};")
    for n in NS:
        out.append(f"\\node[muted, font=\\scriptsize, below] at ({m(n, 0)[0]:.3f},0) {{${n}$}};")
    out.append(f"\\draw[accent, line width=1.2pt, dashed] (0,{H:.3f}) -- ({W},{H:.3f});")
    out.append(f"\\node[accent, font=\\small, anchor=north east] at ({W - 0.1},{H - 0.05}) {{exact}};")
    pts = [m(n, digits(n)) for n in NS]
    out.append("\\draw[ink, line width=1.2pt] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + ";")
    for x, y in pts:
        out.append(f"\\fill[ink] ({x:.3f},{y:.3f}) circle (1.8pt);")
    out.append(f"\\node[ink, font=\\small, anchor=south west] at ({pts[1][0] + 0.2:.3f},{pts[1][1] - 1.2:.3f}) {{float64}};")
    out.append(f"\\node[ink, font=\\small] at ({W / 2},-0.75) {{size $n$ of the Hilbert matrix}};")
    out.append(f"\\node[ink, font=\\small, rotate=90] at (-0.8,{H / 2}) {{correct digits}};")
    return "\n".join(out)
